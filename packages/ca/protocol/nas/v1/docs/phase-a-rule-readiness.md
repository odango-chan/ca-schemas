# Phase A — executable NAS rule metadata for PDU SESSION MODIFICATION REQUEST (0xC9)

Status: **Phase A implementation branch, stacked on PR #39, Draft PR only.**
Not merged, not registered, not published, not tagged. `rights_status` remains
`review-required`.

This document is the Phase A audit, rule-coverage matrix and hand-off record.
It answers the question: *given only the ProtoBuf FileDescriptorSet, can every
NAS wire Decode/Encode rule needed by 0xC9 be expressed?*

Short answer: **almost, but not completely.** Every rule that is reachable from
0xC9 now has a typed, machine-interpretable payload in the descriptor set and
every reference resolves. Three rule families remain explicitly
`INCOMPLETE` (recorded, not guessed): the TMGI boundary and the non-3GPP delay
budget packet filter list boundary. They are listed in
[Known gaps](#known-gaps-and-remaining-risks). No NAS Decode/Encode
implementation exists; this round only proves schema readiness.

## 1. What changed relative to the PR #39 schema

| Area | PR #39 (schema 1.1.0, registry v2) | Phase A (schema 2.0.0, registry v3) |
|---|---|---|
| Rule count | 55 | 97 |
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
| 2. IEI, IE format, IE length and length width | all optional IEs declare IEI, IEI width, format, category, length indicator and value bounds; TLV-E/TLV widths explicit |
| 3. Mandatory / optional / conditional presence | 4 header fields metadata-mandatory; 17 optional IEs each reference an executable conditional rule (17 context-key rules) |
| 4. Encoding order and IE placement | `encoding_order` 1..21; QosRule trailer octets use a structured placement rule |
| 5. Oneof ↔ protocol discriminator | every non-synthetic oneof member declares discriminator kind, value and source (wire type octet / sibling / ancestor / embedded IEI) |
| 6. Bit field position, width and value | bit coordinates + fixed/spare bit regions; two carrier-width defects corrected (VLAN VID 16→12 bits, IPv6 flow label 24→20 bits) |
| 7. Nested structure and repeated element layout | 25 element-layout rules cover every repeated element reachable from 0xC9 (QoS rule, packet filter/component, QoS flow description/parameter, mapped EPS context/parameter, ePCO unit/container, MBS session, SLAA parameter, non-3GPP device/port range, delay budget entry/QFI, URSP report/identifier, RTP MMII entry/MID tag) |
| 8. Length derivation, element count, list count | 12 length-derivation rules and 10 count rules state what is measured/how the count is derived, including operation-dependent cases |
| 9. Alternate IEI and direction rules | legacy IEI `0x7F` structured on the mapped EPS field; QFD EPS-bearer-identity MO prohibition expressed as a message-direction condition |
| 10. Explicit references to other specifications | 13 delegated-structure rules with owning spec/clause, boundary kind and `boundary_known`; no free-form delegation strings remain in the executable path |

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
| 17 | Requested MBS container | 0x70 TLV-E | **incomplete (TMGI only)** | IPv4/IPv6 session IDs executable; TMGI boundary gap |
| 18 | Service-level-AA container | 0x72 TLV-E | executable framing; delegated parameter payloads | parameter pairing rule |
| 19 | Non-3GPP delay budget | 0x73 TLV-E | **incomplete (packet filter list)** | value/flags/QFI list executable; PF list boundary gap |
| 20 | URSP rule enforcement reports | 0x36 TLV | executable framing; delegated identifier value domain | one-octet identifiers framed from figure 9.11.4.38.2 |
| 21 | Non-3GPP device information | 0x7C TLV-E | executable framing; delegated device identifier/payloads | PDU-type-selected connection variants + IPv6 exclusivity |

Rule readiness across the whole registry and the 0xC9-reachable subgraph:

| Readiness | Registry | Reachable from 0xC9 |
|---|---|---|
| executable | 64 | 64 |
| executable with caller context | 17 | 17 |
| delegated, known boundary | 12 | 12 |
| incomplete | 4 | 4 (3 known + 1 forward-compatibility) |
| **total** | **97** | **97** |

The forward-compatibility incomplete rule is
`R-DELEGATED-UNKNOWN-PACKET-FILTER-COMPONENT` (an unknown packet filter
component type has no derivable value length). It is marked
`forward_compatibility` in the coverage artifact so it is not confused with a
known 0xC9 requirement.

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

- Descriptor: `evidence/nas_schema.descriptor.pb`
- Identity: `evidence/nas_schema.descriptor.identity.json`
- Schema version `2.0.0`, rules registry version `3`, specification
  `3GPP TS 24.501 V19.6.2`, 97 rules, 4 schema identities.
- SHA-256 of the canonical descriptor artifact (pinned protoc 37.0,
  `--include_imports`): recorded in the identity file (the current value is
  listed in the PR body / evidence and changes whenever the schema changes).
- The digest is deliberately **not** stored inside the descriptor set; the
  identity file is a side-car, so there is no self-referential digest.
- The identity record also pins the generator script SHA-256, the protoc
  version output and every source `.proto` SHA-256.
- `conditional-rules.json` remains a generated, byte-checked review projection;
  `evidence/rule-coverage-0xc9.json` is a generated, byte-checked coverage
  projection. Neither is an independent rule source.

## 6. Validation and tests

Executed locally (Windows, pinned protoc 37.0, protobuf runtime 7.37.0):

| Command | Result |
|---|---|
| `python scripts/generate_nas_proto.py --check` | OK (generated Python/.pyi, descriptor set, identity file, `conditional-rules.json` all match the `.proto` sources) |
| `python scripts/validate_nas_rules.py --check-coverage` | OK; 97/97 rules classified, 3 known `INCOMPLETE` rules, `known_wire_metadata_complete: false` |
| `python -m unittest discover -s tests` | 217 tests OK (8 skipped: protoc/external-DOCX/optional gates) |
| `python scripts/validate_registry.py` | PASS (registry, locks, catalog, standardRef gates) |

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

CI (GitHub Actions `Validate Registry`) installs the pinned protoc, runs the
descriptor/identity/registry drift gates, `validate_nas_rules.py
--check-coverage`, the NAS gates and the full test suite. Because this PR is
stacked on the PR #39 branch, the workflow was dispatched on the branch:

- Run **48744978916**, branch `feat/nas-phase-a-executable-rules-20261211`,
  commit `147dbb9`: `nas-proto-schema` **SUCCESS** (generator/identity/registry
  drift, rule validator + coverage gate, 118 NAS tests with 2 external-DOCX
  skips) and `registry` **SUCCESS** (217 tests, 12 skips; registry/catalog/locks
  and portal gates). Links are recorded in `evidence/conformance.json`.

## 7. Known gaps and remaining risks

### 7.1 Incomplete rules (explicit, fail-closed)

1. `R-DELEGATED-TMGI` / `R-MBS-TMGI-SESSION-ID-LAYOUT` — the TMGI width is
   defined by TS 24.008 clause 10.5.6.13 / TS 23.003 as 3 or 6 octets, and the
   Requested MBS container has neither a per-session length nor a session
   count. A concatenated TMGI session list therefore has no derivable boundary.
   Recorded as specification conflict `C-MBS-TMGI-LENGTH`; a strict engine must
   fail closed for TMGI-typed MBS sessions. IPv4/IPv6 session-ID variants are
   fully executable.
2. `R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT` — the IE references the QoS-rule
   packet filter list format, whose element count comes from the QoS rule
   operation octet; the delay budget entry has no such octet and no length.
   Recorded as `C-NON-3GPP-DELAY-BUDGET-PF-LIST-BOUNDARY`; a strict engine must
   fail closed when a delay budget entry carries a packet filter list.

### 7.2 Not gaps but engine API requirements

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

### 7.3 Semantic validation rules that are not wire-layout rules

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

### 7.4 Out of scope for this phase

NAS Decode/Encode implementation, codec vectors, Free5GC replacement, 5GMM,
security processing, Provider contract changes and mass migration of other
messages. No test in this branch mocks or claims a NAS Codec.

## 8. Answer to the Phase A question

**No — not completely, yet.** Given only the FileDescriptorSet, a generic engine
now has:

- every IE occurrence, IEI, format, presence, order, length, bit coordinate,
  discriminator, list/count and derived-length rule for 0xC9;
- every nested/repeated element framing rule for the IEs reachable from 0xC9;
- no hidden rule that would require a message-specific handwritten parser for
  the known, non-delegated parts;
- explicit fail-closed markers for the two remaining framing gaps listed above;
- structured context keys for the 17 decisions that are not inferable from the
  wire.

It does **not** yet have a complete, gap-free wire description for every legal
0xC9 value: the TMGI variant of the Requested MBS container and the packet
filter list of the Non-3GPP delay budget cannot be bounded from the descriptor
alone. Closing those needs either a normative clarification or a reviewed
delegation that fixes the width/count, not a parser and not prose.

This phase proves schema readiness, not Codec implementation. Decode/Encode
remain unimplemented and are Phase B work.
