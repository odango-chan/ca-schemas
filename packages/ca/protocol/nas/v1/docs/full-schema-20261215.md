# Full 5GS NAS schema round (2026-12-15) — structural completion, trust and gaps

Branch `feat/nas-full-schema-20261215`, continuing PR #39/#40/#41 (`8972b90`).
Authoritative model: the `.proto` sources under
`packages/ca/protocol/nas/v1/`; the public custom-options contract is vendored
at repo-root `contracts/nascodec/v1/nas_options.proto` (nas-codec commit
`1ad5f90`, sha256 `f4a6ba89…79c9`). Schema `2.2.0`, rule registry v5 (833
rules). `rights_status` remains `review-required`; the specification document,
its tables and extracts are not committed — only factual metadata and
CA-authored structure.

At this head a word-n-gram scan for 18+ word runs against the TS 24.501 V19.6.2
text reports **0 hits** (the previous baseline hits were reworded in this
round). That scan is a hygiene check, not a rights approval; the rights
position and the historical exposure remain as recorded in
[docs/nas-rights-risk.md](../../../../../../docs/nas-rights-risk.md).

## 1. Specification denominator (from the spec, not from the schema)

- 3GPP TS 24.501 **V19.6.2**, official archive `24501-j62.zip` sha256
  `ac94ed96…7d9d`, inner `24501-j62.docx` sha256
  `b21fa8f20e939067a338f85c9375179d5f6cd1c9368c395232c5e8bcae819eaa`
  (2026-03-23). The OpenAMSM chapters 8–9 snapshot
  (`c9529ab7…ebcbcc`) remains a separate, earlier provenance artefact for the
  0xC9 comparison.
- Inventory from the complete official DOCX: **58 message content tables** =
  37 5GMM messages (8.2.x, type codes 0x41–0x6D) + the security-protected
  wrapper (8.2.28, no type code) + 20 5GSM messages (8.3.x, 0xC1–0xDB).
- **669 message content rows** = **196 header rows** + **46 spare half-octet
  rows** + **427 IE occurrence rows**. The 427 occurrences split into **365
  IEI-bearing** rows and **62 mandatory imperative** rows (the latter use
  format V/LV/LV-E with an empty IEI).
- **177 non-void IE clauses** = 22 common (9.11.2) + 116 5GMM (9.11.3) + 39
  5GSM (9.11.4); 18 "Void" clauses are excluded.
- The inventory extraction artefacts are local-only (hash-pinned DOCX); only
  factual metadata and CA-authored rewrites enter the repository.
  Specification anomalies are recorded as structured `spec_conflicts` in the
  IE metadata (§5); the schema does not silently repair them.

## 2. Coverage achieved (recomputed in `evidence/coverage-full.json`)

| Dimension | Start of round 2 | This head | Notes |
|---|---|---|---|
| Message definitions | 58 | 58 (37 5GMM + 20 5GSM + 1 wrapper) | 100% |
| Content rows | 669 | 669 | 196 header + 46 spare + 427 IE occurrences |
| IE occurrences | 427 | 427 | 365 IEI-bearing + 62 mandatory imperative |
| Independent IE definitions | 177 present; 100 typed-complete, 32 externally delegated, **45 `raw_value` partial** | **177 structurally complete**; 0 partial, 0 `raw_value`; 57 carry external delegation | 95 `bit_structured` + 41 `nested_typed` + 41 `delegated_payload` |
| Rule registry | 488 rules | **833 rules** | kinds and readiness in §4 |
| 0xC9-reachable rules | 101 | **108** | 16 of the 17 legacy occurrence rules retained |
| Enum definitions | codepoint tables mostly numeric / partial | **98 enums**, 50 with explicit reserved ranges | 33 audited field conversions; numeric/bool fields justified |
| Structured spec conflicts | 4 existing records | **22 records** (the required 11 are present) | §5 |
| Full-schema verifier | PASS=5876 FAIL=0 SKIP=35 PARTIAL=45 | **PASS=10017 FAIL=0 SKIP=73 PARTIAL=0** | DOCX-backed, local-only (§7) |
| Rights verbatim scan | 4 short baseline hits | **0 hits** | not a rights approval |

The 177 IE structure totals are independent axes: a structured IE may still
delegate the value domain of one field to its owning specification
(`external_delegation`), and a delegated IE still has a typed outer NAS
structure unless its whole value is opaque. Per-IE details are in
`evidence/coverage-full.json` under `information_elements`.

## 3. The 45 previously partial IEs are closed

Each row below was a raw octet value at the start of the round. All 45 now have
a typed wire structure, metadata, structured rules and (where required)
delegation or conflict records. Group labels are the authoring workstreams.

| Group | Clause | IE | Structure kind |
|---|---|---|---|
| A | 9.11.3.4 | 5GS mobile identity | bit_structured |
| A | 9.11.3.9 | 5GS tracking area identity list | nested_typed |
| A | 9.11.3.18A | CAG information list | nested_typed |
| A | 9.11.3.18B | CIoT small data container | bit_structured |
| A | 9.11.3.18C | Ciphering key data | nested_typed |
| A | 9.11.3.29 | LADN indication | nested_typed |
| A | 9.11.3.30 | LADN information | nested_typed |
| A | 9.11.3.31B | Mapped NSSAI | nested_typed |
| A | 9.11.3.37 | NSSAI | nested_typed |
| B | 9.11.3.38 | Operator-defined access category definitions | nested_typed |
| B | 9.11.3.39 | Payload container | nested_typed |
| B | 9.11.3.43 | PDU session reactivation result error cause | nested_typed |
| B | 9.11.3.46 | Rejected NSSAI | nested_typed |
| B | 9.11.3.49 | Service area list | nested_typed |
| B | 9.11.3.51 | SOR transparent container | bit_structured |
| B | 9.11.3.53A | UE parameters update transparent container | bit_structured |
| B | 9.11.3.75 | Extended rejected NSSAI | nested_typed |
| B | 9.11.3.77 | Paging restriction | bit_structured |
| B | 9.11.3.80 | PEIPS assistance information | nested_typed |
| C | 9.11.3.82 | NSSRG information | nested_typed |
| C | 9.11.3.83 | List of PLMNs to be used in disaster condition | nested_typed |
| C | 9.11.3.86 | Extended CAG information list | nested_typed |
| C | 9.11.3.87 | NSAG information | nested_typed |
| C | 9.11.3.89 | Relay key request parameters | bit_structured |
| C | 9.11.3.90 | Relay key response parameters | bit_structured |
| C | 9.11.3.92 | SNPN list | nested_typed |
| C | 9.11.3.93 | N3IWF identifier | bit_structured |
| C | 9.11.3.94 | TNAN information | bit_structured |
| C | 9.11.3.96 | Extended LADN information | nested_typed |
| D | 9.11.3.97 | Alternative NSSAI | nested_typed |
| D | 9.11.3.98 | Type 6 IE container | nested_typed |
| D | 9.11.3.100 | S-NSSAI location validity information | nested_typed |
| D | 9.11.3.101 | S-NSSAI time validity information | nested_typed |
| D | 9.11.3.103 | Partial NSSAI | nested_typed |
| D | 9.11.3.105 | Feature authorization indication | bit_structured |
| D | 9.11.3.107 | AUN3 device security key | bit_structured |
| D | 9.11.3.108 | On-demand NSSAI | nested_typed |
| D | 9.11.3.111 | LP-WUSPS assistance information | nested_typed |
| E | 9.11.4.10 | PDU address | bit_structured |
| E | 9.11.4.29 | Remote UE context list | bit_structured |
| E | 9.11.4.31 | Received MBS container | nested_typed |
| E | 9.11.4.34 | ECS address | bit_structured |
| E | 9.11.4.36 | N3QAI | nested_typed |
| E | 9.11.4.39 | Protocol description | nested_typed |
| E | 9.11.4.40 | ECN marking for L4S indication | nested_typed |

Representative structure facts (full detail in the `.proto` and coverage
report):

- **A** — mobile identity selects its identifier variant by identity type and
  carries a SUCI SUPI-format choice plus a protection-scheme choice (IMSI BCD
  or hex output); the TAI list is a repeated partial list with a count and
  three list-type variants; CAG information is a repeated length-prefixed
  entry; the CIoT container shares octet 1 between data type and branch
  contents; ciphering key data is a repeated data set with a variable trailer;
  LADN indication/information and NSSAI/mapped-NSSAI are length-prefixed
  repeated entries.
- **B** — access-category definitions, service-area variants, rejected and
  extended-rejected NSSAI, paging restriction, PEIPS parameters, payload
  container variants, UPU and SOR containers are typed; SOR encodes its
  header bit, update/acknowledgement bodies, PLMN/access-technology lists,
  CMCI rules, SNPN information, time validity and location assistance.
- **C** — NSSRG, disaster-condition PLMN list, extended CAG, NSAG, relay key
  request/response, SNPN list, N3IWF identifier, TNAN and extended LADN are
  typed repeated/var-length structures with the bit layouts used by the
  tables and figures.
- **D** — alternative NSSAI, type-6 container, S-NSSAI location/time validity,
  partial NSSAI, feature authorization, AUN3 key and on-demand NSSAI follow the
  nested typed variants; the type-6 container exposes the mandatory/optional
  outer form and delegates unknown inner payload types.
- **E** — PDU address variants, remote UE contexts, received MBS container,
  ECS address, N3QAI, RTP/protocol description and ECN marking are typed with
  their repeated entry framing and per-field presence rules.

## 4. Rules: what is structured, what was audited, what was removed

Registry at this head: **833 rules**, `rules_registry_version` 5, schema
`2.2.0`.

| Rule kind | Count |
|---|---|
| conditional | 380 |
| element-layout | 205 |
| delegated-structure | 115 |
| length-derivation | 82 |
| count | 28 |
| placement | 10 |
| alternate-iei | 8 |
| length-width | 3 |
| consistency | 2 |

Readiness over the full registry: **458 executable**, **258
executable-with-context**, **114 delegated**, **3 incomplete**. The three
`INCOMPLETE` rules are `R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT`,
`R-DELEGATED-UNKNOWN-PACKET-FILTER-COMPONENT` (forward-compatibility boundary)
and `R-5GMM-SOR-GAD-SHAPE-DESCRIPTION` (external shape width). A strict
engine must fail closed on those payloads; they are not simplified away.

The 0xC9-reachable family has **108** rules (executable 74,
executable-with-context 16, delegated 16, incomplete 2). The lower-level audit
added 23 rules (17 delegated-structure and 6 element-layout) and corrected all
46 existing delegated-structure references; group A–E added their own rule
families (44 + 162 + 60 + 41 + 92 rules) inside their anchors.

### 4.1 The 365 O/C occurrences were re-audited

All **365 IEI-bearing optional/conditional occurrence rows** in the 58
messages (362 OPTIONAL + 3 CONDITIONAL after the 0xC9 decoder-only unknown-IE
collection is excluded) were reclassified against TS 24.501 V19.6.2:

- **77 plain optional** — the clause gives only a permission/purpose statement,
  or the inclusion decision belongs to the sender; their former caller-context
  condition rules were removed and the `condition_rule_id` / `condition_spec_ref`
  metadata dropped (154 metadata lines removed).
- **30 field-decidable** — the presence predicate can be evaluated from other
  fields of the same message (cause/type/presence derived).
- **24 mixed** — a conjunction/disjunction of message-field predicates and
  genuinely external procedure state.
- **234 external-context** — the inclusion predicate is independent caller
  state not carried in the message; one semantic `CONTEXT_FLAG` per external
  fact (256 distinct context keys, shared where the same fact governs several
  occurrences).

Of the 365 prior occurrence rules, **288 were retained** (same IDs; condition
payload/scope/summary/readiness updated where needed) and **77 were removed**;
none was added. Scope moved from 365 ENCODE to 113 BOTH + 175 ENCODE (the 77
plain optional rows have no rule). `BOTH` is used where the clause states a
presence requirement whose violation is a protocol error; `ENCODE` is used for
sender obligations or decisions. The retained rules include 16 of the 17
legacy 0xC9 occurrence rules: `R-MODREQ-5GSM-CAUSE` was removed because
8.3.7.3 is a purpose statement with no independently evaluable predicate. The
remaining 92 conditional rules beyond the 288 occurrence rules are
field/substructure presence conditions inside IE helpers.

The full per-row audit is local-only in
`_nas-proto-work/round2/condition-audit.json`; its summary counts are
recomputed here, and the schema/registry are the committed artefacts.

### 4.2 Lower-level rule audit (layout, length, count, placement, delegation)

The existing complete/common/0xC9 IEs and message structures were audited for
LENGTH_WIDTH, LENGTH_DERIVATION, COUNT, ELEMENT_LAYOUT, PLACEMENT, CONSISTENCY,
ALTERNATE_IEI and DELEGATED_STRUCTURE facts. Results:

- **Added 23 rules**: 17 DELEGATED_STRUCTURE rules for EAP, EPS NAS message
  container, NAS message container, ABBA, UE radio capability ID, SM PDU DN
  request container, ATSSS container, DNN, additional information, S-NSSAI
  SST/SD, registration wait range, PLMN identity, UE DS-TT residence time,
  VLAN tag ID, IPHC max CID and PDU session identity 2; 6 ELEMENT_LAYOUT rules
  for IPv4/IPv6/IPv4v6/Ethernet connection information, packet filter
  identifiers and non-3GPP device information.
- **Corrected 46 delegated rules**: exact clause/table references and version
  statements; TS 24.008 V19.5.0, TS 24.007 V19.5.0 and TS 23.003 V19.8.0 are
  pinned where a hash-verified local document exists; TS 24.301, 24.502,
  24.526, 24.539, 24.193, 33.501, 23.501, 36.323, LCS application, ITU-T
  E.212 Annex A and other group-added delegations (24.554, 23.032, 33.503,
  38.413, 33.246, 26.522) state that TS 24.501 does not pin an exact version
  rather than inventing one.
- **No rule was removed or simplified** in the groups or the layout audit, and
  no LENGTH_WIDTH/COUNT/PLACEMENT/CONSISTENCY gap was fabricated. Known
  contract limits are listed in §8.

## 5. Structured specification conflicts

There are **22 `NasSpecConflict` records** in the IE metadata. Each carries
the clause and table assertions, a schema resolution, a validator treatment and
(where applicable) the rule IDs that implement the resolution. The 11 required
by the round-2 acceptance are present exactly once on the correct clause; the
other 11 record additional inconsistencies found while modelling the 45 IEs.
No record is silently normalised into an enforced rule.

| # | Conflict ID | IE (clause) | Anomaly / resolution | Treatment |
|---|---|---|---|---|
| 1 | `C-9.11.2.2-EAP-MESSAGE-MAX-LENGTH` * | EAP message (9.11.2.2) | TLV-E value 4..1500 vs the 8.2.37 LV-E row value 5..1501; the union 4..1501 is retained for traceability | pending review |
| 2 | `C-8.2.37-EAP-MESSAGE-LV-E-ROW` * | EAP message (9.11.2.2) | 8.2.37 marks the mandatory EAP row LV-E rather than TLV-E, implying a 1501-octet value maximum; occurrence retained, not enforced unconditionally | pending review |
| 3 | `C-9.11.3.18C-CIPHERING-KEY-DATA-MAX-LENGTH` * | Ciphering key data (9.11.3.18C) | clause maximum 2675 vs open TLV-E occurrence; occurrence bounds kept | pending review |
| 4 | `C-9.11.3.18C-CIPHERING-KEY-DATA-MIN-LENGTH` | Ciphering key data (9.11.3.18C) | minimum 34 from clause/table vs a 33-octet data set allowed by the figure/NOTE | pending review |
| 5 | `C-9.11.3.31B-MAPPED-NSSAI-MIN-LENGTH` * | Mapped NSSAI (9.11.3.31B) | clause says total 4..42 octets while the 8.2.6.1.1 occurrence row is TLV 3-42 (minimum total 3); occurrence table bounds 1..40 are kept | pending review |
| 6 | `C-9.11.3.97-ALTERNATIVE-NSSAI-MIN-LENGTH` | Alternative NSSAI (9.11.3.97) | clause minimum 2 vs a one-or-more-entry list; empty list allowed by the clause minimum and bounded by layout rules | pending review |
| 7 | `C-9.11.3.101-SNSSAI-OCTET-REFERENCE` | S-NSSAI time validity information (9.11.3.101) | table places S-NSSAI at octets 6..e; figure shows a 1-octet entry length and S-NSSAI at octet 4; schema follows the figure | schema follows figure |
| 8 | `C-9.11.3.86-TIME-VALIDITY-EXTENT` | Extended CAG information list (9.11.3.86) | one figure draws 16 octets, the other a count plus 16-octet periods (17 octets for one period); schema models count + periods | schema follows count+periods |
| 9 | `C-9.11.3.89-RELAY-KEY-REQUEST-FORMAT` * | Relay key request parameters (9.11.3.89) | clause says type 6 and no length; 8.2.34.1 gives LV 22..65537; schema keeps LV and value bounds 21..65536 | pending review |
| 10 | `C-9.11.3.90-KEY-KNR-PROSE-OCTETS` | Relay key response parameters (9.11.3.90) | table says octets 5..35; figure/table's 256-bit width places the key at octets 4..35; schema follows figure/width | schema follows figure |
| 11 | `C-9.11.3.18A-CAG-ONLY-OCTET-SPARE-BIT-2` | CAG information list (9.11.3.18A) | NOTE 3 allows bit 2 set in a USIM while the figure labels it spare; schema preserves bit 2 as an accepted spare-bit field | pending review |
| 12 | `C-9.11.3.18B-DDX-PDU-SESSION-IDENTITY-BIT-RANGES` | CIoT small data container (9.11.3.18B) | table headings give a 4-bit PDU session identity and 2-bit DDX; figure/rows give 3+2+3; schema follows the figure | schema follows figure |
| 13 | `C-9.11.3.30-LADN-INFORMATION-EMPTY-VALUE` | LADN information (9.11.3.30) | clause permits 0 LADNs; table says one or several; schema allows an empty value | pending review |
| 14 | `C-9.11.3.51-SOR-GAD-SHAPE-DESCRIPTION-BOUNDARY` | SOR transparent container (9.11.3.51) | geographical shape-description end depends on the external TS 23.032 shape table; schema fixes the start and marks the rule INCOMPLETE | pending review |
| 15 | `C-ECS-ADDRESS-TYPE-NIBBLE-ORDER` | ECS address (9.11.4.34) | table gives type in bits 4..1 and validity type in 8..5; figure draws the opposite nibble order; schema follows the explicit table bit positions | pending review |
| 16 | `C-REMOTE-UE-CONTEXT-PROTOCOL-SPARE-BITS` | Remote UE context list (9.11.4.29) | table prose calls bits 4..8 spare; figure/indicator rows put UPRI4I/TPRI4I in bits 5/4; schema follows the figure/rows | pending review |
| 17 | `C-NON-3GPP-DELAY-BUDGET-MIN-LENGTH` * | Non-3GPP delay budget (9.11.4.37) | clause minimum total 8 octets vs table/figure 6 (value 3); schema follows the figure/table | pending review |
| 18 | `C-NON-3GPP-DELAY-BUDGET-PF-LIST-BOUNDARY` * | Non-3GPP delay budget (9.11.4.37) | packet filter list has no count/per-entry length; end is not derivable for more than one element; rule stays INCOMPLETE | pending review |
| 19 | `C-8.3.2-AUTHORIZED-QOS-RULES-LV-E-MAX` * | Requested QoS rules (9.11.4.13) | 8.3.2 row LV-E 6..65538 implies value 4..65536, one above the 2-octet length limit; occurrence keeps 4..65536, IE 4..65535 | pending review |
| 20 | `C-9.11.4.13-QOS-RULES-MAX-LENGTH` * | Requested QoS rules (9.11.4.13) | clause maximum 65538 total vs 65535 encodable value; same occurrence/IE split as #19 | pending review |
| 21 | `C-8.3.17-SERVICE-LEVEL-AA-CONTAINER-LV-E-MAX` * | Service-level-AA container (9.11.2.10) | 8.3.17 row LV-E 5..65538 implies value 3..65536; occurrence keeps table bounds, IE 1..65535 | pending review |
| 22 | `C-8.3.18-SERVICE-LEVEL-AA-CONTAINER-LV-E-MAX` * | Service-level-AA container (9.11.2.10) | 8.3.18 row same anomaly; occurrence keeps table bounds, IE 1..65535 | pending review |

`*` = one of the 11 required records. "pending review" is
`DO_NOT_ENFORCE_PENDING_REVIEW`; "schema follows figure/table" records use
`SCHEMA_FOLLOWS_TABLE` where the table/figure determines the implemented
structure. None of the pending records is an enforced rejection bound; an owner
must review them before a strict validator treats them as normative.

## 6. External delegation and provenance

- **57 of the 177 IEs** carry external delegation (a field or the whole value
  is owned by another specification); **120** do not. The registry has **115
  delegated-structure rules**. Delegation boundaries are explicit: fixed
  octets, one/two-octet length-delimited, or enclosing-remaining octets; the
  outer NAS framing always stays in TS 24.501. Group rules add exact
  delegation records for EAP, NAI/PRUK, TMGI/MCC-MNC, PDU address, N3QAI,
  MBS/remote UE, ciphering validity time and similar cases.
- **Version policy.** TS 24.501 V19.6.2 cites external documents
  non-specifically. Where a hash-verified local copy was available this round,
  the rule pins TS 24.008 V19.5.0, TS 24.007 V19.5.0 and TS 23.003 V19.8.0;
  RFC/IEEE citations use the document/section identifiers where the source
  supplies them. Where no version is established, the rule records that fact
  instead of inventing one. **Exact-version gaps remain** for TS 24.301,
  24.502, 24.526, 24.539, 24.193, 33.501, 23.501, 36.323, the LCS
  application, ITU-T E.212 Annex A and the group-specific TS 24.554, 23.032,
  33.503, 38.413, 33.246, 26.522 and IEEE 802.11 references. Pinning every
  external specification to a version or invariant source ID is a remaining
  Contract/Schema work item, not a claim made here.
- Every message and IE carries clause/table provenance; the inventory
  denominator and the DOCX hashes are recorded above.

## 7. Verification performed at this head

Local commands (specvenv Python, pinned `protoc` 37.0, official full DOCX):

```text
python scripts/generate_nas_proto.py --protoc <protoc-37.0>        # OK
python scripts/generate_nas_proto.py --protoc <protoc-37.0> --check # OK
python scripts/validate_nas_rules.py --write-coverage               # OK
python scripts/validate_nas_rules.py --check-coverage               # 108/833 reachable; known incomplete R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT
python scripts/nas_coverage_report.py --check                       # OK
python scripts/verify_nas_full_schema.py --docx <24501-j62.docx>    # PASS=10017 FAIL=0 SKIP=73 PARTIAL=0
python -m unittest tests.test_nas_proto_schema tests.test_nas_rule_readiness \
  tests.test_nas_spec_fixture tests.test_nas_full_schema_spec        # 178 tests, OK, 0 skipped with DOCX+snapshot+NAS_PROTOC
```

- **Descriptor**: `evidence/nas_schema.descriptor.pb`, 1,237,115 bytes,
  sha256 `6d965cb63a6ca289595fd124e7a8e3f0dda45fc00dd3b28ff831c44e6fa836f1`
  (after the final text/notes changes; the identity side-car is regenerated
  with it). Schema 2.2.0, registry v5, 833 rules.
- **Verifier**: 10,017 PASS, 0 FAIL, 73 SKIP, 0 PARTIAL. `PARTIAL` was the
  round-1 raw-value marker; it is zero. `SKIP` is not a pass: the 73 skipped
  comparisons are all bit-grid comparisons where the figure is not a flat
  mechanically comparable grid (41 nested/typed, 16 mixed/delegated, 8 merged
  bit-column, 6 single-value, 1 variable-octet, 1 last-octet bound). The bounds comparisons are
  now all verified: where the clause has prose the prose bound is compared;
  where it does not and the IE occurs in a message the occurrence union is
  compared; for the one type 6 IE with neither a prose maximum nor an
  occurrence (9.11.3.53A, corrected to the 65535 type 6 cap) the protocol cap
  is checked. Per-row checks also verify that the field's IE message clause
  equals the row's Reference clause (427/427). Every SKIP has a documented
  reason; the verifier fails if a new unexplained SKIP reason appears.
- **Tests**: 178 tests pass locally with the official DOCX, the 0xC9 snapshot
  and `NAS_PROTOC` provisioned (0 skipped). CI run **49541099510** on commit
  `07bb4b5` passed both jobs; CI sets `NAS_PROTOC` and runs 178 tests with the
  3 DOCX-gated tests skipped (`registry` job: 277 tests, 13 skips). The DOCX-gated tests are local-only and are
  **not** a CI result. The PR remains Draft.
- **Rights hygiene**: the 18-word verbatim scan reports 0 hits. The
  `rights_status` remains `review-required`; no licence, release or tag is
  implied.
- **Codec**: see §8.4. The full DescriptorSet still does not load in the pinned
  nas-codec build; the current probe records 108-rule and 100-rule 0xC9 subset
  Load PASS results and the recorded vectors. This round did not change
  nas-codec, did not trim the schema for codec success, and did not verify any
  message family other than 0xC9.

## 8. Remaining gaps and non-claims

### 8.1 INCOMPLETE rules (fail closed)

1. `R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT` — the packet-filter list end is not
   derivable when more than one element is present; recorded as
   `C-NON-3GPP-DELAY-BUDGET-PF-LIST-BOUNDARY`.
2. `R-DELEGATED-UNKNOWN-PACKET-FILTER-COMPONENT` — unknown packet-filter
   components are intentionally preserved/delegated; the rule is a
   forward-compatibility boundary, not an omission.
3. `R-5GMM-SOR-GAD-SHAPE-DESCRIPTION` — the external shape-description width
   is not derivable from the NAS descriptor; recorded as
   `C-9.11.3.51-SOR-GAD-SHAPE-DESCRIPTION-BOUNDARY`.

### 8.2 Contract limits (facts that cannot be expressed as enforced rules)

- No count vocabulary for explicit `n−1` counts (e.g. TAI-list partial element
  counts, extended-rejected-NSSAI partial counts); the field note states the
  bias and the out-of-range handling, but no COUNT rule can encode it.
- No `"remaining octets"` operand and no `length > N` operand; several
  length-bounded lists rely on container-end termination or sibling presence.
- `NasLengthIndicator` supports 1- and 2-octet lengths only; the ECS 3-octet
  lengths are carried by `bit_width: 24` + length-derivation rules.
- No expression for a "max 1 entry" list (e.g. the RTP payload information
  NOTE) or for bit-level partial-field delegation (e.g. the 4-bit NID
  assignment mode in SOR).
- Fixed-bit regions are unconditional. A header bit that is spare only for one
  variant cannot be declared as a conditional fixed zero: SOR header bit 5 is
  an `AP` flag for steering (data type 0) but spare for acknowledgement (data
  type 1), and UPU header bit 3 is `REG` for data type 0 but spare for data
  type 1. The wire coordinates are complete, but a strict validator must also
  require those bits to be zero in the variant where no field covers them.
- Layout steps have no maximum-entry-count operand and a count rule cannot bind
  a list that has no count source or an `n−1`-biased count. Limits such as the
  Alternative NSSAI "at most 8" rule, the TAI-list 16-element maximum, the
  ciphering-data 16-set maximum and the S-NSSAI location/time validity entry
  maxima are therefore recorded in notes/layout summaries, not enforced by a
  count rule. `NasCountRule.max_count` exists, but only for lists whose count
  source can be expressed.
- Complex external procedure predicates are abstracted as semantic
  `CONTEXT_FLAG`s; the schema cannot verify procedure state.
- Under-specified points are recorded in notes/rules rather than invented:
  remote-UE context length convention, ECS EAMI/ESPILI indicator presence,
  SOR/UPU ambiguous subfields, HPLMN/PRUK conditions, packet-filter NOTE
  constraints and similar items.

### 8.3 External version gaps

See §6. The structural boundary is complete; pinning every external
specification version (or invariant source ID) is not. This is a Schema/Contract
gap, not a reason to weaken the structure.

### 8.4 Codec gap (unchanged engine, current probe results)

The pinned nas-codec build (`1ad5f90`) still cannot load the full DescriptorSet.
`Load` with default options fails `UNSUPPORTED_REGISTRY_VERSION` (the engine
accepts registry version 1 while this schema uses 5). With
`SupportedRegistryVersions:[5]` it fails `INVALID_DESCRIPTOR` at the first
mandatory non-IEI LV/LV-E field. The engine iterates files through
`protoregistry.Files.RangeFiles`, so the first reported field varies between
runs; observed messages include `AuthenticationRequest.abba` (format LV) and
`PduSessionEstablishmentAccept.authorized_qos_rules` (format LV-E). The error
code and capability class are stable; the particular first field is not. The
evidence records the observed message for its run and a repeat-run observation.
These are Engine/Contract capability gaps, not schema defects; the full
descriptor is preserved rather than trimmed.

The current probe (2026-12-16, `evidence/codec-probe.json` evidence version 5)
ran after the controlled build and engine preflight verified the embedded pin,
the build-time commit and the runtime HEAD as the same pinned commit, a clean
engine worktree, module replace path `../nas-codec-pinned` and Go 1.26.6. The
controlled build sets `GOENV=off`, rejects a non-empty inherited `GOFLAGS`
fail-closed and retains `GOWORK=off`; EP-09 records the overlay-rejection and
persisted-`GOENV` isolation checks, and the PowerShell/Go remote-normalization
parity check passes. The 0xC9 108-rule subset (all 108 reachable rules
retained) and the filtered 100-rule subset (8 unsupported/incomplete rules
removed) both load PASS under the registry-5 override. The seven recorded
vectors cover three positive 0xC9
decode/encode/round-trip cases, two negative cases (`UNKNOWN_IEI`,
`UNKNOWN_EPD`), and two INCOMPLETE-rule cases. The new vector
`2e0501c9730003000001` has valid outer lengths and PFPI=1 but an incomplete
inner packet-filter-list boundary; the 108-rule subset rejects it with
`INCOMPLETE_RULE` for `R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT` and the filtered
100-rule subset rejects it with `UNSUPPORTED_RULE`. Neither silently succeeds.
Structured `error_offset` values come from `nascodec.Error.Offset`; the recorded
`error_location` strings are human-authored descriptions, not engine output.
A probe exit status of 0 means a report was emitted, not that codec verification
passed; automation must inspect the JSON report (see the exit-status table in
`codec-probe/README.md`). The older vector `2e0501c9730000` remains
`INCOMPLETE_RULE` on the 108 subset and `INVALID_LENGTH` on the 100 subset.

The subset probe is not full-descriptor verification. Only the 0xC9 message
family was exercised; no 5GMM message, no other 5GSM message and no
full-descriptor Decode/Encode was executed. The OpenAMSM C-oracle comparison
remains **NOT_RUN** (no independent golden vector is present in the tree). A
subset Load PASS or a recorded round-trip is not a claim of a complete NAS
codec, a full-descriptor Load PASS, or correctness for other NAS message
families. See `docs/codec-capability-gaps.md` and `codec-probe/README.md`.

### 8.5 Rights

`rights_status` remains `review-required`. Zero verbatim hits does not approve
rights; the owner decision and historical exposure remain in
[docs/nas-rights-risk.md](../../../../../../docs/nas-rights-risk.md). No spec
document, table extract or DOCX is committed.

## 9. Bottom line

- Message and occurrence coverage: **58/58 messages, 669/669 rows, 427/427
  occurrences** recognized.
- IE structure: **177/177 complete, 0 raw_value / 0 partial**; 57 IEs carry
  explicit external delegation.
- Rules: **833 total, 108 0xC9-reachable**; the 365 occurrence conditions were
  re-audited (77 removed as plain optional, 288 retained with field-decidable/
  mixed/external semantics); 3 rules remain intentionally INCOMPLETE.
- Conflicts: **22 structured records**, including all 11 required IDs.
- Verifier: **10,017 PASS / 0 FAIL / 73 explained SKIP / 0 PARTIAL**.
- Remaining gaps are stated above: external-spec version pinning, contract
  expressiveness limits, three fail-closed rules, the Codec full-descriptor Load
  limitation (the 0xC9 108/100-rule subsets currently Load PASS, but only that
  message family was probed), and the unapproved rights position. Structural
  schema coverage is complete for TS 24.501 V19.6.2; this is **not** a claim of
  a working NAS binary codec or of rights approval.
