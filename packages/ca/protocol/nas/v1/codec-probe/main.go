// Probe: load a NAS descriptor set with the pinned nas-codec and exercise
// Load -> Decode -> Encode. Usage:
//
//	codecprobe <descriptor.pb> [hexvector ...]
//
// Before doing any work the probe verifies the engine it was actually built
// against (the replaced Go module) and records that provenance in the report.
// The structured error_offset comes from nascodec.Error.Offset. A readable
// error_location in the recorded evidence is human-authored description, not an
// engine output.
package main

import (
	"crypto/sha256"
	_ "embed"
	"encoding/hex"
	"encoding/json"
	"errors"
	"fmt"
	"go/version"
	"os"
	"os/exec"
	"path/filepath"
	"runtime"
	"runtime/debug"
	"strings"
	"time"

	nascodec "github.com/odango-chan/nas-codec"
	"google.golang.org/protobuf/proto"
	"google.golang.org/protobuf/reflect/protoreflect"
	"google.golang.org/protobuf/types/dynamicpb"
)

const (
	engineRepository          = "odango-chan/nas-codec"
	engineModule              = "github.com/odango-chan/nas-codec"
	expectedModuleReplacePath = "../nas-codec-pinned"
	enginePinFile             = "engine-pin.json"
)

// buildEngineCommit is injected by the controlled build script from the
// verified Git HEAD of the replaced engine checkout. A raw go build leaves it
// empty, and preflight then fails closed.
var buildEngineCommit = ""

//go:embed engine-pin.json
var enginePinJSON []byte

type enginePin struct {
	EngineCommit string `json:"engine_commit"`
}

type loadReport struct {
	Descriptor       string            `json:"descriptor"`
	DescriptorSHA256 string            `json:"descriptor_sha256"`
	DescriptorSize   int               `json:"descriptor_bytes"`
	Loaded           bool              `json:"loaded"`
	ErrorCode        string            `json:"error_code,omitempty"`
	ErrorMessage     string            `json:"error_message,omitempty"`
	ErrorOffset      *int              `json:"error_offset"`
	ErrorRuleID      string            `json:"error_rule_id,omitempty"`
	ErrorField       string            `json:"error_field,omitempty"`
	SchemaVersion    string            `json:"schema_version,omitempty"`
	RegistryVer      uint32            `json:"registry_version,omitempty"`
	Messages         int               `json:"messages,omitempty"`
	Vectors          []vectorReport    `json:"vectors,omitempty"`
	Exchange         map[string]any    `json:"python_go_exchange,omitempty"`
	EngineProvenance *engineProvenance `json:"engine_provenance,omitempty"`
}

type vectorReport struct {
	Hex                string `json:"hex"`
	Decoded            bool   `json:"decoded"`
	ErrorCode          string `json:"error_code,omitempty"`
	ErrorMsg           string `json:"error_message,omitempty"`
	ErrorOffset        *int   `json:"error_offset"`
	RuleID             string `json:"error_rule_id,omitempty"`
	Field              string `json:"error_field,omitempty"`
	Message            string `json:"message_type,omitempty"`
	Fields             int    `json:"populated_fields,omitempty"`
	ProtoBytes         int    `json:"protobuf_bytes,omitempty"`
	Encoded            bool   `json:"encoded"`
	EncodeErr          string `json:"encode_error,omitempty"`
	EncodeErrorCode    string `json:"encode_error_code,omitempty"`
	EncodeErrorMessage string `json:"encode_error_message,omitempty"`
	EncodeErrorOffset  *int   `json:"encode_error_offset"`
	EncodeErrorRuleID  string `json:"encode_error_rule_id,omitempty"`
	EncodeErrorField   string `json:"encode_error_field,omitempty"`
	RoundTrip          bool   `json:"round_trip_equal"`
	OutHex             string `json:"encoded_hex,omitempty"`
}

type engineProvenance struct {
	Repository          string `json:"repository"`
	PinnedEngineCommit  string `json:"pinned_engine_commit"`
	BuildEngineCommit   string `json:"build_engine_commit"`
	RuntimeEngineCommit string `json:"runtime_engine_commit"`
	CommitMatch         bool   `json:"commit_match"`
	WorktreeClean       bool   `json:"worktree_clean"`
	ModuleReplacePath   string `json:"module_replace_path"`
	GoVersion           string `json:"go_version"`
	GoRequiredVersion   string `json:"go_required_version"`
	ProbeTime           string `json:"probe_time"`
	PreflightStatus     string `json:"preflight_status"`
}

type errorInfo struct {
	Code    string
	RuleID  string
	Field   string
	Message string
	Offset  *int
}

// errInfo extracts the engine's structured error metadata. Offset is copied
// verbatim from nascodec.Error.Offset. For ordinary errors it may be a 0-based
// offset into the full NAS input; nested IE-value decoders may report an offset
// relative to the IE value buffer instead. Offset is nil when the engine
// reports -1 or the error is not an engine error.
func errInfo(err error) errorInfo {
	info := errorInfo{Message: err.Error()}
	var e *nascodec.Error
	if errors.As(err, &e) {
		info.Code = string(e.Code)
		info.RuleID = e.RuleID
		info.Field = e.Field
		if e.Message != "" {
			info.Message = e.Message
		}
		if e.Offset >= 0 {
			offset := e.Offset
			info.Offset = &offset
		}
	}
	return info
}

func matchesExpectedReplacePath(path string) bool {
	return filepath.ToSlash(filepath.Clean(path)) == expectedModuleReplacePath
}

func isCommitSHA(commit string) bool {
	if len(commit) != 40 || strings.ToLower(commit) != commit {
		return false
	}
	_, err := hex.DecodeString(commit)
	return err == nil
}

func loadEnginePin() (enginePin, error) {
	var pin enginePin
	if err := json.Unmarshal(enginePinJSON, &pin); err != nil {
		return enginePin{}, fmt.Errorf("parse embedded %s: %w", enginePinFile, err)
	}
	pin.EngineCommit = strings.TrimSpace(pin.EngineCommit)
	if !isCommitSHA(pin.EngineCommit) {
		return enginePin{}, fmt.Errorf("%s engine_commit %q must be a 40-character lowercase hexadecimal Git commit", enginePinFile, pin.EngineCommit)
	}
	return pin, nil
}

func validateBuildEngineCommit(pinCommit, buildCommit string) error {
	buildCommit = strings.TrimSpace(buildCommit)
	switch {
	case buildCommit == "":
		return errors.New("build engine commit is missing; build the probe with the controlled build script")
	case !isCommitSHA(buildCommit):
		return fmt.Errorf("build engine commit %q is not a 40-character lowercase hexadecimal Git commit", buildCommit)
	}
	if !strings.EqualFold(buildCommit, pinCommit) {
		return fmt.Errorf("build engine commit %s does not match pinned engine commit %s", buildCommit, pinCommit)
	}
	return nil
}

// normalizeRemoteURL keeps the remote identity comparison in one place. It
// deliberately accepts only the GitHub forms listed by matchesExpectedRemote;
// normalization never broadens the host, organization or repository path.
func normalizeRemoteURL(remote string) string {
	normalized := strings.ToLower(strings.TrimSpace(remote))
	normalized = strings.TrimSuffix(normalized, "/")
	normalized = strings.TrimSuffix(normalized, ".git")
	return normalized
}

// matchesExpectedRemote must stay in lockstep with Test-EngineRemote in
// build-probe.ps1: trim whitespace, lowercase, drop one trailing slash, drop a
// .git suffix, then require an exact match of an allowed GitHub form and the
// full repository path.
func matchesExpectedRemote(remote string) bool {
	normalized := normalizeRemoteURL(remote)
	const repositoryPath = "odango-chan/nas-codec"
	for _, prefix := range []string{
		"git@github.com:",
		"https://github.com/",
		"http://github.com/",
		"ssh://git@github.com/",
	} {
		if normalized == prefix+repositoryPath {
			return true
		}
	}
	return false
}

type engineIdentity struct {
	PinnedCommit      string
	BuildCommit       string
	RuntimeCommit     string
	ModuleReplacePath string
	Remote            string
	WorktreeStatus    string
}

// validateEngineIdentity checks the complete identity chain: the commit
// injected at build time, the pin embedded in the binary and the HEAD of the
// checkout currently on disk must all agree. Replace path, origin remote and
// worktree cleanliness are checked at the same time.
func validateEngineIdentity(identity engineIdentity) error {
	if !isCommitSHA(identity.PinnedCommit) {
		return fmt.Errorf("pinned engine commit %q is not a 40-character lowercase hexadecimal Git commit", identity.PinnedCommit)
	}
	if err := validateBuildEngineCommit(identity.PinnedCommit, identity.BuildCommit); err != nil {
		return err
	}
	if !strings.EqualFold(identity.RuntimeCommit, identity.PinnedCommit) {
		return fmt.Errorf("runtime engine HEAD %s does not match pinned engine commit %s", identity.RuntimeCommit, identity.PinnedCommit)
	}
	if !strings.EqualFold(identity.BuildCommit, identity.RuntimeCommit) {
		return fmt.Errorf("build engine commit %s does not match runtime engine HEAD %s", identity.BuildCommit, identity.RuntimeCommit)
	}
	if !matchesExpectedReplacePath(identity.ModuleReplacePath) {
		return fmt.Errorf("actual module replace path %q does not match expected %q", identity.ModuleReplacePath, expectedModuleReplacePath)
	}
	if !matchesExpectedRemote(identity.Remote) {
		return fmt.Errorf("engine origin remote %q is not %s", identity.Remote, engineRepository)
	}
	if identity.WorktreeStatus != "" {
		first := strings.Split(identity.WorktreeStatus, "\n")[0]
		return fmt.Errorf("engine worktree is not clean (%s)", first)
	}
	return nil
}

func moduleDirectory() (string, error) {
	if _, file, _, ok := runtime.Caller(0); ok {
		if dir, err := filepath.Abs(filepath.Dir(file)); err == nil && hasGoMod(dir) {
			return dir, nil
		}
	}
	dir, err := os.Getwd()
	if err != nil {
		return "", err
	}
	for {
		if hasGoMod(dir) {
			return dir, nil
		}
		parent := filepath.Dir(dir)
		if parent == dir {
			break
		}
		dir = parent
	}
	return "", errors.New("cannot locate the probe go.mod")
}

func hasGoMod(dir string) bool {
	info, err := os.Stat(filepath.Join(dir, "go.mod"))
	return err == nil && !info.IsDir()
}

func requiredGoVersion(goModPath string) (string, error) {
	data, err := os.ReadFile(goModPath)
	if err != nil {
		return "", fmt.Errorf("read go.mod: %w", err)
	}
	for _, line := range strings.Split(string(data), "\n") {
		fields := strings.Fields(line)
		if len(fields) >= 2 && fields[0] == "go" {
			return fields[1], nil
		}
	}
	return "", errors.New("go.mod has no go directive")
}

func gitOutput(dir string, args ...string) (string, error) {
	cmdArgs := append([]string{"-C", dir}, args...)
	cmd := exec.Command("git", cmdArgs...)
	var stderr strings.Builder
	cmd.Stderr = &stderr
	out, err := cmd.Output()
	if err != nil {
		detail := strings.TrimSpace(stderr.String())
		if detail != "" {
			return "", fmt.Errorf("git %s: %s", strings.Join(args, " "), detail)
		}
		return "", fmt.Errorf("git %s: %w", strings.Join(args, " "), err)
	}
	return strings.TrimSpace(string(out)), nil
}

// preflight proves that the engine actually compiled into this probe is the
// pinned checkout, not merely that the report claims so. The build-time
// commitment is checked against the embedded pin and the runtime checkout.
// Any failure aborts the probe before it can read a descriptor or emit evidence.
func preflight() (*engineProvenance, error) {
	pin, err := loadEnginePin()
	if err != nil {
		return nil, err
	}
	if err := validateBuildEngineCommit(pin.EngineCommit, buildEngineCommit); err != nil {
		return nil, err
	}

	moduleDir, err := moduleDirectory()
	if err != nil {
		return nil, err
	}
	required, err := requiredGoVersion(filepath.Join(moduleDir, "go.mod"))
	if err != nil {
		return nil, err
	}
	actualGo := runtime.Version()
	if !version.IsValid(actualGo) || version.Compare(actualGo, "go"+required) < 0 {
		return nil, fmt.Errorf("go toolchain %s does not meet the go.mod requirement %s", actualGo, required)
	}

	buildInfo, ok := debug.ReadBuildInfo()
	if !ok {
		return nil, errors.New("cannot read Go build info for engine provenance")
	}
	var engine *debug.Module
	for _, dep := range buildInfo.Deps {
		if dep.Path == engineModule {
			engine = dep
			break
		}
	}
	if engine == nil {
		return nil, fmt.Errorf("build info has no dependency on %s", engineModule)
	}
	if engine.Replace == nil {
		return nil, fmt.Errorf("build info has no replace for %s", engineModule)
	}
	replacePath := filepath.ToSlash(filepath.Clean(engine.Replace.Path))
	if !matchesExpectedReplacePath(replacePath) {
		return nil, fmt.Errorf("actual module replace path %q does not match expected %q", replacePath, expectedModuleReplacePath)
	}

	engineDir := filepath.Join(moduleDir, filepath.FromSlash(replacePath))
	if resolved, err := filepath.Abs(engineDir); err == nil {
		engineDir = resolved
	}
	if info, err := os.Stat(engineDir); err != nil || !info.IsDir() {
		return nil, fmt.Errorf("engine checkout %s does not exist", expectedModuleReplacePath)
	}
	remote, err := gitOutput(engineDir, "config", "--get", "remote.origin.url")
	if err != nil {
		return nil, fmt.Errorf("cannot read engine origin remote: %w", err)
	}
	head, err := gitOutput(engineDir, "rev-parse", "HEAD")
	if err != nil {
		return nil, fmt.Errorf("cannot read engine HEAD: %w", err)
	}
	status, err := gitOutput(engineDir, "status", "--porcelain")
	if err != nil {
		return nil, fmt.Errorf("cannot read engine worktree status: %w", err)
	}
	if err := validateEngineIdentity(engineIdentity{
		PinnedCommit:      pin.EngineCommit,
		BuildCommit:       buildEngineCommit,
		RuntimeCommit:     head,
		ModuleReplacePath: replacePath,
		Remote:            remote,
		WorktreeStatus:    status,
	}); err != nil {
		return nil, err
	}

	return &engineProvenance{
		Repository:          engineRepository,
		PinnedEngineCommit:  pin.EngineCommit,
		BuildEngineCommit:   buildEngineCommit,
		RuntimeEngineCommit: head,
		CommitMatch:         strings.EqualFold(buildEngineCommit, pin.EngineCommit) && strings.EqualFold(head, pin.EngineCommit),
		WorktreeClean:       true,
		ModuleReplacePath:   replacePath,
		GoVersion:           actualGo,
		GoRequiredVersion:   required,
		ProbeTime:           time.Now().Format(time.RFC3339),
		PreflightStatus:     "PASS",
	}, nil
}

func populated(msg proto.Message) int {
	n := 0
	msg.ProtoReflect().Range(func(_ protoreflect.FieldDescriptor, _ protoreflect.Value) bool {
		n++
		return true
	})
	return n
}

func main() {
	if len(os.Args) < 2 {
		fmt.Fprintln(os.Stderr, "usage: codecprobe <descriptor.pb> [hexvector ...]")
		os.Exit(2)
	}
	provenance, err := preflight()
	if err != nil {
		fmt.Fprintln(os.Stderr, "preflight failed:", err)
		os.Exit(2)
	}
	descPath := os.Args[1]
	data, err := os.ReadFile(descPath)
	if err != nil {
		fmt.Fprintln(os.Stderr, "read descriptor:", err)
		os.Exit(2)
	}
	digest := sha256.Sum256(data)
	report := loadReport{
		Descriptor:       descPath,
		DescriptorSHA256: hex.EncodeToString(digest[:]),
		DescriptorSize:   len(data),
		EngineProvenance: provenance,
	}
	opts := nascodec.LoadOptions{}
	if v := strings.TrimSpace(os.Getenv("PROBE_ACCEPT_REGISTRY")); v != "" {
		for _, part := range strings.Split(v, ",") {
			var n uint32
			if _, err := fmt.Sscanf(strings.TrimSpace(part), "%d", &n); err == nil {
				opts.SupportedRegistryVersions = append(opts.SupportedRegistryVersions, n)
			}
		}
	}
	schema, err := nascodec.Load(data, opts)
	if err != nil {
		info := errInfo(err)
		report.ErrorCode = info.Code
		report.ErrorRuleID = info.RuleID
		report.ErrorField = info.Field
		report.ErrorMessage = info.Message
		report.ErrorOffset = info.Offset
		enc, _ := json.MarshalIndent(report, "", "  ")
		fmt.Println(string(enc))
		os.Exit(0)
	}
	report.Loaded = true
	report.SchemaVersion = schema.SchemaVersion()
	report.RegistryVer = schema.RulesRegistryVersion()
	report.Messages = len(schema.Messages())

	ctx := map[string]bool{}
	if v := strings.TrimSpace(os.Getenv("PROBE_CONTEXT")); v != "" {
		for _, key := range strings.Split(v, ",") {
			ctx[strings.TrimSpace(key)] = true
		}
	}
	for _, hv := range os.Args[2:] {
		hv = strings.TrimSpace(hv)
		wire, herr := hex.DecodeString(strings.ReplaceAll(hv, " ", ""))
		vr := vectorReport{Hex: hv}
		if herr != nil {
			vr.ErrorMsg = "bad hex: " + herr.Error()
			report.Vectors = append(report.Vectors, vr)
			continue
		}
		decoded, derr := schema.Decode(wire, nascodec.DecodeOptions{})
		if derr != nil {
			info := errInfo(derr)
			vr.ErrorCode = info.Code
			vr.RuleID = info.RuleID
			vr.Field = info.Field
			vr.ErrorMsg = info.Message
			vr.ErrorOffset = info.Offset
			report.Vectors = append(report.Vectors, vr)
			continue
		}
		vr.Decoded = true
		vr.Message = decoded.MessageType.Meta.Name
		if pb, perr := proto.Marshal(decoded.Message); perr == nil {
			vr.ProtoBytes = len(pb)
		}
		vr.Fields = populated(decoded.Message)
		encoded, eerr := schema.Encode(decoded.Message, nascodec.EncodeOptions{Context: ctx})
		if eerr != nil {
			info := errInfo(eerr)
			vr.EncodeErr = strings.TrimSpace(info.Code + " " + info.RuleID + " " + info.Field + " " + info.Message)
			vr.EncodeErrorCode = info.Code
			vr.EncodeErrorMessage = info.Message
			vr.EncodeErrorOffset = info.Offset
			vr.EncodeErrorRuleID = info.RuleID
			vr.EncodeErrorField = info.Field
		} else {
			vr.Encoded = true
			vr.OutHex = hex.EncodeToString(encoded)
			vr.RoundTrip = strings.EqualFold(vr.OutHex, strings.ReplaceAll(hv, " ", ""))
		}
		report.Vectors = append(report.Vectors, vr)
	}
	// Optional Python -> Go protobuf exchange: unmarshal a protobuf binary
	// produced by Python, then encode it through the engine.
	if pbFile := strings.TrimSpace(os.Getenv("PROBE_PB_FILE")); pbFile != "" {
		fullName := strings.TrimSpace(os.Getenv("PROBE_PB_MESSAGE"))
		pb, rerr := os.ReadFile(pbFile)
		exchange := map[string]any{"pb_file": pbFile, "message": fullName}
		if rerr != nil {
			exchange["error"] = rerr.Error()
		} else {
			mt, ok := schema.MessageByFullName(protoreflect.FullName(fullName))
			if !ok {
				exchange["error"] = "message not found in schema"
			} else {
				msg := dynamicpb.NewMessage(mt.Desc)
				if uerr := proto.Unmarshal(pb, msg); uerr != nil {
					exchange["error"] = "unmarshal: " + uerr.Error()
				} else {
					exchange["proto_bytes_in"] = len(pb)
					exchange["populated_fields"] = populated(msg)
					out, eerr := schema.Encode(msg, nascodec.EncodeOptions{Context: ctx})
					if eerr != nil {
						info := errInfo(eerr)
						exchange["encode_error"] = strings.TrimSpace(info.Code + " " + info.RuleID + " " + info.Field + " " + info.Message)
						exchange["encode_error_code"] = info.Code
						exchange["encode_error_rule_id"] = info.RuleID
						exchange["encode_error_field"] = info.Field
						exchange["encode_error_message"] = info.Message
						exchange["encode_error_offset"] = info.Offset
					} else {
						exchange["encoded_hex"] = hex.EncodeToString(out)
						exchange["encoded"] = true
					}
				}
			}
		}
		report.Exchange = exchange
	}
	enc, _ := json.MarshalIndent(report, "", "  ")
	fmt.Println(string(enc))
}
