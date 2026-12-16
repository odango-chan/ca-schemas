[CmdletBinding()]
param(
    [string]$Output
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

# The probe is a standalone Go module with its own go.mod and replace
# directive. Ignore any go.work in a parent directory so go list and go build
# resolve exactly the same module graph that preflight checks.
$env:GOWORK = 'off'

# Build provenance is only meaningful if the Go toolchain cannot inject extra
# build arguments. GOENV=off stops Go from reading the user's persisted Go
# environment file (which may define GOFLAGS); the process-inherited GOFLAGS
# variable is checked separately because GOENV=off does not clear it. Any
# non-empty GOFLAGS is rejected fail-closed: flags such as -overlay=... could
# substitute the source files that are actually compiled while Git HEAD, the
# worktree and the module replace path still look correct.
$env:GOENV = 'off'
$inheritedGoFlags = [string]$env:GOFLAGS
if (-not [string]::IsNullOrWhiteSpace($inheritedGoFlags)) {
    throw "refusing to build: inherited GOFLAGS '$inheritedGoFlags' is not allowed; clear GOFLAGS before running the controlled build"
}
$env:GOFLAGS = ''

function Test-EngineRemote {
    param(
        [string]$Remote
    )
    # Keep this normalization identical to matchesExpectedRemote in main.go:
    # trim whitespace, lowercase, drop one trailing slash, drop a .git suffix,
    # then require an exact match of an allowed GitHub form and repository path.
    $normalized = $Remote.Trim().ToLowerInvariant()
    if ($normalized.EndsWith('/')) {
        $normalized = $normalized.Substring(0, $normalized.Length - 1)
    }
    if ($normalized.EndsWith('.git')) {
        $normalized = $normalized.Substring(0, $normalized.Length - 4)
    }
    foreach ($prefix in @(
        'git@github.com:',
        'https://github.com/',
        'http://github.com/',
        'ssh://git@github.com/'
    )) {
        if ($normalized -ceq ($prefix + 'odango-chan/nas-codec')) {
            return $true
        }
    }
    return $false
}

$probeDir = $PSScriptRoot
$pinPath = Join-Path $probeDir 'engine-pin.json'
$pin = Get-Content -LiteralPath $pinPath -Raw | ConvertFrom-Json
$pinnedCommit = [string]$pin.engine_commit
if ($pinnedCommit -notmatch '^[0-9a-f]{40}$') {
    throw "engine-pin.json engine_commit '$pinnedCommit' is not a 40-character lowercase hexadecimal Git commit"
}

# Resolve the module replacement through Go itself. This is the same path the
# build will use, so a go.mod pointing somewhere other than the pinned
# checkout is rejected before any commit is injected.
Push-Location $probeDir
try {
    $moduleLines = & go list -m -json github.com/odango-chan/nas-codec
    if ($LASTEXITCODE -ne 0) {
        throw 'go list -m failed while resolving the nas-codec module replacement'
    }
    $engineModule = ($moduleLines -join "`n") | ConvertFrom-Json
} finally {
    Pop-Location
}

if ($null -eq $engineModule.Replace) {
    throw 'go.mod has no replace directive for github.com/odango-chan/nas-codec'
}
$replacePath = [string]$engineModule.Replace.Path
$expectedReplacePath = '../nas-codec-pinned'
if (($replacePath -replace '\\', '/') -ne $expectedReplacePath) {
    throw "module replace path '$replacePath' does not match expected '$expectedReplacePath'"
}

$engineDir = [System.IO.Path]::GetFullPath((Join-Path $probeDir $replacePath))
if (!(Test-Path -LiteralPath $engineDir -PathType Container)) {
    throw "engine checkout '$engineDir' does not exist"
}
if ($engineModule.Replace.PSObject.Properties.Name -contains 'Dir' -and $engineModule.Replace.Dir) {
    $listedDir = [System.IO.Path]::GetFullPath([string]$engineModule.Replace.Dir)
    if ($listedDir -ne $engineDir) {
        throw "Go resolved the replace to '$listedDir', not expected '$engineDir'"
    }
}

$remote = (& git -C $engineDir config --get remote.origin.url | Out-String).Trim()
if ($LASTEXITCODE -ne 0) {
    throw 'cannot read the engine origin remote'
}
if (-not (Test-EngineRemote -Remote $remote)) {
    throw "engine origin remote '$remote' is not odango-chan/nas-codec"
}

$head = (& git -C $engineDir rev-parse HEAD | Out-String).Trim()
if ($LASTEXITCODE -ne 0) {
    throw 'cannot read the engine Git HEAD'
}
if ($head -cne $pinnedCommit) {
    throw "engine HEAD '$head' does not match pinned engine commit '$pinnedCommit'"
}

$worktreeStatus = & git -C $engineDir status --porcelain
if ($LASTEXITCODE -ne 0) {
    throw 'cannot read the engine worktree status'
}
if (($worktreeStatus -join "`n").Trim() -ne '') {
    throw "engine worktree is not clean: $((($worktreeStatus -join "`n").Trim() -split "`n")[0])"
}

# Only the HEAD that passed the checks above is eligible for injection. The
# output is a temporary file, so a failed build never replaces a previous
# binary.
if ([string]::IsNullOrWhiteSpace($Output)) {
    $defaultName = if ($env:OS -eq 'Windows_NT') { 'codecprobe.exe' } else { 'codecprobe' }
    $Output = Join-Path $probeDir $defaultName
}
$outputPath = [System.IO.Path]::GetFullPath($Output)
$outputDir = [System.IO.Path]::GetDirectoryName($outputPath)
if (!(Test-Path -LiteralPath $outputDir -PathType Container)) {
    New-Item -ItemType Directory -Path $outputDir | Out-Null
}
$temporaryOutput = Join-Path $outputDir ('.codecprobe-build-' + [guid]::NewGuid().ToString('N') + '.exe')

Push-Location $probeDir
try {
    & go build -ldflags "-X main.buildEngineCommit=$head" -o $temporaryOutput .
    $buildExit = $LASTEXITCODE
} finally {
    Pop-Location
}
if ($buildExit -ne 0) {
    Remove-Item -LiteralPath $temporaryOutput -Force -ErrorAction SilentlyContinue
    throw "go build failed with exit code $buildExit; existing output '$outputPath' was not replaced"
}
if (!(Test-Path -LiteralPath $temporaryOutput -PathType Leaf)) {
    throw "go build reported success but produced no binary at '$temporaryOutput'"
}

try {
    Move-Item -LiteralPath $temporaryOutput -Destination $outputPath -Force
} catch {
    Remove-Item -LiteralPath $temporaryOutput -Force -ErrorAction SilentlyContinue
    throw "could not install the new binary at '$outputPath'; existing output was not replaced: $($_.Exception.Message)"
}

Write-Output "built $outputPath with build_engine_commit=$head"
