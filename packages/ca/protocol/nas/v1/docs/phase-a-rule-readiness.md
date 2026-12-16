# Phase A — executable NAS rule metadata for PDU SESSION MODIFICATION REQUEST (0xC9)

> **Historical Phase A document.** The Phase A rule family described here was
> 101 rules at the Phase A head. The round-2 full schema has 833 rules, of
> which 108 are reachable from 0xC9 (the Phase A counts below are retained as
> the historical baseline). Current counts and readiness are in
> [full-schema-20261215.md](full-schema-20261215.md) §4 and
> `evidence/rule-coverage-0xc9.json`.

Status: **Phase A implementation branch, stacked on PR #39, Draft PR only.**
Not merged, not registered, not published, not tagged. `rights_status` remains
`review-required`.

This document is the Phase A audit, rule-coverage matrix and hand-off record.
It answers the question: *given only the ProtoBuf FileDescriptorSet, can every
NAS wire Decode/Encode rule needed by 0xC9 be expressed?*

Short answer: **almost, but not completely.** Every rule that is reachable from
0xC9 now has a typed, machine-interpretable payload in the descriptor set and
every reference resolves. Two rules remain explicitly `INCOMPLETE` (recorded,
not guessed): the known Non-3GPP delay budget packet filter list boundary and
the forward-compatibility unknown packet filter component. The earlier
TMGI-boundary claim was wrong and is corrected: the embedded TS 24.008
length octet makes the TMGI outer framing executable (see
[Known gaps](#known-gaps-and-remaining-risks)). No NAS Decode/Encode
implementation exists; this round only proves schema readiness.

## 1. What changed relative to the PR #39 schema

| Area | PR #39 (schema 1.1.0, registry v2) | Phase A (schema 2.1.0, registry v4) |
|---|---|---|
| Rule count | 55 | 101 |
| Rule kinds | conditional, element-layout, placement, length-width, alternate-iei (5) | + count, length-derivation, consistency, delegated-structure (9) |
| Conditional rules | stable id + normative reference + prose summary | closed boolean expression tree per target field (`all_of` / `any_of` / `not`, context flags, field values, field presence, message direction, list neighbours) |
| Element layout | stable id + prose summary | ordered wire program: fixed octets, typed fields, length fields with derivation, discriminator octets, oneof variants, repeated elements with termination (`container-end` / `element-count` / `next-marker`), conditional blocks, delegated payload |
| Placement | stable id + prose summary | trailer-after-block segments with 1-based segment indices |
| Counts | `count_source_field` on the repeated field | count rule binding count field ↔ repeated list, with operation-dependent constants / list length sources |
| Lengths | `value_source: derived` + optional width rule | length-derivation rule: what the field measures (`following octets`, `named field octets`, `constant`) with per-discriminator cases |
| Cross-spec delegation | free-form `spec_delegation` string | delegated-structure rule: owning specification/clause, boundary kind, fixed/variant widths, `boundary_known` and readiness |
| Unmodelled spare/fixed bits | only in prose notes | message-level `(nas_wire)` fixed bit regions with fixed values |
| Descriptor identity | none | `evidence/nas_schema.descriptor.identity.json` with canonical SHA-256 |
| Rule validation | projection drift only | `scripts/validate_nas_rules.py --check-coverage` validates every payload/reference and the 0xC9 coverage matrix |
| Known limitations | prose only | 0xC9 coverage artifact with readiness classification and explicit `INCOMPLETE` rules |
| Nested layout validation | projection drift only | `validate_nas_rules.py` recursively validates nested layout steps in the inherited element-message context (field existence, repeated-ness, element-message type, nested condition/layout/count/length/delegation references, readiness); violations are hard failures |
| Specification conflicts | free-form record | `NasSpecConflict.rule_ids`; conflict-id uniqueness, required semantic fields, rule resolution and IE usage, treatment values and INCOMPLETE↔fail-closed consistency are validated |
| Fixed bit regions / IEI / encoding order | prose notes only | fixed-bit region ranges/overlap/fit and per-message IEI plus encoding-order metadata are validated as hard failures |
| TMGI framing | recorded as undecidable/`INCOMPLETE` | executable from the embedded TS 24.008 length octet; MBMS Service ID and MCC/MNC value domains delegated with known boundaries |
| Cross-octet bit fields (second round, P2-01) | single-octet mapping only | `bit_positions()` maps every field and fixed region over all occupied bits; a multi-octet field (20-bit flow label, 12-bit VID, 11-bit filter count, 16-bit length/value) is legal and overlap in any octet is a hard failure; incomplete field coordinates are rejected |
| IEI ↔ format/category (second round, P2-02) | IEI values checked, format/category only presence-checked | 4-bit IEI ⇔ format `TV` ⇔ category `TYPE_1` (TS 24.007 11.2.1.1.3/11.2.1.1.4), including alternate IEIs; IEI uniqueness stays per message |
| Conditional block ↔ field condition (second round, P2-03) | nested references resolved | when the block rule directly binds a field encoded in the block, the field must name the same condition; independent conditions remain legal and no semantic equivalence between different rule ids is inferred |
| Oneof encoding order (second round, P2-04) | set of orders per oneof | all non-synthetic oneof members must declare `encoding_order` and share one wire position, which must not collide with normal fields or another oneof |

## 2. Audit method

The audit re-read the PR #39 schema, the TS 24.501 V19.6.2 clauses cited in the
package and the descriptor set actually produced by the pinned protoc
(`libprotoc 37.0`). For every rule used by 0xC9 the classification is:

- **structured executable metadata** — the engine can evaluate/frame it from
  the descriptor set alone;
- **structured executable with context** — the predicate depends on caller
  state (for example "the UE requests always-on"), declared as a stable context
  key; a caller that omits it gets an explicit error;
- **delegated with known boundary** — NAS framing is fully expressed; payload
  octets belong to another specification and remain typed octets;
- **incomplete** — the descriptor records an explicit gap; a strict engine must
  fail closed.

The machine-readable matrix is generated, not hand-maintained:
`evidence/rule-coverage-0xc9.json`.

| Audit item | Result |
|---|---|
| 1. ProtoBuf message ↔ IE mapping | 21/21 occurrences (4 header + 17 optional) carry `(nas)` occurrence metadata; checked by tests |
| 2. IEI, IE format, IE length and length width | all optional IEs declare IEI, IEI width, format, category, length indicator and value bounds; TLV-E/TLV widths explicit; a 4-bit IEI is only accepted with format TV and category TYPE_1 (TS 24.007 11.2.1.1.3/11.2.1.1.4) |
| 3. Mandatory / optional / conditional presence | 4 header fields metadata-mandatory; 17 optional IEs each reference an executable conditional rule (17 context-key rules); a conditional block and a field it directly gates must name the same existence rule |
| 4. Encoding order and IE placement | `encoding_order` 1..21; QosRule trailer octets use a structured placement rule; a non-synthetic oneof occupies exactly one encoding position shared by all of its mutually exclusive members |
| 5. Oneof ↔ protocol discriminator | every non-synthetic oneof member declares discriminator kind, value and source (wire type octet / sibling / ancestor / embedded IEI) |
| 6. Bit field position, width and value | bit coordinates + fixed/spare bit regions; every field/region is mapped over all occupied bits using the TS 24.007 order (`bit_octet`, `bit_msb` default 8, multi-octet continuation), so fixed regions are validated (range, value fit under the declared width, no overlap within an octet, across octets, or with modelled bits); two carrier-width defects were previously corrected (VLAN VID 16→12 bits, IPv6 flow label 24→20 bits) |
| 7. Nested structure and repeated element layout | 26 element-layout rules cover every repeated element reachable from 0xC9 (QoS rule, packet filter/component, packet filter list wrapper, QoS flow description/parameter, mapped EPS context/parameter, ePCO unit/container, MBS session and TMGI, SLAA parameter, non-3GPP device/port range, delay budget entry/QFI, URSP report/identifier, RTP MMII entry/MID tag) |
| 8. Length derivation, element count, list count | 13 length-derivation rules and 10 count rules state what is measured/how the count is derived, including operation-dependent cases |
| 9. Alternate IEI and direction rules | legacy IEI `0x7F` structured on the mapped EPS field; per-message IEI uniqueness, IEI width fit, 4-bit-IEI/type-1 consistency and encoding-order slot uniqueness (including one shared position per oneof) are validated; QFD EPS-bearer-identity MO prohibition expressed as a message-direction condition |
| 10. Explicit references to other specifications | 14 delegated-structure rules with owning spec/clause, boundary kind and `boundary_known`; no free-form delegation strings remain in the executable path |

## 3. 0xC9 rule coverage matrix

Occurrence status from `evidence/rule-coverage-0xc9.json`. "Executable" includes
`executable-with-context`; delegated-framing means every NAS octet boundary is
in the descriptor and only the delegated payload contents belong to another
specification.

| # | IE occurrence | IEI / format | Status | Notes |
|---|---|---|---|---|
| 1 | Extended protocol discriminator | V | executable | header |
| 2 | PDU session identity | V | executable | header |
| 3 | Procedure transaction identity | V | executable | header |
| 4 | Message type | V | executable | header, 0xC9 |
| 5 | 5GSM capability | 0x28 TLV | executable | bit fields + spare regions |
| 6 | 5GSM cause | 0x59 TV | executable | enum + open values |
| 7 | Maximum number of supported packet filters | 0x55 TV | executable | 11-bit field + spare bits |
| 8 | Always-on PDU session requested | 0x0B TV (type 1) | executable | half-octet IE |
| 9 | Integrity protection maximum data rate | 0x13 TV | executable | two 8-bit values |
| 10 | Requested QoS rules | 0x7A TLV-E | executable | rule/operation/list/trailer layouts |
| 11 | Requested QoS flow descriptions | 0x79 TLV-E | executable framing; delegated EPS param contents | QoS flow parameters fully typed; EPS bearer parameter payload delegated |
| 12 | Mapped EPS bearer contexts | 0x75 TLV-E / legacy 0x7F | executable framing; delegated EPS parameter contents | alternate IEI structured |
| 13 | Extended protocol configuration options | 0x7B TLV-E | executable framing; delegated PCO unit contents | semantic list boundary via `next-marker` |
| 14 | Port management information container | 0x74 TLV-E | executable framing; delegated TS 24.539 payload | IE length known |
| 15 | IP header compression configuration | 0x66 TLV | executable framing; delegated ROHC container | MAX_CID + conditional pair |
| 16 | Ethernet header compression configuration | 0x1F TLV | executable | 2-bit CID length |
| 17 | Requested MBS container | 0x70 TLV-E | executable framing; delegated TMGI value domains | IPv4/IPv6 session IDs executable; TMGI outer framing executable from the embedded TS 24.008 length octet (3- or 6-octet contents); MBMS Service ID and MCC/MNC value domains delegated with known boundaries |
| 18 | Service-level-AA container | 0x72 TLV-E | executable framing; delegated parameter payloads | parameter pairing rule |
| 19 | Non-3GPP delay budget | 0x73 TLV-E | **incomplete (packet filter list)** | value/flags/QFI list and the packet filter list wrapper executable; entry layout cannot be bounded when multiple entries carry a packet filter list |
| 20 | URSP rule enforcement reports | 0x36 TLV | executable framing; delegated identifier value domain | one-octet identifiers framed from figure 9.11.4.38.2 |
| 21 | Non-3GPP device information | 0x7C TLV-E | executable framing; delegated device identifier/payloads | PDU-type-selected connection variants + IPv6 exclusivity |

Rule readiness across the whole registry and the 0xC9-reachable subgraph:

| Readiness | Registry | Reachable from 0xC9 |
|---|---|---|
| executable | 68 | 68 |
| executable with caller context | 17 | 17 |
| delegated, known boundary | 14 | 14 |
| incomplete | 2 | 2 (1 known + 1 forward-compatibility) |
| **total** | **101** | **101** |

The single known 0xC9 wire gap is
`R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT`, so
`known_wire_metadata_complete` is still `false` solely because of the Non-3GPP
delay budget entry. The other incomplete rule is the forward-compatibility
`R-DELEGATED-UNKNOWN-PACKET-FILTER-COMPONENT` (an unknown packet filter
component type has no derivable value length). It is marked
`forward_compatibility` in the coverage artifact so it is not confused with a
known 0xC9 requirement; the other forward-compatibility rules
(`R-DELEGATED-UNKNOWN-EPCO-CONTAINER`, `R-DELEGATED-UNKNOWN-QOS-FLOW-PARAM`,
`R-DELEGATED-UNKNOWN-SERVICE-LEVEL-AA-PARAM`,
`R-UNKNOWN-ADDITIONAL-PARAMETER-LAYOUT`) are delegated with known boundaries.
The TMGI variant of the Requested MBS container is no longer incomplete: its
outer framing is executable from the embedded 1-octet length of TMGI contents,
and only the MBMS Service ID / MCC-MNC value domains are delegated.

## 4. New rule types and semantics

All payloads are ProtoBuf messages in `nas_options.proto`; they travel inside
the FileDescriptorSet through `(nas_file).rules`. No field is free text except
documentation fields (`summary`, `notes`, `readiness_note`, `context_description`),
which the validator never reads as executable input.

| Kind | Payload | Executable semantics |
|---|---|---|
| conditional | `NasConditionRule` → `NasConditionBinding[]` | per-target-field boolean expression; `all_of`/`any_of`/`not`; operands: context flag, field value (`equals`/`not-equals`/`in`/`not-in`, numeric or enum), field presence, message direction, repeated-list predecessor/successor; scope `encode`/`decode`/`both`; presence required when the expression is true (`EXECUTABLE_WITH_CONTEXT` when a context key is used) |
| element-layout | `NasElementLayoutRule` → `NasLayoutStep[]` | ordered octet program: fixed octets, field, length field (with derivation), discriminator octet, oneof variant, repeated element (termination/terminator values/width), conditional block, delegated payload, end |
| placement | `NasPlacementRule` → `NasPlacementSegment[]` | trailer-after-block segments with 1-based indices; fields in the same segment share one octet |
| count | `NasCountRule` | binds count field ↔ repeated list; default source `encoded-element-count`; per-discriminator cases (`constant`, `encoded-element-count`, case-specific list); min/max |
| length-derivation | `NasLengthDerivationRule` | binds derived length field to measure (`following-octets-in-element`, `named-field-octets`, `constant-octets`), optional width rule and per-discriminator cases |
| delegated-structure | `NasDelegatedRule` | owning specification/clause/table, boundary kind (length-delimited, enclosing-remaining, fixed, variant), fixed/variant widths, value-domain flag, `boundary_known`; unknown boundary forces `INCOMPLETE` |
| consistency | `NasConsistencyRule` | cross-field consistency; sequence pairing (discriminator values, adjacency, one-to-one) used for the Service-level-AA payload pairing |

New typed option fields: `count_rule_id`, `length_derivation_rule_id`,
`delegation_rule_id`, `consistency_rule_id`, `decoder_only` on fields;
`value_layout_rule_id` on IE messages; and the `(nas_wire)` message option
(fixed bit regions, absolute value width, nested layout rule).

## 5. DescriptorSet identity

- Descriptor: `evidence/nas_schema.descriptor.pb` (164,213 bytes)
- Identity: `evidence/nas_schema.descriptor.identity.json`
- Schema version `2.1.0`, rules registry version `4`, specification
  `3GPP TS 24.501 V19.6.2`, 101 rules, 4 schema identities.
- SHA-256 of the canonical descriptor artifact (pinned protoc 37.0,
  `--include_imports`):
  `fc032a71e96dab7a2268b8d28cce2550d2c0da20561e97d7df7994ea520461fa`
  (164,213 bytes). The identity file is the authoritative record; the value
  changes whenever the schema changes.
  - Two Phase B P1 follow-ups changed this identity after the Phase A rounds.
    The first follow-up (`fc17a210…f9d3`, 164,140 bytes) declared the mandatory
    presence of both `QosFlowBitRate` fields plus `value_min: 1` on `unit`. The
    correction round removes that generic `value_min` while keeping both fields
    mandatory, so a complete three-octet parameter with unit 0 is accepted on
    receive and interpreted as 1 Kbps per TS 24.501 9.11.4.12 NOTE 2; the
    descriptor is `fc032a71…61fa` (164,213 bytes). No field, type, rule, wire
    position or registry entry changed in either round; the descriptor identity
    file and `rule-coverage-0xc9.json` were regenerated from the edited `.proto`
    sources with the pinned protoc, and `conditional-rules.json` stayed
    unchanged (verified by `--check`).
- The digest is deliberately **not** stored inside the descriptor set; the
  identity file is a side-car, so there is no self-referential digest.
- The identity record also pins the generator script SHA-256, the protoc
  version output and every source `.proto` SHA-256.
- `conditional-rules.json` remains a generated, byte-checked review projection;
  `evidence/rule-coverage-0xc9.json` is a generated, byte-checked coverage
  projection. Neither is an independent rule source.

## 6. Validation and tests

Executed locally (Windows, pinned protoc 37.0, protobuf runtime 7.37.0,
Python 3.14.6, hash-pinned external DOCX available):

| Command | Result |
|---|---|
| `python scripts/generate_nas_proto.py --check` | OK (generated Python/.pyi, descriptor set, identity file, `conditional-rules.json` all match the `.proto` sources) |
| `python scripts/validate_nas_rules.py --check-coverage` | OK; 101/101 rules classified and reachable, `known_wire_metadata_complete: false`; the only known `INCOMPLETE` rule is `R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT` (2 `INCOMPLETE` rules in total including the forward-compatibility one) |
| `python -m unittest tests.test_nas_proto_schema tests.test_nas_spec_fixture tests.test_nas_rule_readiness` | 170 tests OK, 0 skipped (with the hash-pinned external DOCX) |
| `python -m unittest discover -s tests` | 269 tests OK (skipped=6: the pre-existing optional external-source gates) |
| `python scripts/validate_registry.py` | PASS (registry, locks, catalog, standardRef gates) |
| `python -m pyright` (1.1.414, local-only) | 9 files, 0 errors / 0 warnings |

In CI the two external-DOCX table comparisons are still skipped by design (no
3GPP source is provisioned in CI), so CI test counts differ from the local
170/269 counts; local and CI results are never conflated. The external
specification comparison was re-executed locally against the hash-pinned
OpenAMSM chapters 8–9 snapshot `24501-j62-ch8-ch9.docx` (SHA-256
`c9529ab724caae9ccf8342b735ccdeebb92ca92d5349ad759c09ed38e5ebcbcc`): 21/21 IE
rows were compared and `SpecDerivedComparisonTests` passed (8 tests OK). That is
a local authoring result, not a CI result.

The second round added 20 tests: multi-octet bit occupancy and cross-octet
fixed-region overlap (`FixedBitRegionTests`), IEI-width/format/category
consistency including alternate IEIs (`IeiEncodingOrderTests`), conditional
block ↔ field condition consistency with an independent-condition positive case
(`LayoutRecursionNegativeTests`), and oneof encoding-order completeness/shared
position/collision tests (`OneofEncodingOrderTests`).

Required test coverage (all in `tests/test_nas_rule_readiness.py`, plus the
existing schema tests):

1. ProtoBuf compile/drift: `test_generated_modules_and_descriptor_are_not_hand_edited`, `test_descriptor_generation_is_byte_deterministic`.
2. Custom-option completeness: `CustomOptionCompletenessTests`.
3. Rule-registry reference integrity: `RegistryReferenceIntegrityTests`.
4. Descriptor determinism and identity: `DescriptorDeterminismTests`.
5. JSON projection ↔ descriptor consistency: `ProjectionConsistencyTests`.
6. Rule version / unknown-rule rejection: `RuleVersionRejectionTests`.
7. 0xC9 metadata coverage: `C09MetadataCoverageTests`.
8. Negative tests (dangling reference, missing payload, broken field reference, duplicate id, incomplete rule without note): `NegativeRuleTests`.
9. TMGI length model (three/six-octet contents, illegal length values, length-vs-content mismatch, MCC/MNC completeness, following-session boundary): `TmgiLengthModelTests`.
10. Recursive nested-layout negatives (nested field missing, optional message declared repeated, wrong element message, dangling nested condition/layout reference, executable parent depending on an incomplete variant, delegated unknown boundary declared executable): `LayoutRecursionNegativeTests`.
11. Specification-conflict semantics (duplicate id, unregistered rule, rule not used by the IE, enforce on an incomplete rule, unspecified treatment, missing semantic field, untraceable incomplete rule): `SpecConflictSemanticTests`.
12. Fixed bit regions (octet/bit/width range, value fit, overlapping regions, overlap with modelled bits): `FixedBitRegionTests`.
13. IEI and encoding order (duplicate IEI within a message, IEI width overflow, duplicate encoding-order slot, optional IE without condition rule, per-message rather than global IEI uniqueness): `IeiEncodingOrderTests`.
14. Multi-octet bit fields (20-bit flow label, 12-bit VID, 11-bit filter count, 16-bit length/value occupancy; fixed region overlapping a later octet of a multi-octet field; missing `bit_width`; `bit_msb` out of range): `FixedBitRegionTests.test_multi_octet_bit_fields_occupy_every_octet` etc.
15. IEI ↔ format/category (type 1 half-octet IEI must be TV/TYPE_1; non-type-1 4-bit IEI rejected; type 1 8-bit IEI rejected; alternate IEI width consistency): `IeiEncodingOrderTests.test_type_1_*`, `test_non_type_1_*`, `test_alternate_iei_width_*`.
16. Conditional block ↔ field condition (same existence rule accepted; disagreement rejected; an independent field condition inside a block is allowed; TMGI and Non-3GPP layouts preserved): `LayoutRecursionNegativeTests.test_conditional_block_and_gated_field_share_one_existence_rule` etc.
17. Oneof encoding order (all members declare one shared position; missing order rejected; differing members rejected; collision with a normal field rejected; different oneofs keep their own positions): `OneofEncodingOrderTests`.

CI (GitHub Actions `Validate Registry`) installs the pinned protoc, runs the
descriptor/identity/registry drift gates, `validate_nas_rules.py
--check-coverage`, the NAS gates and the full test suite. Because this PR is
stacked on the PR #39 branch, the workflow was dispatched on the branch
(`workflow_dispatch`), not triggered as a `pull_request` automatic check.

Second-round remediation code head (current):

- Run **49203914047**, branch `feat/nas-phase-a-executable-rules-20261211`,
  commit `28c05dbbcdd37d7eb7b51abd7c31fe0cb0ad7155`: `nas-proto-schema`
  **SUCCESS** (pinned protoc 37.0 with sha256 verification; generator,
  identity and projection drift gate; rule validator 101/101 with the known
  incomplete rule reported; 170 NAS tests with 2 external-DOCX skips as
  designed) and `registry` **SUCCESS** (269 tests, 12 skips; registry, catalog,
  lock, standardRef and portal gates; RESOLUTION / CAPABILITY_CALLABLE reported
  NOT_RUN, not PASS). The follow-up commit that records this run is
  evidence/documentation only. CI skips the two external-DOCX comparisons by
  design; the local execution of those comparisons is recorded separately above
  and in `evidence/conformance.json`.

Previous remediation head:

- Run **48762852104**, branch `feat/nas-phase-a-executable-rules-20261211`,
  commit `fb2bafd1cbd1aaba179b8d8eea873690ce266877`: `nas-proto-schema`
  **SUCCESS** (pinned protoc 37.0 with sha256 verification; generator,
  identity and projection drift gate; rule validator 101/101 with the known
  incomplete rule reported; 150 NAS tests with 2 external-DOCX skips as
  designed) and `registry` **SUCCESS** (249 tests, 12 skips; registry, catalog,
  lock, standardRef and portal gates). Note that CI skipped the two
  external-DOCX comparisons by design; the local execution of those two
  comparisons is recorded separately above and in `evidence/conformance.json`.

Historical pre-remediation head:

- Run **48744978916**, commit `147dbb9`: `nas-proto-schema` **SUCCESS**
  (generator/identity/registry drift, rule validator + coverage gate, 118 NAS
  tests with 2 external-DOCX skips) and `registry` **SUCCESS** (217 tests, 12
  skips). Links are recorded in `evidence/conformance.json`.

## 7. Known gaps and remaining risks

### 7.1 Incomplete rules (explicit, fail-closed)

**Known 0xC9 wire gap (1 rule).**

- `R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT` — the IE references the QoS-rule
  packet filter list format. The layout now expresses the `PacketFilterList`
  wrapper correctly with the new executable `R-PACKET-FILTER-LIST-LAYOUT`
  (repeated `PacketFilter` elements, container-end termination), and the entry
  layout's conditional block contains a FIELD step for the wrapper with
  `element_layout_rule_id = R-PACKET-FILTER-LIST-LAYOUT`. The entry layout
  itself remains INCOMPLETE/fail-closed because neither a packet-filter count
  nor a per-entry length exists: when more than one delay budget entry is
  concatenated, the boundary is not derivable. Recorded as
  `C-NON-3GPP-DELAY-BUDGET-PF-LIST-BOUNDARY`, which names the affected rule ids
  and keeps the `DO_NOT_ENFORCE_PENDING_REVIEW` treatment; the other conflict
  `C-NON-3GPP-DELAY-BUDGET-MIN-LENGTH` is unchanged in substance. A strict
  engine must fail closed when a delay budget entry carries a packet filter
  list.

**Forward-compatibility (not a known 0xC9 gap, 1 rule).**

- `R-DELEGATED-UNKNOWN-PACKET-FILTER-COMPONENT` — an unknown packet filter
  component type has no derivable value length. It is marked
  `forward_compatibility` and is not a known 0xC9 requirement.

**Corrected — no longer a gap: TMGI.**

The earlier claim that the embedded TMGI boundary is undecidable was wrong.
TS 24.501 clause 9.11.4.30, figure 9.11.4.30.3 codes the TMGI per TS 24.008
clause 10.5.6.13 "starting from octet 2"; TS 24.008 figure 10.5.154 therefore
puts the 1-octet "length of TMGI contents" INSIDE the embedded TMGI (octet 2),
followed by the 3-octet MBMS Service ID and the optional 3-octet MCC/MNC
(octets 6..8; if octet 6 is included then octets 7 and 8 are included). The
contents length is 3 or 6 octets. Consequently `R-MBS-TMGI-SESSION-ID-LAYOUT`
is EXECUTABLE, `R-DELEGATED-TMGI` is a known-boundary DELEGATED rule for the
MBMS Service ID value domain, and the new rules `R-LENGTH-TMGI-CONTENTS`,
`R-TMGI-MCC-MNC-PRESENCE` and `R-DELEGATED-TMGI-MCC-MNC` were added; the wrong
conflict record for the TMGI length was deleted. The Requested MBS container
occurrence (0x70 TLV-E) is therefore no longer incomplete; only its MBMS/PLMN
value domains are delegated.

**TMGI specification sources (second round, P2-05).** `evidence/toolchain.json`
now records every specification the TMGI framing depends on, with the same
provenance discipline as TS 24.501:

- TS 24.501 V19.6.2 §9.11.4.30: official archive `24501-j62.zip` (sha256
  `ac94ed96…757d9d`, inner docx `b21fa8f2…819eaa`). Table 9.11.4.30.1 states the
  TMGI is coded per TS 24.008 clause 10.5.6.13 "starting from octet 2" and that
  the TMGI structure is defined in TS 23.003. This was re-checked in the
  **official** docx on 2026-12-14, separate from the OpenAMSM internal snapshot
  (`c9529ab7…ebcbcc`) and from the schema authoring date (2026-12-10).
- TS 24.008 V19.5.0 §10.5.6.13: official archive `24008-j50.zip` (sha256
  `8f207733…298cca0`, inner docx `3ef48f28…4398162`). The clause, figure
  10.5.154 and table 10.5.168 were re-checked in the official docx; the rule
  registry's TMGI rules already cite this exact version.
- TS 23.003 V19.8.0 (Release 19) §30.2 "Structure of TMGI" (5GS MBS): official
  archive `23003-j80.zip` (sha256 `25c53264…e6fd10`, inner docx
  `6de95908…8573a1`; the title table reads `V19.8.0 (2026-09) ... (Release 19)`).
  MBS Service ID is three octets (6 hexadecimal digits), MCC three digits and
  MNC two or three digits, matching the delegated value-domain note in the
  schema; the clause NOTE says the 5GS structure is similar to the EPS MBMS
  structure in clause 15.2. TS 24.501 cites TS 23.003 without a version
  synchronisation flag, so V19.8.0 is recorded as the verified Release 19
  artifact, not as a version pinned by TS 24.501. The similarly named
  `23003-i80.zip` is `V18.8.0 (2026-06)`, Release 18, and was not used.
  `R-DELEGATED-TMGI-MCC-MNC` also cites ITU-T Rec. E.212 Annex A; that document
  is not held here and no hash is claimed for it.
- The official archive and inner-docx hashes for 24.007/24.008/23.003 were
  recorded by re-downloading from the 3GPP FTP on 2026-12-14; the source
  documents themselves remain external evidence and are not committed. The
  local table-comparison result (run with the hash-pinned external DOCX) and the
  CI skip of the two table-backed tests remain distinct facts.

### 7.2 Future NAS Codec Engine boundary

The future generic 5GS NAS Codec Engine is defined by `ca-client-tools` Issue
#60 / PR #61 and is **not** implemented here. Its architecture statement, now
mirrored in the package README and `docs/design.md`, is:

- the primary implementation is a **DescriptorSet-driven runtime interpreter**
  that loads the pinned `FileDescriptorSet` and executes the typed options and
  rule payloads with generic wire primitives;
- static code generation is only a future optional optimization of the same
  DescriptorSet-driven engine, never a second schema;
- **ProtoBuf + Custom Options + `FileDescriptorSet` are the only authoritative
  schema** — no YAML NAS schema and no second CA Protocol IR;
- Free5GC remains optional differential-test evidence, not a production/runtime
  dependency of the future engine; the published Provider 3.0.0, CA-SL 1.6.0,
  Compiler /2 and Owner 1.6.0 are unchanged by this documentation update.

### 7.3 Not gaps but engine API requirements

- The 17 message-level optional-IE conditions are UE/network state decisions
  that are not present on the wire. They are structured as declared context
  keys (`EXECUTABLE_WITH_CONTEXT`); a caller that does not supply the context
  must get an explicit error, never a default inclusion decision.
- Delegated payloads (PCO unit contents, EPS parameter contents, port
  management container, Service-level-AA payload, FQDN, non-3GPP device
  identifier, URSP identifier value domain, ROHC container) remain opaque
  octets by 3GPP design. Their NAS boundaries are expressed; their contents are
  not NAS-level rules and require no message-specific parser.
- The `rights_status` remains `review-required`; no 3GPP specification text is
  copied into this schema beyond the already-reviewed facts.

### 7.4 Semantic validation rules that are not wire-layout rules

The descriptor now expresses presence, framing, order, length, count,
discriminator and derived-value rules. Some 3GPP constraints are protocol
semantics on top of a correctly framed wire, not additional wire layout, and are
deliberately **not** encoded as presence/layout rules in this phase:

- E-bit meaning for create/modify operations (Mapped EPS bearer contexts, QoS
  flow descriptions) and DQR semantics;
- packet filter combination rules (match-all exclusivity, the "only one of"
  address/port/MAC pairs, TS 23.501 traffic-descriptor validity);
- receiver behaviour such as remapping an unknown 5GSM cause.

The fields and their documented meaning are modelled; enforcing these rules is
Phase B validator/engine work. They are not hidden wire rules: an engine can
frame and decode the octets without them, but must not claim full protocol
semantic validation until they are implemented.

### 7.5 Out of scope for this phase

NAS Decode/Encode implementation, codec vectors, Free5GC replacement, 5GMM,
security processing, Provider contract changes and mass migration of other
messages. No test in this branch mocks or claims a NAS Codec.

## 8. Answer to the Phase A question

**No — not completely, yet.** Given only the FileDescriptorSet, a generic engine
now has:

- every IE occurrence, IEI, format, presence, order, length, bit coordinate,
  discriminator, list/count and derived-length rule for 0xC9;
- every nested/repeated element framing rule for the IEs reachable from 0xC9,
  including the requested MBS container's TMGI outer framing (embedded TS 24.008
  length octet) and the packet filter list wrapper;
- no hidden rule that would require a message-specific handwritten parser for
  the known, non-delegated parts;
- explicit fail-closed markers for the one remaining known framing gap (the
  packet filter list of the Non-3GPP delay budget), plus one
  forward-compatibility INCOMPLETE rule for unknown packet filter components;
- structured context keys for the 17 decisions that are not inferable from the
  wire.

It does **not** yet have a complete, gap-free wire description for every legal
0xC9 value: the packet filter list of the Non-3GPP delay budget cannot be
bounded from the descriptor alone when multiple delay budget entries are
concatenated. Closing that needs either a normative clarification or a reviewed
delegation that fixes the width/count, not a parser and not prose. TMGI is no
longer part of that gap list: only its MBMS Service ID and MCC/MNC value domains
remain delegated, with known boundaries.

This phase proves schema readiness, not Codec implementation. Decode/Encode
remain unimplemented and are Phase B work.
