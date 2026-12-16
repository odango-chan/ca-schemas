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
		"git@github.com:odango-chan/nas-codec.git",
		"git@github.com:odango-chan/nas-codec",
		"https://github.com/odango-chan/nas-codec.git",
		"https://github.com/odango-chan/nas-codec",
		"ssh://git@github.com/odango-chan/nas-codec.git",
	}
	for _, remote := range accepted {
		if !matchesExpectedRemote(remote) {
			t.Errorf("matchesExpectedRemote(%q) = false, want true", remote)
		}
	}
	rejected := []string{
		"",
		"https://github.com/odango-chan/nas-codec-fork.git",
		"https://github.com/evil/nas-codec.git",
		"https://evil.example/github.com/odango-chan/nas-codec.git",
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

func TestEP07ControlledBuildAndPreflightPass(t *testing.T) {
	powershell := requireWindowsPowerShell(t)
	moduleDir := probeModuleDirectory(t)
	pin := mustEnginePin(t).EngineCommit
	output := filepath.Join(t.TempDir(), "codecprobe.exe")
	script := filepath.Join(moduleDir, "build-probe.ps1")

	buildOutput, err := exec.Command(
		powershell, "-NoProfile", "-ExecutionPolicy", "Bypass",
		"-File", script, "-Output", output,
	).CombinedOutput()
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
	cmd.Env = append(os.Environ(), "GOWORK=off")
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

	buildOutput, err := exec.Command(
		powershell, "-NoProfile", "-ExecutionPolicy", "Bypass",
		"-File", script, "-Output", output,
	).CombinedOutput()
	if err != nil {
		t.Fatalf("initial controlled build failed: %v\n%s", err, buildOutput)
	}
	original, err := os.ReadFile(output)
	if err != nil {
		t.Fatalf("read initial binary: %v", err)
	}

	cmd := exec.Command(
		powershell, "-NoProfile", "-ExecutionPolicy", "Bypass",
		"-File", script, "-Output", output,
	)
	cmd.Dir = moduleDir
	cmd.Env = append(os.Environ(), "GOWORK=off", "GOFLAGS=-gcflags=all=-definitely-not-a-compiler-flag")
	failedBuild, err := cmd.CombinedOutput()
	if err == nil {
		t.Fatalf("controlled build unexpectedly succeeded with an invalid compiler flag:\n%s", failedBuild)
	}
	if !strings.Contains(string(failedBuild), "go build failed with exit code") {
		t.Fatalf("controlled build did not fail at the go build step:\n%s", failedBuild)
	}

	after, err := os.ReadFile(output)
	if err != nil {
		t.Fatalf("read binary after failed rebuild: %v", err)
	}
	if string(after) != string(original) {
		t.Fatal("a failed controlled build replaced the previously built binary")
	}
}
