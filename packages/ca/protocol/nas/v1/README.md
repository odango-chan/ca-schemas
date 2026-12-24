# CA NAS ProtoBuf schema — full 5GS NAS (TS 24.501 V19.6.2)

> **Status: technical validation branch, not a released or registered package.**
> The package carries the full **5GMM and 5GSM** message layer (37 5GMM
> messages + the security-protected wrapper + 20 5GSM messages, 669 content
> rows, 427 IE occurrences) and **177 structurally complete** information-element
> definitions. Schema version **2.4.0**, rule registry **v8** (833 rules),
> Registry v8 retains 258 external-context field-presence conditions as `SEMANTIC_ONLY` metadata; the base structural Codec does not evaluate procedure state. Their complete expressions and normative references remain in the descriptor. In addition, the two encode-side RegistrationRequest capability inclusion rules are semantic-only: their self-delimiting optional TLVs do not determine the wire layout.
> using the public **`nascodec/v1`** custom-options contract vendored from
> nas-codec commit `9b2f797` (adds semantic-only readiness to the public options contract).
>
> Full-schema spec-derived verification: `scripts/verify_nas_full_schema.py`
> compares all 58 message tables and 177 IE clauses against the hash-pinned
> TS 24.501 DOCX: **PASS=10017, FAIL=0, SKIP=73, PARTIAL=0**. All 177 IEs are
> structurally complete (0 `raw_value`); 57 carry explicit external delegation.
> The 73 SKIPs are non-mechanical bit-grid comparisons with documented reasons
> (41 nested/typed, 16 mixed/delegated, 8 merged columns, 6 single-value, 1
> variable-octet, 1 last-octet); every bounds comparison is
> verified against prose, the occurrence union, or the type 6 protocol cap.
> The test needs
> `CA_NAS_FULL_SPEC_DOCX` and is skipped in CI when the document is not
> provisioned.
>
> Coverage, trust evidence and open gaps are in
> [Full 5GS NAS schema round](docs/full-schema-20261215.md) and
> [nas-codec capability gaps](docs/codec-capability-gaps.md). Structural
> coverage of TS 24.501 V19.6.2 is complete at the type level. Remaining gaps
> are external-spec version pinning, contract expressiveness limits, three
> fail-closed `INCOMPLETE` rules, the not-yet-implemented full runtime and the
> unapproved rights position.
>
> **Historical Codec probe (2026-12-16, Phase 2-B; recorded before the Phase 2-F.3 registry-v7 migration).** The complete, untrimmed
> DescriptorSet Loads with the native registry-v5 engine
> `777de33` and default `LoadOptions{}`. This is Loader acceptance only: the
> full-descriptor Decode/Encode Runtime, Rule Interpreter and security runtime
> were not executed. The 0xC9 108-rule subset and the filtered 100-rule
> subset also Load PASS; the recorded vectors cover
> three positive decode/encode round-trips and four fail-closed negative or
> incomplete cases. Only the `PduSessionModificationRequest` (0xC9) message
> family was exercised: no 5GMM message, no other 5GSM message and no
> full-descriptor Decode/Encode was run. The OpenAMSM C-oracle comparison is
> **NOT_RUN**. The subsets are verification-only and are not the schema of
> record; the formal 833-rule schema and registry v5 were unchanged at the time of that probe. See
> [`evidence/codec-probe.json`](evidence/codec-probe.json) and
> [`codec-probe/README.md`](codec-probe/README.md).
>
> The package still does **not** implement a NAS binary codec, does not replace
> the Free5GC-based Codec, and does not modify any published contract. See
> [Boundaries and non-claims](#boundaries-and-non-claims).
> Rights are **not** approved: `rights_status` remains `review-required` and the
> owner has selected Rights option B; current-tree implementation and historical
> exposure are recorded in [docs/nas-rights-risk.md](../../../../../docs/nas-rights-risk.md).
> **Phase 2-B schema metadata (2026-12-16).** All 670 top-level fields of the 58
> NAS messages now declare an explicit `wire_role`: 196 `HEADER`, 46
> `SPARE_HALF_OCTET`, 62 `MANDATORY_IE` and 365 `OPTIONAL_IE`; the one
> `decoder_only` field remains independent metadata and has no role. The
> `SecurityProtected5gsNasMessage` carries explicit generic envelope metadata
> (role, composite selector, opaque payload boundary) and is not treated as a
> message-type-0 dispatch. These are descriptor/Loader facts; no security
> runtime is implemented.
>
> The 0xC9 validation scope remains the `PduSessionModificationRequest` message
> family. After the round-2 condition and lower-level rule audits its reachable
> rule family is 108 (up from 101): one purpose-only occurrence rule was removed
> and lower-level rules were added. Other NAS message families have not received
> the same Codec verification.

## Purpose

The CA project needs one authoritative, machine-readable source for NAS protocol
structure that a DescriptorSet-driven runtime interpreter can consume, with
generated Python/Go types as views of the same descriptors (never a second
model), and a NAS binary codec after that. This package tests that hypothesis on
the hardest realistic sample: the 3GPP TS 24.501 V19.6.2
**PDU SESSION MODIFICATION REQUEST** (clause 8.3.7, table 8.3.7.1.1), including
its nested QoS rule, packet filter and QoS flow description structures.

The design rule is: **ProtoBuf describes protocol structure; ProtoBuf custom
options describe 3GPP wire encoding metadata; protoc descriptors are the only
generator input.** There is no separate CA Protocol IR and no second NAS IE
metadata catalogue.

## Future NAS Codec Engine boundary (documentation only)

The target consumer of this schema is the future CA-owned generic 5GS NAS Codec
Engine defined by `ca-client-tools` Issue #60 / PR #61. This branch does **not**
implement that engine; it only fixes the architecture statement so the schema
and the engine design do not diverge:

- **The primary implementation is a DescriptorSet-driven runtime interpreter.**
  The engine loads a pinned `FileDescriptorSet`, indexes messages by EPD /
  message type / direction, and interprets the typed custom options and rule
  payloads with generic wire primitives.
- **Static code generation is only a future optional optimization** of the same
  DescriptorSet-driven engine. It cannot introduce another schema or model.
- **ProtoBuf + custom options + `FileDescriptorSet` are the only authoritative
  schema.** There is no YAML NAS schema, no second CA Protocol IR and no
  hand-maintained per-message codec structs.
- Free5GC remains optional differential-test evidence only; it is not a
  production/runtime dependency of the future engine. The published
  Provider 3.0.0 is unchanged by this statement, and N2/NGAP remains a separate
  codec family.

## What is validated

| Requirement | Result | Evidence |
|---|---|---|
| ProtoBuf schema compiles with official protoc | PASS | 8 schema `.proto` files + the vendored `nascodec/v1/nas_options.proto`, protoc 37.0 pinned with sha256. Round-2 local run: generator and `--check` drift gate OK; 178 NAS tests OK, 0 skipped, with the external DOCX, the 0xC9 snapshot and pinned protoc provisioned. Round-2 CI run **[49541099510](https://github.com/odango-chan/ca-schemas/actions/runs/49541099510)** (commit `07bb4b5`): `nas-proto-schema` job SUCCESS (drift, rule validator, coverage, 178 NAS tests, 3 DOCX-gated skips) and `registry` job SUCCESS (277 tests, 13 skips). Earlier round-2 runs 49537773133 (`462ea74`) and 49524893462 (`807d3c9`) passed the same jobs; historical pre-round-2 CI run **[49203914047](https://github.com/odango-chan/ca-schemas/actions/runs/49203914047)** (commit `28c05db`) and remediation runs **48762852104** (`fb2bafd`) / **48744978916** (`147dbb9`) are history only; details in `evidence/conformance.json` |
| Complete IE inventory of the message | PASS (inventory/descriptor consistency in CI) | 21 IEs: 4 mandatory header fields + 17 optional IEs; independent external table comparison is local-only |
| All nested IEs described structurally | PASS, with explicit delegation boundaries | All 177 IEs are structurally complete: 95 bit-structured, 41 nested-typed, 41 delegated-payload; 57 carry external delegation (QoS rules, packet filters, ePCO, MBS/SOR/UPU containers, non-3GPP delay budget, URSP reports, device information, identifiers, and the 45 IEs closed this round) |
| Structured encoding metadata (not inferred from notes/names) | PASS, Phase A: every reachable rule is a typed payload and every reference resolves | `alternate_iei` for the legacy 0x7F codepoint, `discriminator_source_kind`/`_field`/`_message` for every oneof, length-width/count/length-derivation/placement/layout/condition rules, `spec_conflicts` records |
| Rule registry is part of the schema | PASS: 833 rules embedded in `(nascodec.v1.nas_file).rules` of `nas_rules.proto` and serialized into `evidence/nas_schema.descriptor.pb`; `conditional-rules.json` and `evidence/rule-coverage-0xc9.json` are byte-checked projections (`generate_nas_proto.py --check`, `validate_nas_rules.py --check-coverage`) | schema 2.4.0, registry v8, 9 rule kinds; 108 rules reachable from 0xC9 |
| Executable rule metadata | PASS structurally; 3 `INCOMPLETE` rules across the full registry (non-3GPP delay budget packet-filter list boundary; unknown packet-filter component forward-compatibility boundary; SOR GAD shape-description boundary); the 0xC9 family has 2 of them (74 executable, 16 semantic-only, 16 delegated) | `evidence/rule-coverage-0xc9.json`, `scripts/validate_nas_rules.py`, `tests/test_nas_rule_readiness.py`, [full-schema doc](docs/full-schema-20261215.md) |
| Descriptor identity (version/spec/schema/SHA-256) | PASS | `evidence/nas_schema.descriptor.identity.json`; digest is a side-car, never inside the descriptor set |
| proto3 optional presence | PASS | `OptionalPresenceTests` |
| repeated absent / present-empty distinction | PASS for IE presence via optional message wrapper; limitation documented | `RepeatedPresenceTests` |
| oneof mutual exclusion | PASS | `OneofTests` (packet filter components, QoS rule filter list, ePCO containers, Service-level-AA parameters, MBS session IDs, device connection information); the validator also requires every non-synthetic oneof to occupy one shared `encoding_order` slot |
| Enum wire values and forward compatibility | PASS | `EnumTests`, open enum preserves unknown 5GSM cause |
| Bit-level NAS fields | PASS (descriptor compared with a spec-derived expectation fixture) | `evidence/spec-bit-expectations.json`, `SpecDerivedComparisonTests`; the validator maps multi-octet fields over every occupied octet (TS 24.007 field order, `bit_msb` default 8) and rejects fixed/spare regions that overlap any of those bits |
| Conditional appearance rules (message level and nested) | PASS as retained protocol metadata: after the 365-occurrence audit 288 occurrence rules are retained (77 plain-optional removed), with 30 field-decidable, 24 mixed and 234 external-context rules; all 258 context-dependent field conditions are SEMANTIC_ONLY for the base Codec; the 0xC9 family has 16 semantic-only occurrence conditions (31 conditional rules in total) | `R-MODREQ-*`, `R-5GMM-*`, `R-5GSM-*` etc. in the embedded registry; `validate_nas_rules.py`; [full-schema doc](docs/full-schema-20261215.md) §4 |
| Table Type/Reference to schema clause mapping | LOCAL ONLY: PASS against the hash-pinned external DOCX at the Phase A remediation head (all 21 rows; 8 comparison tests OK); skipped in CI by design | `scripts/generate_nas_spec_fixture.py`; `SpecDerivedComparisonTests.test_type_reference_column_maps_to_schema_clause`; result recorded in `evidence/conformance.json` (`local_spec_comparison_execution`) |
| Mandatory header ProtoBuf presence policy | PASS | implicit proto3 presence documented and asserted; generator must always encode the four header fields |
| Custom options readable from Python descriptors | PASS | `CustomOptionTests`, `IeiCompletenessTests` |
| Explicit wire roles / dual-origin coordinates | PASS | every top-level `nas_message` field declares `wire_role`; 196 HEADER / 46 SPARE_HALF_OCTET / 62 MANDATORY_IE / 365 OPTIONAL_IE plus 1 independent decoder-only field; `Phase2BLoaderMetadataTests` and the nas-codec Loader tests |
| Generic security envelope structure | PASS (Loader only) | `SecurityProtected5gsNasMessage` declares `(nascodec.v1.nas_envelope)`: role, two-term EPD + security-header selector and a `plain_5gs_nas_message` opaque payload bounded to the envelope end; no decrypt/MAC/security runtime is claimed |
| IEI / format / length / presence / order metadata completeness | CI: inventory/descriptor consistency PASS; independent table comparison is LOCAL ONLY and PASS at the Phase A remediation head (21 rows) | `IeiCompletenessTests`; the validator also enforces that a 4-bit IEI is a type 1 half-octet IEI with format TV (TS 24.007 11.2.1.1.3/11.2.1.1.4) and that IEI uniqueness is per message; hash-pinned comparison from external DOCX (`evidence/conformance.json` `local_spec_comparison_execution`); no table extract is committed |
| Unknown IE / extension compatibility | PARTIAL | unknown IEs preserved in `unknown_information_elements`; order across known/unknown IEs needs an explicit `wire_position` (documented) |
| Versioned ABI for field numbers | PASS (policy documented + reserved-range enforcement by protoc) | field numbers independent from IEIs, reserved ranges 22–99/101–199 are permanently retired, new IEs start at 200; reuse is rejected by `protoc` and by `test_reserved_field_numbers_reject_reuse`. No renumbering golden exists yet. |
| Python `_pb2.py` + `.pyi` generation | PASS | committed under `generated/python/`; CI regenerates and byte-compares |
| Generated-code / descriptor / rule-registry drift | PASS | `scripts/generate_nas_proto.py --check` in CI; `SchemaCompilationTests` and `EmbeddedRuleRegistryTests` locally |
| Pyright type checking and IDE-style typed access | PASS (local-only gate) | `evidence/pyright-report.json`, `examples/`; Pyright is **not** part of repository CI and no local result is described as a CI result |
| NAS binary encoding / decoding | **NOT IMPLEMENTED** | `evidence/conformance.json`, boundary tests |
| nas-codec auxiliary probe | **LOADER / SUBSET EVIDENCE**: full DescriptorSet `Load` **PASS** with native registry v5, untrimmed; 108-rule and filtered 100-rule subsets `Load` **PASS**; three positive 0xC9 vectors decode/encode round-trip, four negative/incomplete vectors fail closed; full-descriptor Decode/Encode **NOT_RUN**; no 5GMM or non-0xC9 message executed at runtime; OpenAMSM C-oracle **NOT_RUN**. Not a NAS codec and not full runtime verification. | [`evidence/codec-probe.json`](evidence/codec-probe.json), [`codec-probe/README.md`](codec-probe/README.md) |

## Layout

```text
packages/ca/protocol/nas/v1/
  nas_5gsm_common.proto     shared 5GSM enums (message type, cause, packet filter
                            component types, operation codes, extended protocol
                            discriminator, ...)
  nas_5gmm_common.proto     5GMM message types and security header type
  nas_common_ies.proto      common information elements (9.11.2) added this round
  nas_5gsm_ies.proto        5GSM information element value-part structures
  nas_5gmm_ies.proto        5GMM information element value-part structures
  nas_rules.proto           the embedded rule registry in (nascodec.v1.nas_file)
  nas_5gsm.proto            20 5GSM messages (8.3.x); 0xC9 + 4 header fields +
                            17 optional IEs + unknown-IE collection preserved
  nas_5gmm.proto            37 5GMM messages (8.2.x) + security-protected wrapper
  conditional-rules.json    generated projection of the rule registry; byte-checked
  ie-inventory.json         0xC9 IE inventory (21 rows; machine-checkable)
  free5gc-mapping.json      Free5GC NAS v1.3.1 implementation mapping (0xC9)
  pyrightconfig.json        Pyright project for the generated stubs + example
  examples/                 typed Python example (0xC9)
  generated/python/         protoc 37.0 output: *_pb2.py and *_pb2.pyi, plus
                            nascodec/v1/nas_options_pb2.*
  evidence/                 descriptor set + identity, coverage-full.json,
                            rule-coverage-0xc9.json, codec-probe.json, toolchain
  codec-probe/              CA-authored nas-codec probe harness (not CI)
  docs/                     full-schema round, codec capability gaps, design,
                            IE inventory, Free5GC mapping, Phase A readiness
```
Custom options vocabulary and the extensions are **not** redefined here: the
package imports `nascodec/v1/nas_options.proto`, vendored byte-for-byte at
repo-root `contracts/nascodec/v1/nas_options.proto` from nas-codec commit
`9b2f797` (sha256 pinned in `evidence/toolchain.json` and checked by the
generator). Compilation uses `--proto_path=<repo>/contracts`.

## Quick start

```sh
# install the pinned toolchain (protoc 37.0 + protobuf runtime 7.37.0)
# regenerate with the pinned official protoc (never committed by magic)
python scripts/generate_nas_proto.py --protoc /path/to/protoc-37.0/bin/protoc

# verify that generated Python/.pyi, the descriptor set, the descriptor identity,
# the embedded rule registry and the 0xC9 coverage matrix match the .proto
# sources (these are the same commands CI runs)
python scripts/generate_nas_proto.py --protoc /path/to/protoc-37.0/bin/protoc --check
python scripts/validate_nas_rules.py --check-coverage

# run the package gates
NAS_PROTOC=/path/to/protoc-37.0/bin/protoc python -m unittest tests.test_nas_proto_schema tests.test_nas_spec_fixture tests.test_nas_rule_readiness -v

# run the typed example
python packages/ca/protocol/nas/v1/examples/pdu_session_modification_request_example.py
```

Pinned toolchain and specification provenance: `evidence/toolchain.json`.
Actual commands and outputs: `evidence/commands.md`. The repository CI
provisions the pinned protoc (`nas-proto-schema` job); Pyright is a local gate
only and is not run by CI.

### Optional local comparison with the external 3GPP source

The two table-backed comparisons are intentionally **not run in CI**. No 3GPP
table extract is committed. To run them locally, obtain the exact OpenAMSM
snapshot listed in `evidence/toolchain.json`, install the optional parser
dependency, and point the test at that external file:

```sh
python -m pip install -r requirements-nas-spec.txt
CA_NAS_SPEC_SOURCE_DOCX=/absolute/path/24501-j62-ch8-ch9.docx python -m unittest tests.test_nas_proto_schema.SpecDerivedComparisonTests -v
```

PowerShell:

```powershell
python -m pip install -r requirements-nas-spec.txt
$env:CA_NAS_SPEC_SOURCE_DOCX = "C:\path\to\24501-j62-ch8-ch9.docx"
python -m unittest tests.test_nas_proto_schema.SpecDerivedComparisonTests -v
```

The generator verifies the exact SHA-256 before parsing table 45 and writes a
temporary JSON fixture only to a path outside this repository. It does not
download the source, retain a copy, or alter the committed schema. Without the
environment variable, the two table-backed tests are skipped; the remaining
descriptor, inventory, bit-field, enum and structural tests continue to run.

### Full-schema comparison (official TS 24.501 V19.6.2 DOCX)

`scripts/verify_nas_full_schema.py` compares all 58 message tables and 177 IE
clauses against the official TS 24.501 V19.6.2 DOCX (sha256
`b21fa8f20e939067a338f85c9375179d5f6cd1c9368c395232c5e8bcae819eaa`, the archive
is local-only). It reads the DOCX directly with python-docx and writes nothing
inside the repository. At schema 2.2.0 / rule registry v5 (the round-2 verification;
not rerun for the 2.3.0/2.4.0 presence migrations) it reports
**PASS=10017, FAIL=0, SKIP=73, PARTIAL=0**. `PARTIAL` would count `raw_value`
IEs and is now 0; the 73 `SKIP`s are non-mechanical bit-grid comparisons
(41 nested/typed, 16 mixed/delegated, 8 merged columns, 6 single-value, 1
variable-octet, 1 last-octet) with documented reasons. Every bounds comparison is verified from clause
prose, the message occurrence union, or the type 6 protocol cap, and per-row
checks verify the field's IE message clause equals the row Reference clause
(427/427). The test uses a separate variable from the 0xC9 snapshot above:

```powershell
$env:CA_NAS_FULL_SPEC_DOCX = "C:\path\to\24501-j62.docx"
python -m unittest tests.test_nas_full_schema_spec -v
```

Without `CA_NAS_FULL_SPEC_DOCX` the DOCX-backed test is skipped (CI has no
specification document); the two negative tests (unpinned DOCX rejected, report
path inside the repository refused) always run.

## Design in one page

- **Structure lives in messages/fields.** One message per information element.
  The message `PduSessionModificationRequest` has exactly one field per IE
  occurrence of table 8.3.7.1.1 (4 header fields + 17 optional IEs).
- **Wire encoding metadata lives in custom options.** `(nas)` on a field carries
  the IEI, alternate IEIs, IEI width (8 or 4 bits for type 1 IEs), format
  (V/T/TV/LV/TLV/LV-E/TLV-E), TS 24.007 category, presence, canonical encoding
  order, length-indicator width, an independent length-width rule id, value
  min/max octets, bit coordinates, the normative clause/table, and — for oneof
  members — the discriminator value together with its structured source
  (`discriminator_source_kind`, `_field`, `_message`). `(nas_ie)` on an IE
  message carries the 3GPP name, specification version, clause/table, value
  length bounds and any structured `spec_conflicts` record.
- **Encoding rules are structured metadata, not prose.** A generator must read
  the typed option fields and the structured rule payloads. It must never infer
  a rule by parsing `notes`, a rule `summary`, or a ProtoBuf field name.
- **The rule registry is part of the schema.** 833 rules (schema 2.4.0,
  registry v8) are declared in `(nascodec.v1.nas_file).rules` of `nas_rules.proto` and
  therefore serialized into `evidence/nas_schema.descriptor.pb`.
  `conditional-rules.json` is a generated, byte-checked projection, not a
  side-car protocol model. Length-width rules and the legacy-IEI rule carry
  structured payloads (default width, per discriminator/direction cases;
  primary/alternate IEI, message type).
- **Conditional semantics are identifiers, not code.** Rules such as
  `R-QOSRULE-PACKET-FILTER-LIST-VARIANT`, `R-EPCO-CONTAINER-LENGTH-WIDTH`
  or `R-SERVICE-LEVEL-AA-PAYLOAD-PAIRING` are stable IDs in the embedded
  registry with the normative reference. The ProtoBuf schema never embeds
  business logic; a future generator resolves the IDs.
- **ProtoBuf field numbers are a separate ABI namespace.** They are never derived
  from IEIs (`test_field_numbers_are_not_ieis`), never reused, and numbers
  22–99 and 101–199 are permanently retired; a future information element is
  assigned from 200 upward. `protoc` itself rejects any attempt to reuse a
  reserved number. Changing an IEI in a later 3GPP release changes option data
  only, not the ABI. The top-level message field numbers (1–21, 100) are frozen
  for this branch. Nested information-element message field numbers are **not
  frozen before registration**: this branch has no consumer, is not registered
  and is not released, so corrections to nested structure may adjust them; they
  are frozen when a package is registered.
- **Lists preserve protocol order and framing.** Repeated fields model IE content
  lists. Element framing that is not a plain length prefix (QoS rule identifier +
  2-octet length, packet filter direction/identifier + 1-octet length, PCO
  protocol identifier + 1-octet length, ...) is named by an element layout rule.
- **Specification delegations stay explicit.** Where TS 24.501 itself delegates a
  value structure to another specification (TS 24.008 for ePCO contents,
  TS 24.301/24.008 for mapped EPS parameter payloads, TS 24.539 for the port
  management container, TS 23.003 for identifiers, TS 24.526 for URSP connection
  capability identifiers), the field is typed octets with an explicit
  `spec_delegation` option. These are recorded specification boundaries, not
  silent simplifications. Only the packet filter structure — which the task
  explicitly forbids simplifying — is modelled down to every component type and
  value layout inside TS 24.501.

## Complete IE inventory

The full table is in [docs/ie-inventory.md](docs/ie-inventory.md). Summary:

| # | IE | IEI | Format | Total octets | Presence |
|---|---|---|---|---|---|
| 1 | Extended protocol discriminator | — | V | 1 | M |
| 2 | PDU session ID | — | V | 1 | M |
| 3 | PTI | — | V | 1 | M |
| 4 | Message identity | — | V | 1 | M |
| 5 | 5GSM capability | 28 | TLV | 3–15 | O |
| 6 | 5GSM cause | 59 | TV | 2 | O |
| 7 | Maximum number of supported packet filters | 55 | TV | 3 | O |
| 8 | Always-on PDU session requested | B (4-bit IEI) | TV | 1 | O |
| 9 | Integrity protection maximum data rate | 13 | TV | 3 | O |
| 10 | Requested QoS rules | 7A | TLV-E | 7–65538 | O |
| 11 | Requested QoS flow descriptions | 79 | TLV-E | 6–65538 | O |
| 12 | Mapped EPS bearer contexts | 75 | TLV-E | 7–65538 | O |
| 13 | Extended protocol configuration options | 7B | TLV-E | 4–65538 | O |
| 14 | Port management information container | 74 | TLV-E | 4–65538 | O |
| 15 | IP header compression configuration | 66 | TLV | 5–257 | O |
| 16 | Ethernet header compression configuration | 1F | TLV | 3 | O |
| 17 | Requested MBS container | 70 | TLV-E | 8–65538 | O |
| 18 | Service-level-AA container | 72 | TLV-E | 4–65538 | O |
| 19 | Non-3GPP delay budget | 73 | TLV-E | 6–65538 | O |
| 20 | URSP rule enforcement reports | 36 | TLV | 4–257 | O |
| 21 | Non-3GPP device information | 7C | TLV-E | 7–65538 | O |

The count was re-derived from the specification table, not from an existing
implementation. The Free5GC NAS v1.3.1 message struct declares 14 of the 17
optional IEs; the three Rel-19 IEs 73, 36 and 7C are absent there. See
[docs/free5gc-mapping.md](docs/free5gc-mapping.md).

## Specification facts, extraction artefacts and contradictions

Recorded because a schema must encode the specification, not silently repair it.
Values below were re-checked against the Word source (including merged-cell grid
spans), not only against a plain-text conversion:

1. **Non-3GPP device information, PDU session type is three bits.** Table
   9.11.4.41.1 and figure 9.11.4.41.1 give bits 3..1 with spare bits 8..4; the
   values are `001/010/011/101` = IPv4/IPv6/IPv4v6/Ethernet (1/2/3/5), the same
   PDU session type codes as table 9.11.4.11.1. A naive plain-text extraction of
   the table duplicates the merged "bit 2" column and can be misread as a
   four-bit field with values 6/7/9; that reading is wrong and is not used.
2. **ePCO configuration protocol is three bits.** TS 24.008 table 10.5.154
   defines "Configuration protocol (octet 3) bits 3 2 1"; bits 4..7 are spare
   and bit 8 is the extension bit.
3. **Maximum number of supported packet filters is 11 bits.** Table 9.11.4.9.1:
   bit 8 of the first value octet is the MSB and bit 6 of the second value octet
   is the LSB (8 + 3 bits); the range 17..1024 also requires 11 bits.
4. **5GSM capability, SDNAEPC bit.** Figure 9.11.4.1.1 shows an `SDNAEPC` bit in
   octet 4 bit 2, but table 9.11.4.1.1 does not define it in V19.6.2. The bit is
   represented with an explicit "undefined in this release" note.
5. **5GSM capability, reserved ATSSS-ST code points.** Table 9.11.4.1.1 lists
   codes 0..3 and marks the rest reserved; the enum keeps them open (proto3 open
   enum) rather than inventing names.
6. **Mapped EPS bearer contexts legacy IEI.** Table 8.3.7.1.1 note allows IEI
   `7F` from UEs compliant with version 15.2.1 or earlier. The schema models
   IEI `75` with a structured `(nas).alternate_iei { iei: 0x7F ... }` entry and
   the rule `R-MAPPED-EPS-LEGACY-IEI-7F` (kind `alternate-iei`) records the
   primary/alternate codepoint and the message type; the mapping is not carried
   only in a free-form note.
7. **Non-3GPP delay budget minimum length contradicts itself.** Clause 9.11.4.37
   says "minimum length of 8 octets" while table 8.3.7.1.1 says `6-n` and figure
   9.11.4.37.1 requires three value octets. The contradiction is recorded as a
   structured `spec_conflicts` entry on the IE metadata with
   `validator_treatment: DO_NOT_ENFORCE_PENDING_REVIEW`; the schema follows the
   table/figure (value minimum 3) and a strict validator must not report the
   disputed clause value as an unconditional normative conclusion.
8. **Ethernet header compression configuration length is not a defect.** The
   table's `TLV` length 3 and clause 9.11.4.28's "length of 3 octets" agree; the
   value part is one octet.
9. **Maximum number of supported packet filters is 11 bits.** Eight bits of the
   first value octet plus bits 8..6 of the second value octet; bits 5..1 of the
   second octet are spare. The earlier "ten-bit" phrasing was wrong and is
   corrected in the IE comment, the inventory and `spec-bit-expectations.json`.
10. **The official specification date and the internal snapshot date are
    different facts.** TS 24.501 V19.6.2 was published in the 3GPP FTP archive
    as `24501-j62.zip` on 2026-03-23; the OpenAMSM internal snapshot used to
    read chapters 8–9 was imported on 2026-11-16 and has different bytes. Both
    are recorded separately in `evidence/toolchain.json`; neither is presented
    as the schema authoring date (2026-12-10).
11. **Service-level-AA parameter length widths are 0, 1 or 2 octets.** The width
    is selected by the embedded IE type: `A-` (pending indication, type 1) has no
    length field, `10H/20H/30H/40H/50H` (type 4) use one octet and `70H` (type 6)
    uses two octets. This is declared by the structured
    `R-SERVICE-LEVEL-AA-PARAMETER-LENGTH-WIDTH` length-width rule; it is not
    inferred from a note or from the embedded IE name.
12. **ePCO container IDs 0023H/0024H are direction-dependent.** In the
    MS-to-network direction (the direction of PDU SESSION MODIFICATION REQUEST)
    TS 24.008 clause 10.5.6.3A, table 10.5.6.3A.1 defines them as "QoS rules /
    QoS flow descriptions with the length of two octets support indicator": the
    container contents are empty and the length is zero. They are modelled as an
    explicitly empty `EpcoSupportIndicator` oneof member, not as QoS rules / QoS
    flow description values; the network-to-MS value form is outside this
    UE-to-network message and is preserved by the unknown-container fallback.
13. **Non-3GPP device IPv6 address and prefix are mutually exclusive.** The
    `I6ATI` bit (9.11.4.41.4) and the `I6APPI` two-bit field (9.11.4.41.5)
    select exactly one of an IPv6 address or an IPv6 prefix. Both connection
    information messages model this as a oneof with a structured sibling-field
    discriminator, not as two independently optional fields.
14. **Bit coordinates use the TS 24.007 field mapping, and a field may span
    octets.** `bit_octet` is the first octet of the field, `bit_msb` is the
    most-significant bit inside that first octet (default bit 8) and
    `bit_width` bits are consumed towards bit 1 and then from bit 8 of each
    following octet. This is why the 20-bit IPv6 flow label, the 12-bit VLAN
    VID, the 11-bit packet-filter count and 16-bit length/value fields are
    modelled directly; the validator maps every occupied bit and rejects a
    fixed/spare region that overlaps any octet of a multi-octet field.
15. **IEI width is tied to the IE format and category.** A 4-bit IEI is a type 1
    half-octet IEI, so it is only valid with format `TV` and category `TYPE_1`;
    other IE categories (and type 1 IEs) cannot declare it (TS 24.007 clauses
    11.2.1.1.3/11.2.1.1.4). IEI uniqueness remains per message, so the same IEI
    may be used lawfully in different messages.
16. **A oneof occupies exactly one encoding position.** All members of a
    non-synthetic oneof declare `encoding_order` and share the same value,
    because exactly one member is encoded; the position may not collide with a
    normal field or another oneof.
17. **A conditional block and the field it gates name the same existence
    rule.** When a `CONDITIONAL_BLOCK` condition rule directly binds a field
    encoded inside that block, the field's own `condition_rule_id` must be the
    same rule. Independent conditions inside a block remain legal; the
    validator does not infer semantic equivalence between different rule ids.

## Rights, provenance and publication status

- This package is **CA-authored, derived from 3GPP TS 24.501 clause references**
  and factual IE metadata. The independent rights analysis is
  [docs/nas-rights-risk.md](../../../../../docs/nas-rights-risk.md): owner selected
  option B, so the full-table extract is removed from the current tree and the
  two table-backed comparisons use a hash-pinned external DOCX locally only.
- `rights_status` is **review-required**. No license is granted, no
  redistribution or publication is authorized, and the package must not be
  registered, released or tagged until the repository owner records a rights
  decision (see `docs/publication-and-rights.md` and `CONTRIBUTING.md`). This
  branch does not claim that rights have been approved.
- The source specifications themselves are **external evidence**, not committed
  documents: TS 24.501 V19.6.2, TS 24.007 V19.5.0, TS 24.008 V19.5.0 and
  TS 23.003 V19.8.0 are identified by version, origin and SHA-256 in
  `evidence/toolchain.json`. The 24.501 entry records the official 3GPP archive
  publication date (2026-03-23) and the OpenAMSM internal snapshot import date
  (2026-11-16) as separate provenance facts. The 24.007/24.008/23.003 official
  archives were re-downloaded from the 3GPP FTP on 2026-12-14 and their archive
  and inner-docx SHA-256 values are recorded; the documents themselves are still
  external evidence and are not committed. TS 24.008 clause 10.5.6.13 (TMGI) and
  TS 23.003 clause 30.2 (5GS MBS TMGI structure; its NOTE points to the EPS
  clause 15.2) were re-checked in the official V19.5.0 / V19.8.0 docx for this
  round; see `evidence/commands.md` section 10.

## Boundaries and non-claims

- ProtoBuf serialization success is **not** NAS binary encoding. There is no NAS
  encoder/decoder here. `evidence/conformance.json` states
  `nas_binary_encoding: NOT_IMPLEMENTED` and the tests enforce that no such
  symbol appears.
- The Codec probe Loader result covers the complete DescriptorSet, but its
  runtime vectors are for the 0xC9 verification subsets only. They do not
  establish full-descriptor decoding, any 5GMM or other 5GSM message family, or
  a production NAS codec. The OpenAMSM C-oracle comparison is **NOT_RUN**.
- No Free5GC replacement, no `ca-client-tools` Codec change, no Provider v3
  JSON/YAML contract change, no `ca-agent-next` Runtime/Host change, no Owner
  contract change.
- No package release, no tag, no merge. This branch is a Draft PR for review.
- The package is deliberately **not registered** in `catalog/index.yaml` and has
  no `manifest.yaml` or `source.lock.yaml`. This is an **explicit, owner-approved
  exception for a technical validation branch**, not a governance-compliant
  package: `CONTRIBUTING.md` requires every package change to add a manifest,
  lock and catalog entry, and the registry's `contract.kind` /
  `file.document_kind` enums have no protobuf contract kind. Registering it would
  require the registry schema change described in "Known limitations" below. Do
  not describe this branch as a registered or releasable package.
- The directory `packages/ca/protocol/nas/v1/` is a provisional validation
  layout. A future registered package must follow
  `packages/<namespace>/<domain>/<package-name>/` from `docs/package-format.md`
  and the `schema_version` values in this branch are validation metadata, not a
  released contract version.

## Known limitations and open issues

0. **Full-schema round gaps (2026-12-15).** Structural coverage is complete:
   177/177 IEs are typed, 0 `raw_value`; 58/58 messages and 669/669 rows are
   recognised. Remaining work is not missing structure: (a) 3 rules are
   intentionally `INCOMPLETE` (non-3GPP delay budget packet-filter list end,
   unknown packet-filter component forward compatibility, SOR GAD shape width);
   (b) several facts cannot be expressed with the current rule contract
   (`n−1` count bias, variable remaining-octet runs, 3-octet lengths,
   max-one-entry lists, bit-level partial delegation) and are recorded in notes;
   (c) external-specification versions are only pinned where a hash-verified
   local document exists (24.008 V19.5.0, 24.007 V19.5.0, 23.003 V19.8.0);
   many references remain non-specific; (d) the Phase 2-B Loader now loads the
   complete descriptor natively on registry v5 (no trimming, no registry
   override), but full-descriptor Decode/Encode Runtime, Rule Interpreter and
   security runtime remain unimplemented; the current 0xC9 probe records
   108/100-rule subset Load PASS results plus seven vectors, but only the 0xC9
   message family was exercised at runtime; the OpenAMSM C-oracle is NOT_RUN;
   (e) `rights_status` remains `review-required` even though the verbatim scan is 0. See
   [docs/full-schema-20261215.md](docs/full-schema-20261215.md) §8 and
   [docs/codec-capability-gaps.md](docs/codec-capability-gaps.md).

1. **repeated absent vs present-empty cannot be distinguished by ProtoBuf
   itself.** A bare `repeated` field serializes identically when absent and when
   present with zero elements. The IE-level distinction is preserved because the
   IE occurrence is an `optional` message (presence of the wrapper is the IE
   presence). Any future IE whose *value part* legitimately has an empty list but
   no other content would need an explicit presence marker. This is inherent to
   ProtoBuf, not a defect of this schema.
2. **Wire ordering across different IE fields is not representable.** ProtoBuf
   preserves order within one repeated field, not across fields. A byte-exact NAS
   re-encoder must either re-emit a canonical IE order (spec order) or keep
   `wire_position` in the unknown-IE collection. Byte-exact round-trip is
   therefore not claimed. The canonical order is recorded in `encoding_order`;
   the unknown-IE `wire_position` is decoder evidence, not a way for the
   ProtoBuf serializer to interleave known and unknown fields.
3. **Conditional semantics are structured rules, not free-form IDs.**
   `oneof` expresses mutual exclusion; message inclusion, operation-dependent
   lists/trailers, counts and derived lengths are now typed payloads in the
   FileDescriptorSet (condition expressions, element layouts, placement
   segments, count and length-derivation rules). A generic engine can evaluate
   them; a caller must supply the declared context keys for the 234
   external-context occurrence rules (256 distinct semantic keys, shared where
   the same external fact governs several occurrences). The three remaining
   `INCOMPLETE` rules named in item 0 are explicit, never prose: see
   [docs/full-schema-20261215.md](docs/full-schema-20261215.md) §4/§8.
4. **Delegated value structures remain delegated by 3GPP design.** ePCO inner
   protocol contents, mapped EPS parameter payloads (TS 24.301/24.008), the port
   management container (TS 24.539), the TMGI MBMS Service ID and MCC/MNC value
   domains (TS 24.008 clause 10.5.6.13 / TS 23.003), the URSP connection
   capability identifier value domain (TS 24.526) and FQDN coding are typed
   octets with a structured delegated-structure rule. The NAS level boundary is
   expressed in the descriptor; the payload contents still need the owning
   specification. The TMGI **outer framing is not delegated**: TS 24.501
   clause 9.11.4.30 (figure 9.11.4.30.3) codes the TMGI per TS 24.008
   clause 10.5.6.13 starting at octet 2, so the embedded 1-octet length of TMGI
   contents (3 or 6 octets) delimits it in the descriptor; only the MBMS Service
   ID and MCC/MNC value domains are delegated, with known boundaries.
5. **Unknown information elements are preserved with limits.** The collection
   records IEI, IEI width, format, length, value, `value_bit_offset` (for 4-bit
   type 1 IEIs) and `wire_position`. It is marked `decoder_only` and never
   encoded. An unknown ePCO container is framed by the enclosing container
   length; an unknown packet filter component has no derivable value length and
   is the forward-compatibility `INCOMPLETE` rule (fail closed).
6. **Security processing is out of scope.** The security-protected 5GS NAS
   wrapper (8.2.28) is modelled structurally (header fields and wrapped
   payload), but integrity/ciphering, MAC and sequence-number processing remain
   codec/security-engine concerns and are not claimed by the schema.
7. **Field numbers are semantic placeholders, not a wire contract.** The schema
   fixes ProtoBuf field numbers, but the authoritative wire identity remains the
   IEI in the custom options; a codec generator must not use field numbers as IEIs.
8. **Registry integration is unresolved.** ca-schemas currently publishes
   OpenAPI Source Bundles, capability inventories, Owner contract bundles, codec
   contracts and schema sets. It has no protobuf package kind, no generated-code
   file kind and no protobuf validation profile. The minimal extension proposal
   (protobuf contract kind, generated-artifact kinds, manifest/catalog/lock
   organization, compile/descriptor/generated-code drift gates, rights gate) is
   [docs/registry-protobuf-extension.md](../../../../../docs/registry-protobuf-extension.md).
   Registering this schema requires that reviewed extension; this branch is
   intentionally left outside the release registry and remains Draft.
9. **protoc / protobuf runtime pinning.** Generated Python is only valid with a
   compatible protobuf runtime; `requirements.txt` pins `protobuf==7.37.0` for
   the test suite. Regeneration must use the pinned official protoc; the
   generator refuses a different compiler version. The repository CI installs
   protoc 37.0 (sha256-verified), runs the compile and the
   `scripts/generate_nas_proto.py --check` drift gate, so the byte-level drift
   gate is no longer a maintainer-local convention. Pyright remains a local gate
   only (see item 11).
10. **Python is the only generated language in this round.** Go generation is not
    performed (no unnecessary Go dependency was introduced). The descriptor set is
    the input a Go generator would consume.
11. **Pyright is not a CI gate.** `evidence/pyright-report.json` is a local
    authoring result (0 errors / 0 warnings with pyright 1.1.414). It is not a
    repository-CI result and must never be described as one; adding Pyright to CI
    is a separate explicit decision (documented in `conformance.json` and the CI
    workflow's notice step).

## Next steps (Establishment / Release / 5GMM, Go, codec generator)

The recommended path is in [docs/design.md](docs/design.md#readiness-and-next-steps).
Short version:

1. Build the **generic Codec Engine** defined by `ca-client-tools` Issue #60 /
   PR #61 as a **DescriptorSet-driven runtime interpreter**: load the pinned
   `FileDescriptorSet` (which now carries structure, encoding metadata *and* the
   rule registry), index messages by EPD/type/direction, and interpret the typed
   options and rules with generic wire primitives (no side-car rule file; no
   YAML schema; no second Protocol IR). Static code generation is only a future
   optional optimization of the same engine. `conditional-rules.json` exists
   only as a checked projection for humans and tooling.
2. Add the **remaining 5GSM lifecycle messages** (Establishment, Release) by
   reusing the IE messages already defined here; the IE structures are the
   expensive part and they are shared.
3. **5GMM** messages need their own IE family but the same option vocabulary and
   generator; do not fold 5GMM IEs into this file.
4. **Go** types can be generated from the same descriptor set with `protoc
   --go_out`; the custom options are language-neutral.
5. Resolve **registry governance** (protobuf contract/artifact kinds,
   descriptor and generated-code drift gates) using
   [docs/registry-protobuf-extension.md](../../../../../docs/registry-protobuf-extension.md)
   before registering or releasing anything. Rights must also be decided first.
6. Keep NGAP on ASN.1/APER; only reuse the upper-layer generation/diagnostic
   machinery, never the NAS IE schema.

## Specification provenance

- 3GPP TS 24.501 V19.6.2 — two separately recorded artefacts:
  - official 3GPP archive `24501-j62.zip` (sha256
    `ac94ed96…757d9d`), published in the 3GPP FTP archive on **2026-03-23**;
  - OpenAMSM internal snapshot `24501-j62-ch8-ch9.docx` (sha256
    `c9529ab7…ebcbcc`, chapters 8 and 9), imported from the pinned OpenAMSM
    snapshot on **2026-11-16**, with different bytes from the official docx.
- 3GPP TS 24.007 V19.5.0 (3GPP archive `24007-j50.zip`, sha256
  `2d9950fe…b7ac4b`; inner docx sha256 `8e2371ba…506c742`) for IE formats,
  categories, IEI and length-indicator rules. The type 1 half-octet IEI rule
  enforced by the validator is clause 11.2.1.1.3/11.2.1.1.4 of this version.
- 3GPP TS 24.008 V19.5.0 (3GPP archive `24008-j50.zip`, sha256
  `8f207733…298cca0`; inner docx sha256 `3ef48f28…4398162`) for PCO/ePCO
  contents and for the TMGI element (clause 10.5.6.13, figure 10.5.154,
  table 10.5.168) that the Requested MBS container embeds starting at octet 2.
- 3GPP TS 23.003 V19.8.0 (Release 19, 3GPP archive `23003-j80.zip`, sha256
  `25c53264…e6fd10`; inner docx sha256 `6de95908…8573a1`) for the delegated
  TMGI structure: clause 30.2 "Structure of TMGI" (5GS MBS, MBS Service ID and
  MCC/MNC value structure) with its NOTE pointing to the EPS counterpart in
  clause 15.2. The archive was verified on 2026-12-14; TS 24.501 cites
  TS 23.003 without a version synchronisation flag, so this is the verification
  artifact for the delegated value-domain reference, not a version pinned by
  TS 24.501. (The similarly named `23003-i80.zip` is TS 23.003 V18.8.0, Release
  18, and is not used as the Release 19 source.)
  `R-DELEGATED-TMGI-MCC-MNC` additionally cites ITU-T Rec. E.212 Annex A; that
  document is not held here and no hash is claimed for it.

Full pin, version, official date, snapshot date and hashes: `evidence/toolchain.json`.
