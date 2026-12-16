# nas-codec auxiliary probe (section G)

This directory holds the CA-authored harness that exercises the committed
`FileDescriptorSet` with the independent **nas-codec** engine at the pinned
commit in [`engine-pin.json`](engine-pin.json). It is a verification harness,
not a protocol model, and it is **not** part of CI.

Recorded current results: [`../evidence/codec-probe.json`](../evidence/codec-probe.json).

## Current result (2026-12-16, evidence version 5)

The current probe ran against descriptor `evidence/nas_schema.descriptor.pb`
(sha256 `6d965cb63a6ca289595fd124e7a8e3f0dda45fc00dd3b28ff831c44e6fa836f1`,
1,237,115 bytes, schema 2.2.0, registry v5, 833 rules) with the harness at
commit `074796800671465d9cc22d3b10abb1957890680f`. The controlled build verified
the pinned checkout and injected its Git HEAD; preflight passed with the
embedded pin, build-time commit and runtime HEAD all equal to
`1ad5f90dc810967974d31d6bc311c827703bc6be`, `commit_match: true` and a clean
worktree. The module replace path was `../nas-codec-pinned`, and Go
`go1.26.6` satisfied the `go.mod` requirement `1.26.2`. The complete provenance
is recorded in `engine_provenance` in the evidence JSON. The controlled build
also sets `GOENV=off`, rejects a non-empty inherited `GOFLAGS` fail-closed
(EP-09), keeps `GOWORK=off`, and uses the same controlled environment for
`go list` and `go build`; the PowerShell and Go remote matchers agree on the
tested cases (recorded in `source_integrity` in the evidence JSON).

| Metric | Current result |
|---|---|
| Schema | 2.2.0 |
| Registry | v5 |
| Full rules | 833 |
| 0xC9 reachable rules | 108 |
| 108-rule subset load | **PASS** |
| 100-rule subset load | **PASS** |
| 108-rule subset filtered rules | 0 |
| 100-rule subset filtered rules | 8 |
| Build environment isolation (EP-09) | **PASS** |
| PowerShell/Go remote normalization parity | **PASS** (11 recorded cases; 3 follow-up cases added, not yet executed) |
| Full DescriptorSet load | **FAIL** (default and registry-5 override) |
| OpenAMSM C-oracle | **NOT_RUN** |

The full descriptor is **not** loaded by this engine build today. The subsets
are derived deterministically from the same authoritative schema and are only
auxiliary probe inputs; they must never be reported as full-descriptor
verification or as a replacement for the schema of record. The blockers are
classified in the evidence as engine capability gaps / vocabulary mismatches,
not schema defects (see also [`../docs/codec-capability-gaps.md`](../docs/codec-capability-gaps.md)).

### Full DescriptorSet

| Attempt | Result |
|---|---|
| `Load(descriptor, LoadOptions{})` | **FAIL** `UNSUPPORTED_REGISTRY_VERSION`: the engine accepts registry version 1, the descriptor declares version 5; `error_offset` is null |
| `Load(descriptor, LoadOptions{SupportedRegistryVersions:[5]})` | **FAIL** `INVALID_DESCRIPTOR` at a mandatory non-IEI LV/LV-E field; `error_offset` is null |
| Decode / Encode / Round-trip | **BLOCKED** by the Load failures |

The registry-5 override fails `INVALID_DESCRIPTOR` at a mandatory non-IEI
LV/LV-E field. The pinned engine iterates files through
`protoregistry.Files.RangeFiles`, so the first reported field varies between
runs; observed messages include
`field ca.protocol.nas.v1.AuthenticationRequest.abba has no IEI but format 4`
and
`field ca.protocol.nas.v1.PduSessionEstablishmentAccept.authorized_qos_rules has no IEI but format 6`.
The error code and the capability class are stable; the specific first field is
not, and the evidence records the particular observed message and a repeat-run
observation. This run observed
`field ca.protocol.nas.v1.AuthenticationRequest.abba has no IEI but format 4`;
the 12-run repeat observation reported that message 5 times and the
`PduSessionEstablishmentAccept.authorized_qos_rules` message 7 times. The full
descriptor was preserved, not trimmed.

### 0xC9 verification subsets

Both subsets come from `scripts/build_nas_codec_probe_subset.py` and are written
outside the repository. The retained files are closed over the complete
`FileDescriptorProto.dependency` graph, including the dependency-only
`nas_5gmm_common.proto` (zero messages). Repeated generation is byte-identical.

| Subset | Rules reachable | Rules kept | Rules filtered | Descriptor bytes | Descriptor sha256 | Load |
|---|---:|---:|---:|---:|---|---|
| 108-rule subset | 108 | 108 | 0 | 204,090 | `9ba6e798239b44f596acfe5a3fe5935e30368490d392ce4bf1bfed33706e7861` | **PASS** (1 `nas_message`) |
| 100-rule subset (`--filter-unsupported`) | 108 | 100 | 8 | 198,181 | `c6de459ff85e35f8827b20be5abc0d4278bc33d8f223fab891efd676a2e77524` | **PASS** (1 `nas_message`) |

The eight filtered rules are:
`R-DELEGATED-UNKNOWN-PACKET-FILTER-COMPONENT`,
`R-EPCO-CONTAINER-LENGTH-WIDTH`,
`R-EPCO-PROTOCOL-OPTION-LENGTH-WIDTH`,
`R-MAPPED-EPS-LEGACY-IEI-7F`,
`R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT`,
`R-QOSRULE-TRAILER-OCTETS`,
`R-SERVICE-LEVEL-AA-PARAMETER-LENGTH-WIDTH` and
`R-SERVICE-LEVEL-AA-PAYLOAD-PAIRING`.

### Vectors and runtime results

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

### Valid-outer-length INCOMPLETE vector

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
   # full descriptor, default options -> UNSUPPORTED_REGISTRY_VERSION
   .\codecprobe.exe packages\ca\protocol\nas\v1\evidence\nas_schema.descriptor.pb

   # full descriptor, registry-5 override -> INVALID_DESCRIPTOR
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
