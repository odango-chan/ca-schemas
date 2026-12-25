# NAS Schema Expressiveness Audit

**Date:** 2026-12-25  
**Repository:** `odango-chan/ca-schemas`  
**Audit base:** `main` at `73b5a7cba27c92217933cec87d414cf408812888`  
**Scope:** public ProtoBuf custom-options contract, embedded NAS rule registry, coverage evidence, and current cross-repository work in progress.  
**Status:** audit baseline / recommendations only; no schema contract or runtime behavior changed.

## 1. Executive conclusion

The current NAS schema is structurally rich, but the statement “all NAS constraints are machine-executable” is not supported.

The repository currently records 833 rules in registry v8. The committed coverage projection reports 458 EXECUTABLE, 258 SEMANTIC_ONLY, 114 DELEGATED and 3 INCOMPLETE. These are readiness classifications, not a proof that every normative constraint is implemented by a runtime.

The current public contract already expresses a substantial wire vocabulary: field and IE structure, bit coordinates, numeric and octet bounds, conditional presence, ordered element layouts, placement, counts, derived lengths, alternate IEIs, consistency relations and delegated boundaries. The remaining gaps are concentrated in constraints that need richer arithmetic, list cardinality independent of a wire count, variant-dependent fixed bits, and partial-bit delegation.

**Recommendation:** do not begin by expanding all 833 rules into Lean. First define the exact wire-grammar fragment supported by the contract, close or explicitly classify the known expressiveness gaps, and build a machine-checkable inventory that maps each wire constraint to a typed descriptor construct and an engine operation. Then prove the contract interpreter against that fragment.

## 2. Audited baseline

### 2.1 Current committed baseline

| Item | Current main evidence |
|---|---|
| Schema version | 2.4.0 |
| Rule registry | v8 |
| NAS message definitions | 58 (37 5GMM, 20 5GSM, 1 security-protected wrapper) |
| Message content rows | 669 |
| IE occurrences | 427 |
| IE definitions | 177 structurally complete; 0 marked partial in the coverage projection |
| Rule definitions | 833 |
| Readiness | 458 EXECUTABLE; 258 SEMANTIC_ONLY; 114 DELEGATED; 3 INCOMPLETE |
| Spec verifier | historical report: 10,017 PASS / 0 FAIL / 73 SKIP / 0 PARTIAL; local DOCX-backed result, not a fresh CI execution |

The 177/177 figure means no `raw_value` placeholder remains in the structural inventory. It does **not** mean every external value domain, protocol procedure condition, list constraint or runtime operation has been proved.

### 2.2 Cross-repository work that is not part of the audit base

These open Draft PRs must remain distinct from the committed main baseline:

- [ca-schemas #51](https://github.com/odango-chan/ca-schemas/pull/51): proposes classifying two RegistrationRequest capability-inclusion conditions as SEMANTIC_ONLY. Its stated rationale is that the optional TLVs are self-delimiting and their application-level inclusion predicates do not determine a wire boundary. CI was reported successful for that PR head; it is not merged.
- [ca-schemas #52](https://github.com/odango-chan/ca-schemas/pull/52): adds explicit QoS precedence width and a QFI spare-bit field. CI was reported successful for that PR head; modify-operation presence semantics and receive-side spare-bit policy remain review items. It is not merged.
- [nas-codec #30](https://github.com/odango-chan/nas-codec/pull/30): isolated Lean 4 Placement Phase 0 experiment. Its Lean and Go CI checks passed on the recorded head. It proves abstract fixed-width and fixed-layout properties, not a refinement of the current production Go implementation.
- [nas-codec #29](https://github.com/odango-chan/nas-codec/pull/29): Placement integration with R1 and QoS wire vectors; open Draft.
- [nas-codec #31](https://github.com/odango-chan/nas-codec/pull/31): SUCI condition-scope correction; open Draft.

Do not combine these PR heads into one assumed accepted baseline. Re-run the audit after their eventual merge or record each accepted delta explicitly.

## 3. What the current contract can already express

The following constructs are present in `contracts/nascodec/v1/nas_options.proto` and the embedded registry:

| Constraint family | Existing typed representation | Audit assessment |
|---|---|---|
| IE framing | IEI, IEI width, format, category, length-indicator width, value octet bounds | Represented |
| Bit fields | bit octet, start bit, width, numeric range | Represented for contiguous fields using the declared MSB-first coordinate convention |
| Fixed / spare bits | `NasFixedBitRegion` with coordinate, width and fixed value | Represented only when unconditional within the containing message value |
| Conditional presence | Boolean expression tree, target binding, scope, explicit necessary/sufficient/biconditional relationship | Represented for the supported expression vocabulary |
| Element framing | Ordered `NasLayoutStep` sequence, nested blocks, repeated elements, oneof variants, terminators, delegated payload steps | Represented for the declared step vocabulary |
| Variable field placement | Absolute-offset or trailer-after-block placement segments | Represented for declared placement patterns |
| Counts | Constant or encoded-element-count source, discriminator cases, min/max count | Represented when the count has a declared source field or constant case |
| Derived lengths | Following octets in element, named-field octets, constant octets, discriminator cases and width-rule reference | Represented for these closed measurement forms |
| Length-field width | Default width plus discriminator/direction cases | Represented |
| Alternate IEI | Primary/alternate IEI mapping and message identity | Represented |
| Cross-field consistency | Presence pairing, mutual exclusion, sequence pairing | Represented for these declared relations |
| External delegation | Specification/clause, boundary kind, fixed/variant width, boundary-known flag | Represented for declared delegation boundaries |
| Spec conflicts | Structured conflict records and treatment | Recorded; runtime enforcement must be checked separately |

This table describes descriptor vocabulary, not proof that every consumer implements every construct.

## 4. Confirmed expressiveness gaps

The following gaps are explicitly documented in the full-schema audit and are consistent with the current contract definitions.

| ID | Gap | Why current vocabulary is insufficient | Consequence |
|---|---|---|---|
| SE-01 | Biased counts such as `n-1` | `NasCountSource` supports constant or encoded element count; there is no count bias/transform operand | Cannot machine-derive or validate those encoded counts |
| SE-02 | General remaining-octets / end-relative length | `NasLengthMeasure` supports following octets in an element, named-field octets and constants, but no general remaining-boundary operand | Some container-end length relationships remain descriptive rather than executable |
| SE-03 | General length arithmetic / comparison | Length derivation is a closed measurement choice; there is no general typed arithmetic expression for relations such as length greater than a bound or a derived length composed from multiple terms | Some normative length constraints cannot be stated as executable predicates |
| SE-04 | Maximum list cardinality without a count source | `NasCountRule.max_count` is attached to a count rule; it cannot bind a list whose wire format has no count field or count source | “At most N entries” constraints are not independently executable |
| SE-05 | Variant-dependent fixed / spare bits | `NasFixedBitRegion` has no selector or condition binding | A bit that is a field in one variant and must be zero in another cannot be enforced by the fixed-region declaration alone |
| SE-06 | Partial-bit external delegation | Delegation is attached at value / field boundary; there is no explicit bit-slice ownership contract for an externally defined subfield sharing a larger NAS octet | Some mixed local/external bit regions cannot be expressed precisely |
| SE-07 | External procedure-state predicates | Complex external procedure predicates are abstracted as semantic `CONTEXT_FLAG` values; the schema does not verify caller procedure state | These predicates remain semantic inputs and cannot be established by the structural Codec alone |

The source audit groups “remaining octets” and `length > N` as two missing operands in the same length-expression family. They should still be tested separately because an enclosing-end boundary and a numeric comparison have different runtime semantics. The `NasLengthIndicator` enum only names 1- and 2-octet indicators; the documented ECS 3-octet case is represented through `bit_width: 24` and length-derivation metadata, so it is a caveat rather than a separate unexpressed gap.

### 4.1 Known fail-closed rules

The current full-schema documentation identifies three INCOMPLETE rules:

1. `R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT`: the packet-filter list boundary cannot be derived for multiple entries because the format supplies neither a count nor a per-entry length.
2. `R-DELEGATED-UNKNOWN-PACKET-FILTER-COMPONENT`: unknown packet-filter component framing is intentionally not guessed.
3. `R-5GMM-SOR-GAD-SHAPE-DESCRIPTION`: the external shape-description width is not derivable from the NAS descriptor.

These are not all the same kind of gap. The first is a missing boundary fact in the source format; the second is a deliberate forward-compatibility boundary; the third depends on an external specification structure. A contract extension must not pretend that a new generic operand can resolve an inherently ambiguous wire boundary.

### 4.2 Traceability to concrete NAS occurrences

The source-audit gaps have concrete examples in the current schema. These references identify the affected structures; they do not authorize a contract extension by themselves.

| Gap | Concrete NAS occurrence | What is currently recorded | Missing machine-enforced fact |
|---|---|---|---|
| SE-01 — biased count | `PartialTrackingAreaIdentityList.number_of_elements` (TS 24.501 9.11.3.9) and `ExtendedRejectedNssaiPartialList.number_of_elements` (9.11.3.75) | Notes state that encoded values 0..15 represent 1..16 elements, and 0..7 represent 1..8 elements respectively; both are `n−1` mappings | A COUNT rule cannot express the decode/encode bias and the special out-of-range receive handling |
| SE-02 / SE-03 — length expressions | Length-bounded lists and nested blocks that terminate at the enclosing boundary or depend on sibling presence | Layouts can use `CONTAINER_END`, and delegated payloads can record `ENCLOSING_REMAINING`; `NasLengthMeasure` itself has only following-octets, named-field and constant measures | There is no general remaining-octets measure or typed numeric predicate such as `length > N`; the existing boundary forms are specific layout/delegation constructs, not general length expressions |
| SE-04 — list cardinality | `AlternativeNssai.entries` (9.11.3.97), `CipheringKeyData.ciphering_data_sets` (9.11.3.18C), `SnssaiLocationValidityInformation.entries` (9.11.3.100), `SnssaiTimeValidityInformation.entries` (9.11.3.101), and `RtpPayloadInformationList.rtp_payload_information` (9.11.4.39) | Notes state limits of 8, 16, 16, 16 and 1 entries respectively | A list-level maximum independent of a count field is not expressible as an enforced rule |
| SE-05 — variant-dependent fixed bits | `SorTransparentContainer.ap` (9.11.3.51) and `UeParametersUpdateTransparentContainer.reg` (9.11.3.53A) | The fields are present for data type 0; their respective header bits are spare and must be zero for data type 1 | Fixed-bit regions have no selector/condition binding, so a bit cannot be declared fixed-zero only in the variant where no field owns it |
| SE-06 — partial-bit delegation | `SorSnpnIdentity.nid_assignment_mode` (9.11.3.51) | The four-bit field and its octet position are modelled; its codepoints are defined by TS 23.003 | The contract has no explicit bit-slice ownership/delegation record for a sub-octet field whose value coding is owned externally |
| SE-07 — procedure-state predicates | Registry conditions using `CONTEXT_FLAG` operands | The condition and normative reference are retained as `SEMANTIC_ONLY` | The structural Codec cannot prove caller procedure state; this belongs to a separate procedure-validation layer if one is ever required |

Source anchors: [TAI list](https://github.com/odango-chan/ca-schemas/blob/main/packages/ca/protocol/nas/v1/nas_5gmm_ies.proto#L2487-L2558), [extended rejected NSSAI](https://github.com/odango-chan/ca-schemas/blob/main/packages/ca/protocol/nas/v1/nas_5gmm_ies.proto#L10634-L10745), [Alternative NSSAI](https://github.com/odango-chan/ca-schemas/blob/main/packages/ca/protocol/nas/v1/nas_5gmm_ies.proto#L12851-L12930), [ciphering data](https://github.com/odango-chan/ca-schemas/blob/main/packages/ca/protocol/nas/v1/nas_5gmm_ies.proto#L3900-L3950), [S-NSSAI location validity](https://github.com/odango-chan/ca-schemas/blob/main/packages/ca/protocol/nas/v1/nas_5gmm_ies.proto#L13147-L13190), [S-NSSAI time validity](https://github.com/odango-chan/ca-schemas/blob/main/packages/ca/protocol/nas/v1/nas_5gmm_ies.proto#L13357-L13420), [RTP payload list](https://github.com/odango-chan/ca-schemas/blob/main/packages/ca/protocol/nas/v1/nas_5gsm_ies.proto#L6998-L7025), [SOR header and SNPN identity](https://github.com/odango-chan/ca-schemas/blob/main/packages/ca/protocol/nas/v1/nas_5gmm_ies.proto#L7494-L7550), [UPU header](https://github.com/odango-chan/ca-schemas/blob/main/packages/ca/protocol/nas/v1/nas_5gmm_ies.proto#L8997-L9060).

### 4.3 Semantic-only is not a wire-layout failure

Registry v8 explicitly separates protocol applicability conditions from structural wire constraints. The 258 SEMANTIC_ONLY rules retain conditions for higher-level procedure validation; the base structural Codec does not evaluate caller procedure state.

This separation is correct in principle. It must be preserved when classifying future rules:
- if a predicate decides whether an IE has a wire boundary, discriminator, or field layout, it belongs to the structural contract;
- if it only decides whether a self-delimiting optional IE should be included by a procedure, it can remain semantic-only;
- a structural decoder must preserve actual IE presence and must not fabricate missing capability values to satisfy an encode-side procedure condition.

PR #51 is a pending example of this distinction, not yet part of main.

## 5. Important verification distinction

The existing spec verifier reports 10,017 PASS and 73 explained SKIP against a hash-pinned external DOCX in a local authoring environment. The 73 SKIPs are not passes; they are cases the verifier cannot mechanically compare as flat bit grids.

The DOCX-backed tests are not provisioned in normal CI. Therefore:
- the recorded local result is useful evidence, but not an automatically repeated CI gate;
- a zero-Failure report does not establish that all bit-grid semantics were compared;
- structural inventory completeness does not establish runtime correctness;
- a Descriptor Load PASS does not establish Decode/Encode correctness;
- a Lean theorem about an abstract field model does not establish that the Go implementation refines that model.

The audit must keep these evidence levels separate.

## 6. Descriptor-derived machine-checkable inventory

The first deterministic inventory generator is implemented in `scripts/nas_constraint_inventory.py`. CI builds the JSON projection directly from the committed FileDescriptorSet and uploads it as the `nas-schema-constraint-inventory` artifact. The generator checks its rule count against the descriptor identity record and is deterministic under a generate-then-check pass.

**Inventory baseline (schema 2.4.0 / registry v8 / descriptor SHA-256 `858133e3424b15f7c960ac5d61537eb7a8ef481bc780382d722b6cc6ed532cca`):**

| Inventory item | Count | Denominator / meaning |
|---|---:|---|
| NAS message definitions | 58 | 37 5GMM + 20 5GSM + 1 security-protected wrapper |
| IE definitions | 177 | Message-level `nas_ie` metadata |
| IE occurrences | 427 | 365 IEI-bearing + 62 mandatory imperative occurrences |
| Message content rows | 669 | 196 header + 46 spare half-octet + 427 IE occurrences |
| Fields carrying NAS metadata | 1,930 | Across all eight NAS ProtoBuf files, including nested IE structures |
| Fixed-bit regions | 250 | Message-level `nas_wire.fixed_bit_regions` |
| Registry rules | 833 | Embedded `NasRuleDefinition` entries |
| Field constraint records | 6,008 | Grouped typed facts; excludes provenance-only notes / references |

Field constraint record status is deliberately conservative:

| Status | Count | Meaning |
|---|---:|---|
| `TYPED_DESCRIPTOR_FACT_RUNTIME_NOT_VERIFIED` | 5,626 | A typed descriptor fact exists; runtime execution is not inferred |
| `SEMANTIC_ONLY` | 258 | The referenced rule is classified as procedure/context semantics |
| `DELEGATED_RULE_REFERENCE` | 121 | A delegated rule is referenced; this is not a claim of local payload decoding |
| `INCOMPLETE_FAIL_CLOSED` | 3 | An incomplete rule is retained and must not be guessed |

The inventory contains stable field/group IDs, exact descriptor paths, the metadata fields that express each fact, relevant source rule IDs, normative clause/table references, and the corresponding engine operation category. Rule readiness is copied from the descriptor; it is not upgraded based on this inventory or on a successful CI run.

The inventory is a DescriptorSet projection, not a second protocol model. Candidate contract gaps from §4 remain a separate review classification: absence of a descriptor construct must be supported by the source-spec audit, not inferred merely because a field has no rule reference. The JSON is produced as a CI artifact rather than checked in as a duplicate schema source.

## 7. Recommended remediation sequence

### Phase A — audit and classify (no contract changes)

1. **Completed:** generate the descriptor-derived inventory for all 58 messages and 177 IE definitions.
2. **Completed:** extract field-level numeric ranges, octet bounds, fixed-bit regions, repetition and discriminator sources.
3. **Completed:** reconcile the inventory against 669 message-content rows and 427 IE occurrences with explicit denominators.
4. **Completed (first pass):** classify 6,008 field constraint records without promoting descriptor presence into runtime-execution claims.
5. **Next:** reconcile every source-audit gap against its target message / field and attach normative evidence; do not infer missing semantics from descriptor absence alone.

### Phase B — decide contract extensions

Only after Phase A is complete, decide whether each gap warrants a new typed option:
- count transform (bias / mapping) for SE-01 and SE-07;
- explicit enclosing-boundary / consume-remaining semantics for SE-02;
- narrowly typed length predicates for SE-03, rather than embedding a general-purpose expression language;
- list cardinality independent of count-source metadata for SE-04;
- selector-bound fixed-bit regions for SE-05;
- explicit bit-slice delegation ownership for SE-06.

Each proposed extension needs a concrete normative example, a minimal descriptor representation, validation rules, engine behavior, and a compatibility / registry-version decision. Do not add generic operators without at least one real NAS requirement and test vector.

### Phase C — prove the accepted contract fragment

1. Define the Lean semantic model from the accepted public contract vocabulary.
2. Prove descriptor well-formedness implies bit ownership, bounds, and non-overlap for each fixed segment.
3. Prove field and segment encode/decode round trips, including shared-buffer composition and preservation of neighboring fields.
4. Prove ordered Element Layout composition for nested, repeated, oneof, length-delimited and conditional blocks.
5. Establish a source-level refinement relation between the Go interpreter and the Lean functions.
6. Keep source/spec conformance, semantic interpretation, runtime refinement and end-to-end codec correctness as separate theorem groups.

The existing [nas-codec PR #30 Phase 0](https://github.com/odango-chan/nas-codec/pull/30) is a useful Placement proof foundation, but it does not yet cover shared-buffer composition, the sequential layout interpreter or Go-source refinement.

## 8. Acceptance criteria for the audit phase

- Every declared message, IE, occurrence, field-level wire constraint and registry rule is accounted for with an explicit denominator.
- No constraint is silently inferred from a field name, comment, summary or note.
- Every non-executable constraint has a reason and a fail-closed / semantic-only / delegation classification.
- The three existing INCOMPLETE rules remain explicit unless new normative evidence resolves them.
- PR #51 and #52 deltas are separately recorded until merged.
- No public contract, generated Descriptor, runtime API or codec behavior is changed in the audit-only phase.
- The report clearly distinguishes historical local DOCX evidence, CI evidence, static schema inspection, Lean theorem evidence and Go runtime evidence.

## 9. Sources

- [ca-schemas main baseline](https://github.com/odango-chan/ca-schemas/tree/main)
- [Public NAS custom-options contract](https://github.com/odango-chan/ca-schemas/blob/main/contracts/nascodec/v1/nas_options.proto)
- [Embedded NAS rule registry](https://github.com/odango-chan/ca-schemas/blob/main/packages/ca/protocol/nas/v1/nas_rules.proto)
- [Full-schema audit and documented contract limits](https://github.com/odango-chan/ca-schemas/blob/main/packages/ca/protocol/nas/v1/docs/full-schema-20261215.md)
- [Coverage projection](https://github.com/odango-chan/ca-schemas/blob/main/packages/ca/protocol/nas/v1/evidence/coverage-full.json)
- [Schema rule validator](https://github.com/odango-chan/ca-schemas/blob/main/scripts/validate_nas_rules.py)
- [Descriptor-derived constraint inventory generator](https://github.com/odango-chan/ca-schemas/blob/docs/nas-schema-expressiveness-audit-20261225/scripts/nas_constraint_inventory.py)
- [nas-codec Lean Placement Phase 0](https://github.com/odango-chan/nas-codec/pull/30)
