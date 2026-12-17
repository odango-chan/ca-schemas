# nas-codec auxiliary probe (section G)

This directory holds the CA-authored harness that exercises the committed
`FileDescriptorSet` with the independent **nas-codec** engine at the pinned
commit in [`engine-pin.json`](engine-pin.json). It is a verification harness,
not a protocol model, and it is **not** part of regular CI. A one-off validation workflow was used for the latest full-descriptor Load, then removed.

Recorded current results: [`../evidence/codec-probe.json`](../evidence/codec-probe.json).

## Latest full-descriptor Load (2026-12-17, evidence version 7)

The latest one-off controlled probe used the untrimmed descriptor
`evidence/nas_schema.descriptor.pb` (SHA-256
`b04b04b47ac4d574c8d116785ce32520f4c3904841f53a6343b6dddb943a2007`, 1,241,029 bytes, schema 2.2.0, registry v5, 833 rules)
and the exact nas-codec PR #6 head `e4060d18c2eb0e2d10463d3a13bf413302152a84`. It ran on Go 1.26.2
against ca-schemas checkout `f9d5b432706f24acf2add0639def3c4e4de889fc` (probe workflow run
`49953687204`). The embedded pin, build-time commit and runtime Git HEAD all
matched; the engine worktree was clean and the module replacement was
`../nas-codec-pinned`.

| Check | Latest result |
|---|---|
| Full DescriptorSet `Load(descriptor, LoadOptions{})` | **PASS**; native registry v5; 58 NAS messages |
| Engine identity preflight | **PASS**; pin/build/runtime commit match and clean worktree |
| Probe harness `go test ./...` | **PASS** |
| nas-codec PR #6 build, vet, format, tests and race tests | **PASS** (workflow run `49952631172`) |
| ca-schemas NAS schema validation | **PASS** (workflow run `49952486990`) |
| Full-descriptor Decode / Encode / Round-trip | **NOT_RUN** |
| Rule Interpreter, Presence/Readiness Runtime and security runtime | **NOT_RUN** |
| OpenAMSM C-oracle | **NOT_RUN** |

This proves structural Loader acceptance only. It does not claim that the
full descriptor is runtime-decodable/encodable, that every rule executes, or
that NAS security processing exists. The one-off probe workflow was removed
after evidence capture; it is not a permanent cross-repository CI dependency.

### Historical 0xC9 verification subsets (2026-12-16)

These retained diagnostic results were generated with descriptor SHA-256
`33d44f99325a9074f5f2fce9d67a71175e6725bbb95361297e64d9e92a6fb6cc` and engine commit `777de33fb857899ee10fb528adbe677435d64dc6`; they were not rerun
in the latest 2026-12-17 full-descriptor probe. Both subsets come from
`scripts/build_nas_codec_probe_subset.py` and are written outside the repository. The retained files are closed over the complete
`FileDescriptorProto.dependency` graph, including the dependency-only
`nas_5gmm_common.proto` (zero messages). Repeated generation is byte-identical.

| Subset | Rules reachable | Rules kept | Rules filtered | Descriptor bytes | Descriptor sha256 | Load |
|---|---:|---:|---:|---:|---|---|
| 108-rule subset | 108 | 108 | 0 | 205,395 | `a73f18395a1272df3d50331196faa0eb83259a40b4693f818898e547bff9d929` | **PASS** (1 `nas_message`) |
| 100-rule subset (`--filter-unsupported`) | 108 | 100 | 8 | 199,486 | `685d4b3869644f9a1628a790763e1b749d3c96146228ff0fa25b6cf3c4f49567` | **PASS** (1 `nas_message`) |

The eight filtered rules are:
`R-DELEGATED-UNKNOWN-PACKET-FILTER-COMPONENT`,
`R-EPCO-CONTAINER-LENGTH-WIDTH`,
`R-EPCO-PROTOCOL-OPTION-LENGTH-WIDTH`,
`R-MAPPED-EPS-LEGACY-IEI-7F`,
`R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT`,
`R-QOSRULE-TRAILER-OCTETS`,
`R-SERVICE-LEVEL-AA-PARAMETER-LENGTH-WIDTH` and
`R-SERVICE-LEVEL-AA-PAYLOAD-PAIRING`.

### Historical 0xC9 subset vector/runtime results

| Vector | 108-rule subset | 100-rule filtered subset |
|---|---|---|
| `2e0501c9` | decode 4 fields → encode → round-trip equal **PASS** | **PASS**, same |
| `2e0501c9591a` (5GSM cause) | decode 5 fields → encode → round-trip equal **PASS** | **PASS**, same |
| `2e0501c9280100` (5GSM capability) | decode 5 fields → encode → round-trip equal **PASS** | **PASS**, same |
| `2e0501c92a0100` (unknown IEI 0x2A) | **FAIL** `UNKNOWN_IEI`, `error_offset=4` | **FAIL** `UNKNOWN_IEI`, `error_offset=4` |
| `7e00640f` (5GMM STATUS, outside the subset) | **FAIL** `UNKNOWN_EPD`, `error_offset=0` | **FAIL** `UNKNOWN_EPD`, `error_offset=0` |
| `2e0501c9730000` (outer length too short) | **FAIL** `INCOMPLETE_RULE`, rule `R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT`, field `non_3gpp_delay_budget`, `error_offset=null` | **FAIL** `INVALID_LENGTH`, field `non_3gpp_delay_budget`, `error_offset=null` |
| `2e0501c9730003000001` (valid outer length, incomplete inner list) | **FAIL** `INCOMPLETE_RULE`, rule `R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT`, field `non_3gpp_delay_budget`, `error_offset=null` | **FAIL** `UNSUPPORTED_RULE`, field `non_3gpp_delay_budget`, `error_offset=0` |

`error_offset` is copied verbatim from `nascodec.Error.Offset` (the 0-based
octet-offset field; `null` means the engine reported `-1` or the error is not an
engine error). `error_location` in the evidence JSON is a human-authored
readable description, **not** an engine output; the evidence records that
provenance separately. The pinned engine's nested IE-value decoder can report an
offset relative to the IE value buffer rather than the full NAS input (the
100-rule `UNSUPPORTED_RULE` vector reports `0`, while its IE value starts at NAS
octet 7); the harness records the engine value verbatim and does not reinterpret
it.

### Historical valid-outer-length INCOMPLETE vector

The vector `2e0501c9730003000001` was re-derived from the committed descriptor,
not assumed from the candidate:

- Header: EPD `0x2E` (5GSM), PDU session identity `0x05`, procedure transaction
  identity `0x01`, message type `0xC9` (PDU SESSION MODIFICATION REQUEST).
- IE: IEI `0x73` (`non_3gpp_delay_budget`), format TLV-E (two-octet length),
  length `0x0003`, value `00 00 01`.
- Value: two-octet delay budget `0x0000`, then the flag octet `0x01`; PFPI
  (bit 1) = 1, QFIPI (bit 2) = 0, spare bits 8..3 = 0. The three-octet value
  satisfies `value_min_octets: 3`.
- PFPI=1 requires the packet filter list, but the value has no octets left and
  the rule `R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT` is `INCOMPLETE` because the
  list boundary is not derivable.

Expected and actual behaviour: the 108-rule subset identifies the INCOMPLETE
rule and fails closed with `INCOMPLETE_RULE`; the 100-rule subset has filtered
that rule out and must still fail closed rather than silently decode. It fails
with `UNSUPPORTED_RULE` because the repeated `delay_budgets` field no longer
has an element-layout rule. Neither subset silently succeeds. The older vector
`2e0501c9730000` only triggers the outer minimum-length check on the filtered
subset (`INVALID_LENGTH`).

### Engine preflight

Before reading the descriptor, the harness verifies:

- The binary contains a build-time commit injected by the controlled build
  script. A raw `go build` leaves it empty and fails preflight.
- The build-time commit equals the commit embedded from `engine-pin.json`.
- The runtime replaced checkout's `git rev-parse HEAD` equals the pin and the
  build-time commit.
- The module replace path actually compiled into the binary is
  `../nas-codec-pinned`.
- The replaced checkout's origin remote is `odango-chan/nas-codec`, and
  `git status --porcelain` is empty.
- The Go toolchain satisfies the `go` directive in `go.mod`.

Any preflight failure aborts with exit status 2 before a descriptor is read or
a report can be emitted. The report and the evidence record the repository, the
pinned, build-time and runtime commits, `commit_match`, worktree cleanliness,
module replace path, Go version and probe time, without a user-machine absolute
path. The build-time commit is a controlled-build identity record, not a
cryptographic binary-reproducibility proof.

### Exit status and result semantics

**Probe execution success is not codec verification success.** The probe is
designed to finish normally after recording a descriptor Load failure, a
Decode failure or an Encode failure, so the report is not lost at the first
failure. Automation must therefore inspect the JSON report, not just the
process exit status.

| Situation | Exit code | Meaning |
|---|---:|---|
| Wrong arguments | 2 | The probe could not start |
| Preflight failure | 2 | The probe could not establish the engine identity |
| Descriptor file read failure | 2 | The input file was not readable |
| Descriptor Load failure | 0 | A structured negative report was emitted |
| Vector Decode / Encode failure | 0 | The verification result was emitted |
| All expected verification checks passed | 0 | Still requires a JSON check to confirm |

An automated caller must check at least:

- `loaded`
- `error_code` (the top-level Load error, when present)
- `vectors[].decoded`
- `vectors[].encoded`
- `vectors[].round_trip_equal`

The top-level `loaded` and the per-vector `decoded` / `encoded` /
`round_trip_equal` flags are the verification result. The process exit code
only says whether the probe itself executed and emitted a report. An exit
status of 0 with `loaded: false` or a false vector flag is a **recorded
verification failure**, not a codec PASS. A non-zero exit status with an empty
stdout means no report was produced and the reason is on stderr.

## Reproducing

Prerequisites: a Go toolchain satisfying `go.mod`, Windows PowerShell (5.1 or
7), a checkout of `odango-chan/nas-codec` at the committed `engine-pin.json`
commit at `../nas-codec-pinned` relative to this directory, and a local copy of
the module cache for `google.golang.org/protobuf v1.36.12`. The build script
and runtime preflight refuse a different path, commit, origin remote, dirty
worktree or older Go version.

1. Build the verification subsets from the committed schema (local only; the
   output must be outside the repository):

   ```powershell
   $work = Join-Path $env:TEMP 'nas-codec-probe'
   python scripts/build_nas_codec_probe_subset.py --out (Join-Path $work 'nas_0xc9_108.descriptor.pb')
   python scripts/build_nas_codec_probe_subset.py --filter-unsupported --out (Join-Path $work 'nas_0xc9_100.descriptor.pb')
   ```

2. Run the harness tests and build the probe through the controlled entry point
   (from this directory). The probe is a standalone module; `GOWORK=off` avoids
   inheriting an unrelated `go.work` from a parent directory. The build script
   sets `GOENV=off` so the user's persisted Go environment file is not read,
   rejects a non-empty inherited `GOFLAGS` fail-closed (for example an
   `-overlay=...` that would substitute compiled sources), and then injects
   only the verified Git HEAD with the Go linker:

   ```powershell
   $env:GOWORK = 'off'
   go test -v -count=1 ./...
   .\build-probe.ps1 -Output .\codecprobe.exe
   ```

   `-count=1` ensures the real-binary EP-07/EP-08 checks execute rather than
   returning a cached test result. The suite also contains EP-09, which checks
   the `GOFLAGS` overlay rejection and the `GOENV` isolation, and a PowerShell
   remote-identity parity check. The build script does not accept a commit
   override. It writes to a temporary output and replaces `codecprobe.exe` only
   after a successful build, so a failed rebuild leaves the previous binary
   intact. Raw `go build` is not a supported probe build path.

3. Run the full-descriptor checks and the two subset vector runs:

   ```powershell
   # full descriptor, default options -> native registry v5 Load PASS
   .\codecprobe.exe packages\ca\protocol\nas\v1\evidence\nas_schema.descriptor.pb

   # full descriptor, registry-5 narrowing option -> Load PASS (not required)
   $env:PROBE_ACCEPT_REGISTRY = '5'
   .\codecprobe.exe packages\ca\protocol\nas\v1\evidence\nas_schema.descriptor.pb

   # both 0xC9 subsets with all seven vectors
   $env:PROBE_CONTEXT = 'ue_indicates_5gsm_cause,ue_indicates_5gsm_capability'
   $vectors = @(
     '2e0501c9', '2e0501c9591a', '2e0501c9280100', '2e0501c92a0100',
     '7e00640f', '2e0501c9730000', '2e0501c9730003000001'
   )
   .\codecprobe.exe (Join-Path $work 'nas_0xc9_108.descriptor.pb') @vectors
   .\codecprobe.exe (Join-Path $work 'nas_0xc9_100.descriptor.pb') @vectors
   ```

   `PROBE_ACCEPT_REGISTRY` passes `LoadOptions.SupportedRegistryVersions`;
   `PROBE_CONTEXT` supplies the caller decisions the
   `EXECUTABLE_WITH_CONTEXT` condition rules require; `PROBE_PB_FILE` /
   `PROBE_PB_MESSAGE` optionally encode a protobuf binary produced by Python.

4. Negative identity check (test-only harness; not a supported build path):
   with the correct engine checkout on disk, build a deliberate wrong-identity
   binary directly and confirm that it exits 2 with an empty stdout before the
   descriptor is read:

   ```powershell
   $env:GOWORK = 'off'
   $wrong = '0' * 40
   go build -ldflags "-X main.buildEngineCommit=$wrong" -o .\codecprobe-wrong.exe .
   .\codecprobe-wrong.exe packages\ca\protocol\nas\v1\evidence\nas_schema.descriptor.pb
   # exit 2; stderr: preflight failed: build engine commit ... does not match pinned engine commit ...
   ```

   The `go test` suite includes the same real-binary check as EP-08, the
   controlled-build EP-07 check, the EP-09 build-environment isolation checks,
   the PowerShell remote-identity parity check and the failed-rebuild
   preservation check. The integration checks are Windows-PowerShell-specific
   and are skipped on other hosts. The original 11 parity cases are the cases
   recorded as executed in evidence version 5. Three follow-up cases now cover
   the allowed HTTP form, mixed-case HTTPS and whitespace-wrapped HTTPS; they
   are added to the test matrix but are not counted as executed evidence until
   the Windows-PowerShell test is rerun.

## Vectors

The three valid vectors are minimal, spec-conformant 5GSM vectors derived from
TS 24.501 table 8.3.7.1.1 (header only; header + one TV IE; header + one TLV
IE). **No OpenAMSM C-oracle golden vector exists in this repository tree**, so
the vectors are not an independent oracle; they are recorded with their
derivation and are used only to measure engine behaviour on the schema. The
OpenAMSM C-oracle comparison remains **NOT_RUN**.

## Historical probe records (superseded; not current)

- **Pre-round-2 probe (2026-12-15).** Head
  `c55e0f5c335b1f8626fa1f0b95e89879e1f77536`; descriptor sha256
  `640cdbaf29479ef2033b6f50e5eb29384de393ef57cce739233d38a1d1d836a3`
  (677,393 bytes), schema 2.2.0, registry v5, 488 rules, 101 0xC9-reachable
  rules, 93 filtered rules. It recorded the full-descriptor Load failures and
  the 93-rule filtered subset results; it did not have the current 833/108
  descriptor, the 108/100-rule subsets, engine preflight or structured
  `error_offset`. Do not cite it as current.
- **Interim round-2 evidence (2026-12-16).** Baseline head
  `8e7943c78135570be9991984c53e5c5c8e9413a5`; descriptor sha256
  `6d965cb63a6ca289595fd124e7a8e3f0dda45fc00dd3b28ff831c44e6fa836f1`,
  833 rules, 108 0xC9-reachable rules. It recorded the 108/100-rule subset Load
  PASS results and six vectors, but had no engine preflight, no structured
  `error_offset` and no valid-outer-length INCOMPLETE vector. It is superseded
  by the current evidence and must not be cited as current.
- **Round-2 review evidence, version 3 (2026-12-16).** Evidence head
  `77dae24b3c1e97aadcd1e3b2a97a7ff8dc6b65af` (baseline head
  `9b2b055e83cf8ab8d68e8de6ae3bfd5c9388aa6d`). It recorded the mounted engine's
  runtime repository, HEAD, clean worktree, replace path and Go version, but it
  did not attest the engine commit used at build time, so swapping the checkout
  after building was not detectable. It is superseded by evidence version 4,
  and then by the current version 5, and must not be cited as current.
- **Build-attestation evidence, version 4 (2026-12-16).** Evidence head
  `b42519a9d15a3f04dad133af3e3566721bd6859a` (baseline head
  `77dae24b3c1e97aadcd1e3b2a97a7ff8dc6b65af`); harness commit
  `951ab615719d18f5f4486ac553b11d9828857674`; descriptor sha256
  `6d965cb63a6ca289595fd124e7a8e3f0dda45fc00dd3b28ff831c44e6fa836f1`. It
  recorded the controlled build's build-time engine identity, runtime
  preflight, structured `error_offset` and the valid-outer-length INCOMPLETE
  vector, but it did not isolate `GOENV`/`GOFLAGS`, did not unify the
  PowerShell/Go remote matcher, and left the exit-code semantics implicit. It
  is superseded by evidence version 5 and must not be cited as current.
