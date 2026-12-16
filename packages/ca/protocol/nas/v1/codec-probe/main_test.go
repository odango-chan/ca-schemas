package main

import (
	"encoding/json"
	"errors"
	"fmt"
	"os"
	"os/exec"
	"path/filepath"
	"runtime"
	"strings"
	"testing"

	nascodec "github.com/odango-chan/nas-codec"
)

func intPtr(v int) *int { return &v }

func TestErrInfoExtractsStructuredEngineOffset(t *testing.T) {
	tests := []struct {
		name        string
		err         error
		wantCode    string
		wantRule    string
		wantField   string
		wantMessage string
		wantOffset  *int
	}{
		{
			name: "offset zero is recorded",
			err: &nascodec.Error{
				Code:    nascodec.ErrUnknownIEI,
				Message: "first octet failed",
				Offset:  0,
				RuleID:  "R-OFFSET-ZERO",
				Field:   "field_zero",
			},
			wantCode:    "UNKNOWN_IEI",
			wantRule:    "R-OFFSET-ZERO",
			wantField:   "field_zero",
			wantMessage: "first octet failed",
			wantOffset:  intPtr(0),
		},
		{
			name: "positive offset is recorded",
			err: &nascodec.Error{
				Code:    nascodec.ErrInvalidLength,
				Message: "value part is too short",
				Offset:  17,
				RuleID:  "R-OFFSET-POS",
				Field:   "field_pos",
			},
			wantCode:    "INVALID_LENGTH",
			wantRule:    "R-OFFSET-POS",
			wantField:   "field_pos",
			wantMessage: "value part is too short",
			wantOffset:  intPtr(17),
		},
		{
			name: "minus one means not applicable",
			err: &nascodec.Error{
				Code:    nascodec.ErrValueRange,
				Message: "value out of range",
				Offset:  -1,
			},
			wantCode:    "VALUE_RANGE",
			wantMessage: "value out of range",
			wantOffset:  nil,
		},
		{
			name:        "plain non-engine error",
			err:         errors.New("plain failure"),
			wantMessage: "plain failure",
			wantOffset:  nil,
		},
		{
			name: "wrapped engine error is unwrapped",
			err: fmt.Errorf("decode wrapper: %w", &nascodec.Error{
				Code:    nascodec.ErrTruncated,
				Message: "input ended",
				Offset:  9,
				RuleID:  "R-WRAPPED",
				Field:   "wrapped_field",
			}),
			wantCode:    "TRUNCATED",
			wantRule:    "R-WRAPPED",
			wantField:   "wrapped_field",
			wantMessage: "input ended",
			wantOffset:  intPtr(9),
		},
	}

	for _, test := range tests {
		t.Run(test.name, func(t *testing.T) {
			got := errInfo(test.err)
			if got.Code != test.wantCode {
				t.Fatalf("Code = %q, want %q", got.Code, test.wantCode)
			}
			if got.RuleID != test.wantRule {
				t.Fatalf("RuleID = %q, want %q", got.RuleID, test.wantRule)
			}
			if got.Field != test.wantField {
				t.Fatalf("Field = %q, want %q", got.Field, test.wantField)
			}
			if got.Message != test.wantMessage {
				t.Fatalf("Message = %q, want %q", got.Message, test.wantMessage)
			}
			switch {
			case test.wantOffset == nil:
				if got.Offset != nil {
					t.Fatalf("Offset = %d, want nil for not-applicable offset", *got.Offset)
				}
			case got.Offset == nil:
				t.Fatalf("Offset = nil, want %d", *test.wantOffset)
			case *got.Offset != *test.wantOffset:
				t.Fatalf("Offset = %d, want %d", *got.Offset, *test.wantOffset)
			}
		})
	}
}

func TestWrappedErrorPreservesTheOuterEngineError(t *testing.T) {
	outer := &nascodec.Error{
		Code:    nascodec.ErrIncompleteRule,
		Message: "outer rule is incomplete",
		Offset:  4,
		RuleID:  "R-OUTER",
		Field:   "outer_field",
		Err: &nascodec.Error{
			Code:    nascodec.ErrInvalidDescriptor,
			Message: "inner",
			Offset:  99,
			RuleID:  "R-INNER",
		},
	}
	got := errInfo(outer)
	if got.Code != "INCOMPLETE_RULE" || got.RuleID != "R-OUTER" || got.Field != "outer_field" {
		t.Fatalf("outer structured fields were not preserved: %+v", got)
	}
	if got.Offset == nil || *got.Offset != 4 {
		t.Fatalf("Offset = %v, want 4", got.Offset)
	}
}

func TestVectorReportJSONEmitsStructuredErrorOffset(t *testing.T) {
	offset := 0
	data, err := json.Marshal(vectorReport{Hex: "00", ErrorOffset: &offset})
	if err != nil {
		t.Fatal(err)
	}
	if !strings.Contains(string(data), `"error_offset":0`) {
		t.Fatalf("offset zero is not serialized as an integer: %s", data)
	}
	data, err = json.Marshal(vectorReport{Hex: "00"})
	if err != nil {
		t.Fatal(err)
	}
	if !strings.Contains(string(data), `"error_offset":null`) {
		t.Fatalf("not-applicable offset is not serialized as null: %s", data)
	}
}

func TestEngineReplacePathMustBeThePinnedRelativePath(t *testing.T) {
	tests := []struct {
		path string
		want bool
	}{
		{path: "../nas-codec-pinned", want: true},
		{path: "../nas-codec-pinned/", want: true},
		{path: "../nas-codec", want: false},
		{path: "C:/repo/nas-codec-pinned", want: false},
		{path: "/repo/nas-codec-pinned", want: false},
	}
	for _, test := range tests {
		if got := matchesExpectedReplacePath(test.path); got != test.want {
			t.Errorf("matchesExpectedReplacePath(%q) = %v, want %v", test.path, got, test.want)
		}
	}
}

func mustEnginePin(t *testing.T) enginePin {
	t.Helper()
	pin, err := loadEnginePin()
	if err != nil {
		t.Fatalf("loadEnginePin() error = %v", err)
	}
	return pin
}

func differentCommit(t *testing.T, commit string) string {
	t.Helper()
	other := strings.Repeat("0", 40)
	if other == commit {
		other = strings.Repeat("1", 40)
	}
	return other
}

func validEngineIdentity(t *testing.T) engineIdentity {
	t.Helper()
	pin := mustEnginePin(t).EngineCommit
	return engineIdentity{
		PinnedCommit:      pin,
		BuildCommit:       pin,
		RuntimeCommit:     pin,
		ModuleReplacePath: expectedModuleReplacePath,
		Remote:            "git@github.com:odango-chan/nas-codec.git",
		WorktreeStatus:    "",
	}
}

func TestEP01ToEP06EngineIdentityPreflight(t *testing.T) {
	pin := mustEnginePin(t).EngineCommit
	other := differentCommit(t, pin)
	tests := []struct {
		id      string
		name    string
		mutate  func(*engineIdentity)
		wantErr string
	}{
		{
			id:   "EP-01",
			name: "correct build, pin, runtime identity and clean checkout pass",
		},
		{
			id:      "EP-02",
			name:    "empty build engine commit fails",
			mutate:  func(identity *engineIdentity) { identity.BuildCommit = "" },
			wantErr: "build engine commit is missing",
		},
		{
			id:   "EP-03",
			name: "build engine commit that differs from the pin fails",
			mutate: func(identity *engineIdentity) {
				identity.BuildCommit = other
			},
			wantErr: "does not match pinned engine commit",
		},
		{
			id:   "EP-04",
			name: "runtime engine HEAD that differs from the pin fails",
			mutate: func(identity *engineIdentity) {
				identity.RuntimeCommit = other
			},
			wantErr: "runtime engine HEAD",
		},
		{
			id:   "EP-05",
			name: "dirty engine worktree fails",
			mutate: func(identity *engineIdentity) {
				identity.WorktreeStatus = " M codec.go\n?? scratch.txt\n"
			},
			wantErr: "worktree is not clean",
		},
		{
			id:   "EP-06",
			name: "module replace path that differs from the pin fails",
			mutate: func(identity *engineIdentity) {
				identity.ModuleReplacePath = "../nas-codec"
			},
			wantErr: "module replace path",
		},
	}

	for _, test := range tests {
		t.Run(test.id+" "+test.name, func(t *testing.T) {
			identity := validEngineIdentity(t)
			if test.mutate != nil {
				test.mutate(&identity)
			}
			err := validateEngineIdentity(identity)
			if test.wantErr == "" {
				if err != nil {
					t.Fatalf("validateEngineIdentity() error = %v, want nil", err)
				}
				return
			}
			if err == nil {
				t.Fatalf("validateEngineIdentity() error = nil, want error containing %q", test.wantErr)
			}
			if !strings.Contains(err.Error(), test.wantErr) {
				t.Fatalf("validateEngineIdentity() error = %q, want it to contain %q", err, test.wantErr)
			}
		})
	}
}

func TestEngineOriginRemoteMustIdentifyThePinnedRepository(t *testing.T) {
	accepted := []string{
		"https://github.com/odango-chan/nas-codec",
		"https://github.com/odango-chan/nas-codec.git",
		"https://github.com/odango-chan/nas-codec/",
		"https://github.com/odango-chan/nas-codec.git/",
		"git@github.com:odango-chan/nas-codec",
		"git@github.com:odango-chan/nas-codec.git",
		"ssh://git@github.com/odango-chan/nas-codec",
		"ssh://git@github.com/odango-chan/nas-codec.git",
		"http://github.com/odango-chan/nas-codec",
		"  https://github.com/odango-chan/nas-codec.git  ",
		"HTTPS://GITHUB.COM/odango-chan/nas-codec.GIT/",
	}
	for _, remote := range accepted {
		if !matchesExpectedRemote(remote) {
			t.Errorf("matchesExpectedRemote(%q) = false, want true", remote)
		}
	}
	rejected := []string{
		"",
		"   ",
		"https://github.com/odango-chan/nas-codec-fork.git",
		"https://github.com/evil/nas-codec.git",
		"https://gitlab.com/odango-chan/nas-codec.git",
		"https://evil.example/github.com/odango-chan/nas-codec.git",
		"https://github.com.evil.example/odango-chan/nas-codec.git",
		"git@github.com.evil.example:odango-chan/nas-codec.git",
		"ssh://git@github.com.evil.example/odango-chan/nas-codec.git",
		"https://github.com/odango-chan/nas-codec/extra",
		"https://github.com/odango-chan/nas-codec.git/extra",
		"https://github.com/odango-chan/nas-codec/.git",
		"https://github.com/odango-chan/nas-codec//",
		"https://github.com/odango-chan/nas-codec.git.git",
	}
	for _, remote := range rejected {
		if matchesExpectedRemote(remote) {
			t.Errorf("matchesExpectedRemote(%q) = true, want false", remote)
		}
	}
}

func TestEngineProvenanceJSONDistinguishesBuildAndRuntimeIdentity(t *testing.T) {
	pin := mustEnginePin(t).EngineCommit
	provenance := engineProvenance{
		Repository:          engineRepository,
		PinnedEngineCommit:  pin,
		BuildEngineCommit:   pin,
		RuntimeEngineCommit: pin,
		CommitMatch:         true,
		WorktreeClean:       true,
		ModuleReplacePath:   expectedModuleReplacePath,
		GoVersion:           runtime.Version(),
		GoRequiredVersion:   "1.26.2",
		ProbeTime:           "2026-12-16T12:00:00+08:00",
		PreflightStatus:     "PASS",
	}
	data, err := json.Marshal(provenance)
	if err != nil {
		t.Fatal(err)
	}
	var decoded map[string]any
	if err := json.Unmarshal(data, &decoded); err != nil {
		t.Fatal(err)
	}
	for _, field := range []string{
		"pinned_engine_commit",
		"build_engine_commit",
		"runtime_engine_commit",
		"commit_match",
		"preflight_status",
	} {
		if _, ok := decoded[field]; !ok {
			t.Errorf("engine_provenance JSON is missing %q: %s", field, data)
		}
	}
	if _, ok := decoded["commit"]; ok {
		t.Errorf("engine_provenance JSON still has an ambiguous commit field: %s", data)
	}
}

func requireWindowsPowerShell(t *testing.T) string {
	t.Helper()
	if runtime.GOOS != "windows" {
		t.Skip("EP-07/EP-08 build-identity checks are verified on Windows PowerShell")
	}
	for _, name := range []string{"powershell.exe", "pwsh.exe", "pwsh"} {
		if path, err := exec.LookPath(name); err == nil {
			return path
		}
	}
	t.Skip("PowerShell is not available")
	return ""
}

func probeModuleDirectory(t *testing.T) string {
	t.Helper()
	dir, err := moduleDirectory()
	if err != nil {
		t.Fatalf("moduleDirectory() error = %v", err)
	}
	engineDir := filepath.Join(dir, filepath.FromSlash(expectedModuleReplacePath))
	if info, err := os.Stat(engineDir); err != nil || !info.IsDir() {
		t.Fatalf("pinned engine checkout %s is not available: %v", engineDir, err)
	}
	return dir
}

func fullDescriptorPath(t *testing.T, moduleDir string) string {
	t.Helper()
	path := filepath.Join(moduleDir, "..", "evidence", "nas_schema.descriptor.pb")
	if info, err := os.Stat(path); err != nil || info.IsDir() {
		t.Fatalf("full descriptor %s is not available: %v", path, err)
	}
	return path
}

func runProbe(t *testing.T, dir, binary string, args ...string) (string, string, int) {
	t.Helper()
	cmd := exec.Command(binary, args...)
	cmd.Dir = dir
	var stdout, stderr strings.Builder
	cmd.Stdout = &stdout
	cmd.Stderr = &stderr
	err := cmd.Run()
	if err == nil {
		return stdout.String(), stderr.String(), 0
	}
	var exitErr *exec.ExitError
	if !errors.As(err, &exitErr) {
		t.Fatalf("run %s: %v", binary, err)
	}
	return stdout.String(), stderr.String(), exitErr.ExitCode()
}

// isolatedGoEnv removes inherited Go build-argument controls so the tests
// exercise the policy under test instead of whatever the host shell exported.
// GOENV is part of the removal set; callers that want to test a persisted
// GOENV file pass an explicit override.
func isolatedGoEnv(overrides ...string) []string {
	env := make([]string, 0, len(os.Environ())+len(overrides))
	for _, entry := range os.Environ() {
		name := entry
		if i := strings.IndexByte(entry, '='); i >= 0 {
			name = entry[:i]
		}
		if strings.EqualFold(name, "GOFLAGS") ||
			strings.EqualFold(name, "GOENV") ||
			strings.EqualFold(name, "GOWORK") {
			continue
		}
		env = append(env, entry)
	}
	return append(env, overrides...)
}

func runControlledBuild(powershell, script, output string, extraEnv ...string) (string, error) {
	cmd := exec.Command(
		powershell, "-NoProfile", "-ExecutionPolicy", "Bypass",
		"-File", script, "-Output", output,
	)
	cmd.Env = isolatedGoEnv(extraEnv...)
	out, err := cmd.CombinedOutput()
	return string(out), err
}

func TestEP07ControlledBuildAndPreflightPass(t *testing.T) {
	powershell := requireWindowsPowerShell(t)
	moduleDir := probeModuleDirectory(t)
	pin := mustEnginePin(t).EngineCommit
	output := filepath.Join(t.TempDir(), "codecprobe.exe")
	script := filepath.Join(moduleDir, "build-probe.ps1")

	buildOutput, err := runControlledBuild(powershell, script, output)
	if err != nil {
		t.Fatalf("controlled build failed: %v\n%s", err, buildOutput)
	}
	if info, err := os.Stat(output); err != nil || info.IsDir() {
		t.Fatalf("controlled build produced no binary at %s: %v", output, err)
	}

	stdout, stderr, exitCode := runProbe(t, moduleDir, output, fullDescriptorPath(t, moduleDir))
	if exitCode != 0 {
		t.Fatalf("probe exit code = %d, want 0; stderr=%s", exitCode, stderr)
	}
	var report loadReport
	if err := json.Unmarshal([]byte(stdout), &report); err != nil {
		t.Fatalf("probe did not emit valid JSON: %v\n%s", err, stdout)
	}
	provenance := report.EngineProvenance
	if provenance == nil {
		t.Fatal("probe report has no engine_provenance")
	}
	if provenance.BuildEngineCommit != pin || provenance.RuntimeEngineCommit != pin || provenance.PinnedEngineCommit != pin {
		t.Fatalf("identity fields do not all equal pin %s: %+v", pin, provenance)
	}
	if !provenance.CommitMatch {
		t.Errorf("commit_match = false, want true")
	}
	if !provenance.WorktreeClean || provenance.PreflightStatus != "PASS" {
		t.Errorf("preflight did not pass: %+v", provenance)
	}
}

func TestEP08WrongBuildCommitBinaryFailsPreflightBeforeEvidence(t *testing.T) {
	moduleDir := probeModuleDirectory(t)
	pin := mustEnginePin(t).EngineCommit
	wrong := differentCommit(t, pin)
	output := filepath.Join(t.TempDir(), "codecprobe-wrong.exe")
	goBinary, err := exec.LookPath("go")
	if err != nil {
		t.Fatalf("cannot find go executable: %v", err)
	}

	cmd := exec.Command(goBinary, "build", "-ldflags", "-X main.buildEngineCommit="+wrong, "-o", output, ".")
	cmd.Dir = moduleDir
	cmd.Env = isolatedGoEnv("GOWORK=off", "GOENV=off")
	if buildOutput, err := cmd.CombinedOutput(); err != nil {
		t.Fatalf("building the wrong-identity test binary failed: %v\n%s", err, buildOutput)
	}

	descriptor := fullDescriptorPath(t, moduleDir)
	stdout, stderr, exitCode := runProbe(t, moduleDir, output, descriptor)
	if exitCode != 2 {
		t.Fatalf("wrong-identity probe exit code = %d, want 2; stdout=%q stderr=%q", exitCode, stdout, stderr)
	}
	if stdout != "" {
		t.Fatalf("wrong-identity probe emitted stdout evidence:\n%s", stdout)
	}
	if !strings.Contains(stderr, "preflight failed: build engine commit") {
		t.Fatalf("stderr does not report the build identity rejection: %s", stderr)
	}
	if strings.Contains(stderr, "read descriptor") {
		t.Fatalf("probe reached descriptor reading despite the wrong identity: %s", stderr)
	}

	missingDescriptor := filepath.Join(t.TempDir(), "must-not-be-read.descriptor.pb")
	stdout, stderr, exitCode = runProbe(t, moduleDir, output, missingDescriptor)
	if exitCode != 2 || stdout != "" {
		t.Fatalf("wrong-identity probe with an unreadable descriptor: exit=%d stdout=%q stderr=%q", exitCode, stdout, stderr)
	}
	if !strings.Contains(stderr, "preflight failed: build engine commit") || strings.Contains(stderr, "read descriptor") {
		t.Fatalf("probe checked the descriptor before the engine identity: %s", stderr)
	}
}

func TestControlledBuildDoesNotReplaceBinaryWhenGoBuildFails(t *testing.T) {
	powershell := requireWindowsPowerShell(t)
	moduleDir := probeModuleDirectory(t)
	output := filepath.Join(t.TempDir(), "codecprobe.exe")
	script := filepath.Join(moduleDir, "build-probe.ps1")

	buildOutput, err := runControlledBuild(powershell, script, output)
	if err != nil {
		t.Fatalf("initial controlled build failed: %v\n%s", err, buildOutput)
	}
	original, err := os.ReadFile(output)
	if err != nil {
		t.Fatalf("read initial binary: %v", err)
	}

	// GOFLAGS is no longer a way to force a compiler failure: a non-empty
	// GOFLAGS is rejected before the build starts (EP-09). An unsupported GOOS
	// lets go list resolve the module graph and makes the real go build step
	// fail, so this test still covers the temporary-output replacement logic.
	failedBuild, err := runControlledBuild(powershell, script, output, "GOOS=definitely-not-a-goos")
	if err == nil {
		t.Fatalf("controlled build unexpectedly succeeded with an invalid GOOS:\n%s", failedBuild)
	}
	if !strings.Contains(failedBuild, "go build failed with exit code") {
		t.Fatalf("controlled build did not fail at the go build step:\n%s", failedBuild)
	}
	if !strings.Contains(failedBuild, "unsupported GOOS/GOARCH pair") {
		t.Fatalf("controlled build did not report the go build platform failure:\n%s", failedBuild)
	}

	after, err := os.ReadFile(output)
	if err != nil {
		t.Fatalf("read binary after failed rebuild: %v", err)
	}
	if string(after) != string(original) {
		t.Fatal("a failed controlled build replaced the previously built binary")
	}
}

func TestBuildProbePowerShellRemoteIdentityMatchesGoNormalization(t *testing.T) {
	powershell := requireWindowsPowerShell(t)
	moduleDir := probeModuleDirectory(t)

	root := t.TempDir()
	probeDir := filepath.Join(root, "probe")
	if err := os.MkdirAll(probeDir, 0o755); err != nil {
		t.Fatalf("create probe copy: %v", err)
	}
	for _, name := range []string{"build-probe.ps1", "engine-pin.json", "go.mod", "go.sum"} {
		data, err := os.ReadFile(filepath.Join(moduleDir, name))
		if err != nil {
			t.Fatalf("read %s: %v", name, err)
		}
		if err := os.WriteFile(filepath.Join(probeDir, name), data, 0o644); err != nil {
			t.Fatalf("write %s: %v", name, err)
		}
	}

	engineDir := filepath.Join(root, "nas-codec-pinned")
	if err := os.MkdirAll(engineDir, 0o755); err != nil {
		t.Fatalf("create temporary engine: %v", err)
	}
	engineGoMod := "module github.com/odango-chan/nas-codec\n\ngo 1.26.2\n"
	if err := os.WriteFile(filepath.Join(engineDir, "go.mod"), []byte(engineGoMod), 0o644); err != nil {
		t.Fatalf("write temporary engine go.mod: %v", err)
	}

	runGit := func(args ...string) {
		t.Helper()
		cmd := exec.Command("git", args...)
		cmd.Env = isolatedGoEnv()
		if out, err := cmd.CombinedOutput(); err != nil {
			t.Fatalf("git %s: %v\n%s", strings.Join(args, " "), err, out)
		}
	}
	runGit("-C", engineDir, "init", "-q")
	runGit("-C", engineDir, "config", "user.email", "ep-att-02@example.invalid")
	runGit("-C", engineDir, "config", "user.name", "EP ATT 02")
	runGit("-C", engineDir, "add", "go.mod")
	runGit("-C", engineDir, "-c", "commit.gpgsign=false", "commit", "-q", "-m", "temporary remote identity probe")
	runGit("-C", engineDir, "remote", "add", "origin", "https://github.com/odango-chan/nas-codec.git")

	cases := []struct {
		name     string
		remote   string
		accepted bool
	}{
		{"https without suffix", "https://github.com/odango-chan/nas-codec", true},
		{"https with .git", "https://github.com/odango-chan/nas-codec.git", true},
		{"https with trailing slash", "https://github.com/odango-chan/nas-codec/", true},
		{"https with .git and trailing slash", "https://github.com/odango-chan/nas-codec.git/", true},
		{"http form with .git", "http://github.com/odango-chan/nas-codec.git", true},
		{"mixed-case HTTPS form", "HTTPS://GitHub.COM/odango-chan/NAS-CODEC.git", true},
		{"whitespace-wrapped HTTPS form", "  https://github.com/odango-chan/nas-codec.git  ", true},
		{"scp form with .git", "git@github.com:odango-chan/nas-codec.git", true},
		{"ssh form with .git", "ssh://git@github.com/odango-chan/nas-codec.git", true},
		{"other organization", "https://github.com/evil/nas-codec.git", false},
		{"other repository prefix", "https://github.com/odango-chan/nas-codec-fork.git", false},
		{"other domain", "https://gitlab.com/odango-chan/nas-codec.git", false},
		{"extra path", "https://github.com/odango-chan/nas-codec/extra", false},
		{"fake github domain", "https://github.com.evil.example/odango-chan/nas-codec.git", false},
	}
	script := filepath.Join(probeDir, "build-probe.ps1")
	for _, test := range cases {
		t.Run(test.name, func(t *testing.T) {
			if got := matchesExpectedRemote(test.remote); got != test.accepted {
				t.Fatalf("Go matchesExpectedRemote(%q) = %v, want %v", test.remote, got, test.accepted)
			}
			runGit("-C", engineDir, "remote", "set-url", "origin", test.remote)
			output := filepath.Join(t.TempDir(), "codecprobe.exe")
			buildOutput, err := runControlledBuild(powershell, script, output)
			if err == nil {
				t.Fatalf("build script accepted remote %q:\n%s", test.remote, buildOutput)
			}
			if test.accepted {
				if strings.Contains(buildOutput, "origin remote") {
					t.Fatalf("build script rejected accepted remote %q:\n%s", test.remote, buildOutput)
				}
				if !strings.Contains(buildOutput, "engine HEAD") {
					t.Fatalf("build script did not reach the engine HEAD check for accepted remote %q:\n%s", test.remote, buildOutput)
				}
				return
			}
			if !strings.Contains(buildOutput, "origin remote") || !strings.Contains(buildOutput, "is not odango-chan/nas-codec") {
				t.Fatalf("build script did not report the remote identity rejection for %q:\n%s", test.remote, buildOutput)
			}
		})
	}
}

func TestEP09ControlledBuildIsolatesGoBuildEnvironment(t *testing.T) {
	powershell := requireWindowsPowerShell(t)
	moduleDir := probeModuleDirectory(t)
	script := filepath.Join(moduleDir, "build-probe.ps1")

	output := filepath.Join(t.TempDir(), "codecprobe.exe")
	goEnvFile := filepath.Join(t.TempDir(), "go-env")
	goEnvContent := "GOFLAGS=-gcflags=all=-definitely-not-a-compiler-flag\n"
	if err := os.WriteFile(goEnvFile, []byte(goEnvContent), 0o644); err != nil {
		t.Fatalf("write temporary Go env file: %v", err)
	}

	var goEnvErr error
	t.Run("persisted GOENV GOFLAGS are not inherited", func(t *testing.T) {
		buildOutput, err := runControlledBuild(powershell, script, output, "GOENV="+goEnvFile)
		goEnvErr = err
		if err != nil {
			t.Fatalf("controlled build inherited the persisted GOENV GOFLAGS: %v\n%s", err, buildOutput)
		}
		if info, statErr := os.Stat(output); statErr != nil || info.IsDir() {
			t.Fatalf("controlled build produced no binary at %s: %v", output, statErr)
		}
	})
	if goEnvErr != nil {
		t.Fatal("cannot continue EP-09 preservation checks because the GOENV isolation build failed")
	}

	existingBefore, err := os.ReadFile(output)
	if err != nil {
		t.Fatalf("read existing EP-09 binary: %v", err)
	}
	evidencePath := filepath.Join(moduleDir, "..", "evidence", "codec-probe.json")
	evidenceBefore, err := os.ReadFile(evidencePath)
	if err != nil {
		t.Fatalf("read recorded probe evidence before EP-09: %v", err)
	}
	outputDir := filepath.Dir(output)
	entriesBefore, err := os.ReadDir(outputDir)
	if err != nil {
		t.Fatalf("read EP-09 output directory before overlay test: %v", err)
	}

	engineDir, err := filepath.Abs(filepath.Join(moduleDir, filepath.FromSlash(expectedModuleReplacePath)))
	if err != nil {
		t.Fatalf("resolve engine checkout: %v", err)
	}
	sourceFile := filepath.Join(engineDir, "decode.go")
	sourceData, err := os.ReadFile(sourceFile)
	if err != nil {
		t.Fatalf("read engine decode.go: %v", err)
	}
	replacement := filepath.Join(t.TempDir(), "decode.go")
	replacementData := append(append([]byte{}, sourceData...), []byte("\n// EP-09 overlay source marker\n")...)
	if err := os.WriteFile(replacement, replacementData, 0o644); err != nil {
		t.Fatalf("write overlay source: %v", err)
	}
	overlayPath := filepath.Join(t.TempDir(), "ep09-overlay.json")
	overlay := struct {
		Replace map[string]string `json:"Replace"`
	}{
		Replace: map[string]string{sourceFile: replacement},
	}
	overlayJSON, err := json.Marshal(overlay)
	if err != nil {
		t.Fatalf("encode overlay JSON: %v", err)
	}
	if err := os.WriteFile(overlayPath, overlayJSON, 0o644); err != nil {
		t.Fatalf("write overlay JSON: %v", err)
	}
	overlayFlag := "-overlay=" + filepath.ToSlash(overlayPath)
	if strings.ContainsAny(overlayFlag, " \t") {
		overlayFlag = `"` + overlayFlag + `"`
	}

	t.Run("GOFLAGS overlay is rejected before go build", func(t *testing.T) {
		buildOutput, err := runControlledBuild(powershell, script, output, "GOFLAGS="+overlayFlag)
		if err == nil {
			t.Fatalf("controlled build accepted an injected GOFLAGS overlay:\n%s", buildOutput)
		}
		if !strings.Contains(buildOutput, "GOFLAGS") || !strings.Contains(buildOutput, "refusing to build") {
			t.Fatalf("build failure did not report the GOFLAGS policy rejection:\n%s", buildOutput)
		}
		if strings.Contains(buildOutput, "go build failed") || strings.Contains(buildOutput, "go list") {
			t.Fatalf("GOFLAGS rejection happened after a Go command ran:\n%s", buildOutput)
		}
		if strings.Contains(buildOutput, `"engine_provenance"`) || strings.Contains(buildOutput, `"descriptor_sha256"`) {
			t.Fatalf("rejected build emitted probe evidence JSON:\n%s", buildOutput)
		}
		existingAfter, err := os.ReadFile(output)
		if err != nil {
			t.Fatalf("read existing binary after rejected build: %v", err)
		}
		if string(existingAfter) != string(existingBefore) {
			t.Fatal("rejected build replaced the existing probe binary")
		}
		entriesAfter, err := os.ReadDir(outputDir)
		if err != nil {
			t.Fatalf("read output directory after rejected build: %v", err)
		}
		if len(entriesAfter) != len(entriesBefore) {
			t.Fatalf("rejected build left files in the output directory: before=%d after=%d", len(entriesBefore), len(entriesAfter))
		}
		for i := range entriesAfter {
			if entriesAfter[i].Name() != entriesBefore[i].Name() {
				t.Fatalf("rejected build changed output directory entry %d: before=%q after=%q", i, entriesBefore[i].Name(), entriesAfter[i].Name())
			}
		}
		evidenceAfter, err := os.ReadFile(evidencePath)
		if err != nil {
			t.Fatalf("read recorded probe evidence after EP-09: %v", err)
		}
		if string(evidenceAfter) != string(evidenceBefore) {
			t.Fatal("rejected build changed the recorded probe evidence")
		}
	})
}
