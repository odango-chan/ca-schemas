# nas-codec capability gaps (section G classification)

Pinned engine for Phase 2-B: `odango-chan/nas-codec` commit
`777de33fb857899ee10fb528adbe677435d64dc6`, module
`github.com/odango-chan/nas-codec`, public contract
`contracts/nascodec/v1/nas_options.proto` (sha256
`73ad60ab6a710ee2a6e60ef26f2944ad56f76d3a26132fe3c406ae3ca2c9c0a8`).

Recorded current probe output: [`../evidence/codec-probe.json`](../evidence/codec-probe.json)
(evidence version 6, 2026-12-16). Harness: [`../codec-probe/`](../codec-probe/README.md).

This Phase 2-B round modified the Loader and the descriptor metadata; the
remaining runtime gaps below are recorded, not implemented. The probe preflight
verified the embedded pin, the engine commit injected at build time and the
runtime HEAD as the same pinned commit, a clean worktree, module replace path
`../nas-codec-pinned`, and Go `go1.26.6`; the evidence records that provenance.
The controlled build sets `GOENV=off`, rejects a non-empty inherited `GOFLAGS`
fail-closed and retains `GOWORK=off`; the PowerShell and Go engine-remote
normalization are identical. Probe exit status 0 means a report was emitted,
not that the codec verification passed; automation must inspect the JSON
(`loaded`, `error_code`, `vectors[].decoded`, `vectors[].encoded`,
`vectors[].round_trip_equal`). See [`../codec-probe/README.md`](../codec-probe/README.md).

## 1. Current status by verification level

| Level | Current result | Scope / limit |
|---|---|---|
| Full DescriptorSet `Load` | **PASS** | complete 1,241,029-byte descriptor, native registry v5, default `LoadOptions{}`; Loader acceptance only, no full runtime |
| 0xC9 108-rule subset `Load` | **PASS** | verification-only subset, native registry v5; 108/108 rules retained |
| 0xC9 100-rule filtered subset `Load` | **PASS** | verification-only subset; 8 unsupported/incomplete rules filtered out |
| Rule execution | **PARTIAL, fail-closed** | only the seven recorded vectors were executed; unsupported/incomplete rules reject rather than guess |
| NAS decode correctness | **PARTIAL, 0xC9 only** | three valid 0xC9 vectors decode; no 5GMM/non-0xC9 message and no full-descriptor decode; no independent oracle |
| Encode / round-trip | **PARTIAL, 0xC9 only** | the three valid 0xC9 vectors re-encode byte-identically; full-descriptor Encode was NOT_RUN |

These are separate claims. The full-descriptor `Load` PASS is not a
rule-execution PASS, not a NAS decode-correctness claim, not a general
Encode/Round-trip claim, and not security runtime evidence.

## 2. Full DescriptorSet now loads natively

| Attempt | Current result |
|---|---|
| `Load(descriptor, LoadOptions{})` | **PASS** with native registry v5; 58 NAS messages; schema 2.2.0 |
| `Load(descriptor, LoadOptions{SupportedRegistryVersions:[5]})` | **PASS** (narrowing check, not required) |
| Full-descriptor Decode / Encode / round-trip | **NOT_RUN**; Phase 2-B implements the Loader only |

The Loader now validates explicit `NasWireRole` values, dual-origin
coordinates, selector alignment, mandatory V/LV/LV-E occurrences, the generic
security-envelope metadata and rule/reference/layout structure. The full
descriptor is preserved, not trimmed. Remaining runtime gaps (rule execution,
full Decode/Encode, repetition, unknown-IE preservation, security runtime) are
separate and are not implied by this Load PASS.

## 3. Current 0xC9 subset verification

Both subsets are derived deterministically from the same committed descriptor
(`scripts/build_nas_codec_probe_subset.py`) and written outside the repository.
The retained descriptor files are closed over the complete
`FileDescriptorProto.dependency` graph, including the dependency-only
`nas_5gmm_common.proto` (zero messages). Repeated generation is byte-identical.

| Subset | Rules reachable | Rules kept | Rules filtered | Descriptor bytes | Descriptor sha256 | Load (native v5) |
|---|---:|---:|---:|---:|---|---|
| 108-rule subset | 108 | 108 | 0 | 205,395 | `a73f18395a1272df3d50331196faa0eb83259a40b4693f818898e547bff9d929` | **PASS**; schema 2.2.0, registry 5, 1 `(nas_message)` |
| 100-rule subset | 108 | 100 | 8 | 199,486 | `685d4b3869644f9a1628a790763e1b749d3c96146228ff0fa25b6cf3c4f49567` | **PASS**; schema 2.2.0, registry 5, 1 `(nas_message)` |

The eight filtered rules are: `R-DELEGATED-UNKNOWN-PACKET-FILTER-COMPONENT`
(INCOMPLETE and unknown delegated boundary), `R-EPCO-CONTAINER-LENGTH-WIDTH`
(LENGTH_WIDTH), `R-EPCO-PROTOCOL-OPTION-LENGTH-WIDTH` (LENGTH_WIDTH),
`R-MAPPED-EPS-LEGACY-IEI-7F` (ALTERNATE_IEI),
`R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT` (INCOMPLETE alias of the layout rule),
`R-QOSRULE-TRAILER-OCTETS` (PLACEMENT),
`R-SERVICE-LEVEL-AA-PARAMETER-LENGTH-WIDTH` (LENGTH_WIDTH) and
`R-SERVICE-LEVEL-AA-PAYLOAD-PAIRING` (CONSISTENCY).

The 100-rule subset is a verification input only. It is **not** a replacement
for the formal 833-rule schema and does not change registry v5. Both subsets
load with the native registry-v5 engine and default `LoadOptions{}`.

## 4. Current Runtime Probe coverage

The seven vectors and their actual results are:

| Vector | 108-rule subset | 100-rule filtered subset |
|---|---|---|
| `2e0501c9` | decode 4 fields → encode → round-trip equal **PASS** | **PASS**, same |
| `2e0501c9591a` | decode 5 fields → encode → round-trip equal **PASS** | **PASS**, same |
| `2e0501c9280100` | decode 5 fields → encode → round-trip equal **PASS** | **PASS**, same |
| `2e0501c92a0100` | **FAIL** `UNKNOWN_IEI`, `error_offset=4` | **FAIL** `UNKNOWN_IEI`, `error_offset=4` |
| `7e00640f` | **FAIL** `UNKNOWN_EPD`, `error_offset=0` | **FAIL** `UNKNOWN_EPD`, `error_offset=0` |
| `2e0501c9730000` | **FAIL** `INCOMPLETE_RULE` for `R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT`, field `non_3gpp_delay_budget`, `error_offset=null` | **FAIL** `INVALID_LENGTH`, field `non_3gpp_delay_budget`, `error_offset=null` |
| `2e0501c9730003000001` | **FAIL** `INCOMPLETE_RULE` for `R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT`, field `non_3gpp_delay_budget`, `error_offset=null` | **FAIL** `UNSUPPORTED_RULE`, field `non_3gpp_delay_budget`, `error_offset=0` |

`error_offset` is the engine's structured `nascodec.Error.Offset`; the evidence
keeps it separate from the human-authored `error_location` description. The
pinned engine's nested IE-value decoder can report an offset relative to the IE
value buffer rather than the full NAS input (the 100-rule new vector reports 0
while its IE value begins at NAS octet 7); this is recorded as an engine
follow-up, not silently corrected in the harness.

The valid-outer-length vector `2e0501c9730003000001` has a valid header, IEI
0x73, TLV-E length 3 and a 3-octet value that satisfies `value_min_octets`. Its
flag octet `0x01` sets PFPI=1 and QFIPI=0. PFPI=1 indicates the packet filter
list, but the entry has no count or per-entry length and the list boundary is
not derivable, so the structure is incomplete. The 108-rule subset rejects it
through the INCOMPLETE rule; the 100-rule subset has that rule filtered out and
still fails closed with `UNSUPPORTED_RULE` because the repeated `delay_budgets`
field no longer has an element-layout rule. Neither path silently decodes.

Only the `PduSessionModificationRequest` (0xC9) message family was exercised.
The three positive vectors are minimal, specification-derived 5GSM vectors, not
an independent oracle.

## 5. Remaining Engine capability gaps

- **Registry vocabulary / full load:** the engine accepts registry version 1 by
  default; native version-5 support is absent. Caller override only.
- **Mandatory non-IEI IEs:** mandatory LV/LV-E fields without an IEI are
  rejected; the first reported field is nondeterministic (see §2).
- **Half-octet mandatory header fields:** the engine requires a single fixed
  octet width and rejects bit coordinates; 5GMM security-header fields use
  4-bit halves. Code inspection; full load fails earlier.
- **Security-protected wrapper:** the 8.2.28 wrapper has no dispatchable
  message-type selector in the engine's model. Code inspection; full load fails
  earlier.
- **Unsupported rule kinds:** `ALTERNATE_IEI`, `LENGTH_WIDTH`, `PLACEMENT` and
  `CONSISTENCY` are not executed; they fail closed when a reached operation
  needs them. The 0xC9 closure contains LENGTH_WIDTH ×3, ALTERNATE_IEI ×1,
  PLACEMENT ×1 and CONSISTENCY ×1.
- **Nested INCOMPLETE rules:** the 108-rule subset rejects the new vector with
  `INCOMPLETE_RULE`; the filtered 100-rule subset rejects it with
  `UNSUPPORTED_RULE`. The older short vector remains `INCOMPLETE_RULE` on the
  108 subset and `INVALID_LENGTH` on the 100 subset. This is fail-closed
  behaviour, not a schema defect.
- **Unknown IEI:** the engine strictly rejects it (`UNKNOWN_IEI`) instead of
  preserving the decoder-only unknown-information-elements collection.
- **Repetition enforcement:** `REPEATED_REQUIRED` is not enforced by the pinned
  engine (the 0xC9 closure contains optional and required repeated fields).
  Code inspection; not runtime-exercised.
- **Spec-conflict treatment:** `NasSpecConflict.validator_treatment` is not
  read during engine execution. Code inspection; not runtime-exercised.
- **Conditional-block encoding:** conditional-block encode is not implemented;
  decode supports the block, encode returns `UNSUPPORTED_RULE` when the
  condition is true. Code inspection; not runtime-exercised by these vectors.
- **Layout steps / dependencies:** delegated-payload layout steps and some
  field-step semantics are not implemented; length-derivation dependencies on
  length-width rules are not executed; count rules whose list lives in another
  message are not resolved. Code inspection; not runtime-exercised by these
  vectors.
- **Nested error offset base (new follow-up):** for errors inside a nested IE
  value decoder, the engine reports `Error.Offset` relative to the IE value
  buffer rather than the full NAS message, despite the `Error.Offset` contract
  describing a NAS-input offset. The harness preserves the engine value
  verbatim; the engine source would need a separate fix outside this round.

## 6. Not run / external input gaps

- **OpenAMSM C-oracle: NOT_RUN.** No OpenAMSM C-oracle golden vector is present
  in this repository tree. The vectors are minimal specification-derived
  vectors from table 8.3.7.1.1 and TS 24.007 framing; they are not an
  independent oracle.
- Full-descriptor Decode, Encode and Round-trip are **NOT_RUN**; Phase 2-B
  implements Loader acceptance only, although the full descriptor now Loads.
- No 5GMM message and no non-0xC9 5GSM message was decoded or encoded through
  the engine. The subsets intentionally contain only the 0xC9 family.
- Not all 108 or 100 rules were executed at runtime; only the seven vectors
  above were executed.
- The full DescriptorSet remains the schema of record; the 108/100 subsets are
  not a substitute for full-descriptor verification.
- `rights_status` remains `review-required`; no rights approval is implied by
  any probe result.
