# Full 5GS NAS schema round (2026-12-15) — coverage, trust and gaps

Branch `feat/nas-full-schema-20261215`, continuing from PR #39/#40/#41
(`8972b90`). Authoritative model: the `.proto` sources under
`packages/ca/protocol/nas/v1/`; the public custom-options contract is vendored
at repo-root `contracts/nascodec/v1/nas_options.proto` (nas-codec commit
`1ad5f90`, sha256 `f4a6ba89…79c9`). Schema `2.2.0`, rule registry v5 (488
rules). `rights_status` remains `review-required`; the specification document,
its tables and extracts are not committed — only factual metadata and
CA-authored structure. A verbatim-run scan against the specification text finds
4 short pre-existing hits in earlier-round content (2 baseline 0xC9 rule
summaries, 1 baseline IE note, 1 baseline commands note); the 348 new condition
rules, the NOTEs and the new IE text are CA-authored and cite clauses instead
of quoting them. Those 4 baseline items are tracked as a rights follow-up, not
as a closed issue.

## 1. Specification denominator (from the spec, not from the schema)

- 3GPP TS 24.501 **V19.6.2**, official archive `24501-j62.zip` sha256
  `ac94ed96…7d9d`, inner `24501-j62.docx` sha256
  `b21fa8f20e939067a338f85c9375179d5f6cd1c9368c395232c5e8bcae819eaa`
  (2026-03-23). The OpenAMSM chapters 8–9 snapshot
  (`c9529ab7…ebcbcc`) is still recorded as a separate, earlier provenance
  artefact for the 0xC9 comparisons.
- Inventory built from the complete official docx: **58 message content
  tables** = 37 5GMM messages (8.2.x, type codes 0x41–0x6D) + the
  security-protected wrapper (8.2.28, no type code) + 20 5GSM messages (8.3.x,
  0xC1–0xDB); **669 IE occurrence rows**; **177 non-void IE clauses** (9.11.2
  common 22, 9.11.3 5GMM 116, 9.11.4 5GSM 39; 18 "Void" clauses excluded).
- The inventory extraction artefacts are local-only (hash-pinned DOCX); only
  factual metadata and CA-authored rewrites enter the repository. Specification
  anomalies are recorded in `message-io-report.md` (local) and summarised in
  §5; the schema does not silently repair them.

## 2. Coverage achieved (recomputed in `evidence/coverage-full.json`)

| Dimension | Spec total | Done | Coverage |
|---|---|---|---|
| 5GMM message definitions | 37 | 37 | 100% |
| 5GSM message definitions | 20 | 20 | 100% |
| Security-protected wrapper (8.2.28) | 1 | 1 | 100% |
| Message rows (IE occurrences) | 669 | 669: 365 IEI-bearing + 196 header fields + 46 spare half-octet rows + 62 mandatory imperative IEs | 100% metadata (IEI/width, format, category, presence M/O/C, length→value bounds, encoding order, IE clause, inclusion sub-clause) |
| NAS header / security header | 5GMM 3-octet header, 5GSM 4-octet header, 7-octet security header | modelled | 100% |
| Independent IE definitions | 177 | 177 present; **100 complete** (typed bit/field structure), **32 delegated**, **45 partial** (raw value) | 177/177 present, 132/177 structurally modelled (74.6%) |
| IE fields and substructures | — | 100 complete (76 new + 24 pre-existing); 45 partial | not 100% (see §4) |
| Encoding rules (structured) | — | 488 total: 101 0xC9 family (preserved) + 348 message condition rules + 7 alternate-IEI + 32 delegated-structure | condition rules cover 365 O/C occurrences; many lower-level rules (per-field length derivations, counts, layouts for the 44 partial IEs and most new IEs) are not yet modelled |
| Enum/codepoint definitions | — | message types (5GMM/5GSM), EPD, security header type, causes used as enums; most bit-field code points are `uint32`/`bool` with the spec table reference | partial |
| Spec provenance traceability | — | every message/IE carries clause/table; 23 anomalies recorded | 100% of clauses mapped |

Per family: 9.11.2 common 22 (16 complete, 6 delegated); 5GMM 116 (53 complete,
25 delegated, 38 partial); 5GSM 39 (31 complete, 7 partial, 1 delegated).
"Complete" = typed fields covering the value part (bit fields or single
variable octet string); "delegated" = value structure owned by another
specification (TS 24.008/24.301/24.502) with a registered DELEGATED rule, NAS
framing modelled; "partial" = value carried as `bytes raw_value` with the gap
recorded (see §4) and **not** counted as a complete IE definition.

The 45 partial IEs are the list/loop or nested structures that could not be
modelled bit-accurately from the figure tables in this round: 9.11.3.4, .9,
.18A, .18B, .18C, .29, .30, .31B, .37, .38, .39, .43, .46, .49, .51, .53A, .75, .77,
.80, .82, .83, .86, .87, .89, .90, .92, .93, .94, .96, .97, .98, .100, .101,
.103, .105, .107, .108, .111 and 9.11.4.10, .29, .31, .34, .36, .39, .40.

## 3. Verification evidence

- `scripts/generate_nas_proto.py --check`: generated Python/.pyi, descriptor
  set, identity and `conditional-rules.json` match the .proto sources.
- `scripts/validate_nas_rules.py --check-coverage`: 488 rules internally
  consistent; 101/101 0xC9 rules reachable; known incomplete rule unchanged.
- `scripts/nas_coverage_report.py --check`: `evidence/coverage-full.json` is a
  faithful descriptor projection.
- `tests/test_nas_proto_schema.py`, `tests/test_nas_rule_readiness.py`,
  `tests/test_nas_spec_fixture.py`: 174+ tests green (2 external-DOCX skips).
  The 0xC9 specification-bit expectations, oneof/enum/bit-field/ABI tests and
  the table-backed 0xC9 comparison are unchanged and still pass.
- Independent IE-layout cross-check: the 67 bit-structured IEs were compared
  field-by-field and spare-region-by-spare-region against a second, independent
  extraction of the same DOCX figures (per-cell width snapping); 0 mismatches.
  This independent extraction fixed merged-cell misreads from the first pass
  (e.g. 9.11.3.3 identity type 3 bits, 9.11.3.40 payload container type 4 bits,
  9.11.4.14 session-AMBR 16 bits).
- Spec-derived comparison: the existing 0xC9 table comparison (hash-pinned
  DOCX, local only) still runs, and `scripts/verify_nas_full_schema.py`
  (committed, with `tests/test_nas_full_schema_spec.py`) reads the hash-pinned
  DOCX directly with python-docx and compares all 58 message tables and 177 IE
  clauses against the descriptor. Result at this head:
  **PASS=5876, FAIL=0, SKIP=35, PARTIAL=45** (`PARTIAL` = the 45 `raw_value`
  IEs, which are not counted as structurally verified; `SKIP` = comparisons the
  DOCX does not determine, e.g. bit grids for delegated/nested IEs). The test
  is skipped when `CA_NAS_FULL_SPEC_DOCX` is unset (CI has no specification
  document); the two negative tests (unpinned DOCX rejected, report path inside
  the repository refused) always run. The older 0xC9 fixture comparison keeps
  `CA_NAS_SPEC_SOURCE_DOCX` with the chapters-8-9 snapshot; the variables are
  separate so both run in one test process.
- Independent nas-codec probe: `evidence/codec-probe.json`,
  `docs/codec-capability-gaps.md`. The full descriptor does not load on the
  pinned engine build; a deterministic 0xC9 subset loads, decodes and encodes
  three spec-derived vectors with byte-identical round trips and exchanges
  protobuf with Python. The subset is auxiliary and is not full-descriptor
  verification.

## 4. Gaps and what they are

1. **45 partial IE internal structures** (round gap, not a contract gap). The
   value part is carried as `bytes raw_value`; `(nas_ie).definition_source`
   states the gap, `evidence/coverage-full.json` lists them, and no rule
   pretends they are executable. A strict engine must fail closed for them.
2. **IE field code points** are mostly `uint32`/`bool` (bit-level) rather than
   named enums; the spec table of each field is referenced. Message types,
   EPD, security header type and the 5GSM/5GMM cause enums are enumerated.
3. **Lower-level encoding rules** for new IEs/messages: condition rules (348)
   are caller-context rules; their summaries and context descriptions are
   CA-authored statements that cite the normative clause without restating its
   text, and the structured context key is the executable form. Per-field
   length derivations, count rules and element layouts beyond those inherited
   from 0xC9 are not yet structured for every new IE (the 45 partial ones in
   particular). They are recorded as gaps in this document, not as executable
   metadata.
4. **Contract gaps** (see `docs/codec-capability-gaps.md` §2 and
   `evidence/codec-probe.json`): no `conditional_ie_count`; non-optional
   `message_type_code` (wrapper has none); no mandatory-imperative-IE
   occurrence concept; no structured marker for "unmodelled IE structure" other
   than an INCOMPLETE rule that must be paired with a specification conflict.
5. **Rights**: `review-required`; the full inventory and the table extracts
   are local-only; only factual metadata/CA-authored structure is committed.
6. **Not in scope**: NAS procedure state machines, timers, ciphering/integrity
   algorithms and security-context handling, codec engine extension,
   `ca-client-tools` integration, NGAP schema.
7. **Independent verification**: full-schema message/occurrence metadata and the
   80 bit-structured + 9 octet-string + 33 delegated + 10 nested-typed IE
   definitions are compared against the DOCX by
   `scripts/verify_nas_full_schema.py` (PASS=5876, FAIL=0, SKIP=35); the 45
   partial IEs are reported PARTIAL, not verified. The verifier accepts the
   documented occurrence union at the two clause-vs-table bound contradictions
   and does not audit the internals of partial IEs or enum semantics.

## 5. Specification anomalies recorded (23 in the local message-io report)

- Caption anomalies normalised but preserved raw: `8.2.2341.1` (belongs to
  8.2.24), `8.2.15.1.1.1`, `8.2.34.1`–`8.2.38.1`, `8.3.19.1`, `8.3.20.1`.
- Heading `8.6.27.1 Message definition` under 8.2.27 (direction/significance
  filled from the body text: UE to network / dual); 5GMM cause row citing
  "Message type 9.6" normalised to 9.7.
- Direction vocabulary: `AMF to UE` (8.2.21) → network to UE, `UE to AMF`
  (8.2.22) → UE to network, `Network to UE` (8.2.37) → network to UE,
  `both` retained for 8.2.28, 8.2.29, 8.3.16.
- Mid-message second `Spare half octet` rows (8.2.1, 8.2.3, 8.2.10, 8.2.11,
  8.2.14, 8.2.21, 8.2.23, 8.2.25) pair the preceding half-octet IE in bits 5..8.
- Duplicate sub-clause number 8.2.6.35 (Paging restriction and Service-level-AA
  container); letter-suffixed sub-clauses recovered from the spec text
  (8.2.6.17A, 8.2.7.26A, 8.2.14.7A, 8.3.3.4A, 8.3.8.2A).
- 8.2.10.2 closing-quote typo; 8.3.10 NOTE allowing 5GSM cause IEI 59 with no
  matching table row (not attached to a field).
- 62 mandatory IE rows have no separate inclusion sub-clause (normal: they are
  mandatory); 0 optional/conditional rows lack one.
- **Clause-vs-table length contradictions** (recorded structurally as
  `NasSpecConflict`, `validator_treatment: DO_NOT_ENFORCE_PENDING_REVIEW`; the
  schema encodes the occurrence table bounds and does not enforce the disputed
  clause bound): 9.11.3.18C Ciphering key data (clause max 2675 octets vs table
  8.2.7.1.1 row IEI 74 `TLV-E 34-n`) and 9.11.3.31B Mapped NSSAI (clause min 4
  octets vs table 8.2.6.1.1 row IEI 35 `TLV 3-42`). The IE metadata value
  bounds are aligned with the occurrence table bounds (so the IE and its
  occurrences never disagree); with 9.11.4.37 these are the only recorded
  conflicts.
- **Table length anomalies** (schema follows the table faithfully; no
  retrospective correction): 8.2.34.1 Relay key request parameters `LV 22-65537`
  (the derived value max exceeds the LV carrier), 8.3.2/8.3.17/8.3.18 `LV-E
  *-65538` (value max exceeds the LV-E carrier), 8.2.37 EAP message `LV-E
  7-1503` (other EAP rows say `LV-E 6-1502`); the clause 9.11.3.18C maximum and
  9.11.3.31B minimum also differ from their message table rows (see above).
- **Further bound contradictions noted by the verifier** (schema takes the
  occurrence union, no separate conflict record): 9.11.2.2 EAP message (clause
  maximum gives value 1500; the 8.2.37 occurrence row gives 1501) and
  9.11.4.37 Non-3GPP delay budget (clause minimum gives value 5; the occurrence
  gives 3 — that one already has `C-NON-3GPP-DELAY-BUDGET-MIN-LENGTH`). The
  verifier also treats 9.11.4.13 QoS rules (occurrence 65536 clamped to the
  65535 two-octet length limit) as a protocol cap, and 9.11.4.6 ePCO as
  structurally modelled delegation.

## 6. Independent verification and review status

- Full-schema spec-derived comparison: **delivered** —
  `scripts/verify_nas_full_schema.py` (`tests/test_nas_full_schema_spec.py`),
  result at this head **PASS=5876 FAIL=0 SKIP=35 PARTIAL=45**. It reads the
  hash-pinned DOCX directly and is skipped in CI when the DOCX is not
  provisioned; the negative tests always run. The earlier review finding that
  no full-schema spec-derived verifier was committed is therefore closed (the
  verifier landed after the first review pass).
- Independent engineering review (`_nas-proto-work/review-engineering.md`,
  local): its two P1 findings were remediated before the PR — F1 CRLF-safe
  identity hashing (`sha256_text_file` in generator/validator/tests; drift gate
  green on an LF worktree) and F2 verbatim spec inclusion text (348 condition
  summaries and the copied NOTEs replaced by CA-authored statements; the
  verbatim-run scan reports only 4 pre-existing baseline hits). P3 wording
  findings (669-row breakdown, double-count) were corrected. The P2
  verifier/evidence gap remains open and is stated here.
- Independent protocol review (`_nas-proto-work/review-protocol.md`, local,
  reviewed at this head): coverage **PASS** (58/58 message tables, 57/57 typed
  message types, 177/177 IEs, 18 Void absent), occurrence metadata **PASS**
  (669/669 rows, 0 mismatches on IEI/width, format, category, presence, value
  bounds, order and half-octet pairing), rules **PASS** (488 rules; every O/C
  occurrence covered exactly once; no mandatory row carries a rule), errata
  **PASS** (all 23 verified against the spec), 0xC9 **PASS** (21 IEs, 101 rules
  set-equal to the baseline, 7F alternate and unknown-IE collection intact).
  Findings: **0 P1, 2 P2, 7 P3**. The two P2 clause-vs-table length
  contradictions (9.11.3.18C, 9.11.3.31B) were remediated: `NasSpecConflict`
  records added and the IE metadata value bounds aligned with the occurrence
  bounds (see §5). The P3 items are metadata/traceability and are recorded
  here rather than silently fixed: 9.11.2.17/9.11.2.18 (pre-existing baseline
  type-1 IEs, unchanged) do not declare their spare bits as
  `fixed_bit_regions`; the three conditional rows are not counted in
  `mandatory_ie_count`/`optional_ie_count` (no `conditional_ie_count` in the
  contract); table clause canonicalisation is not visible in the descriptor
  (raw captions are local-only); low-level layout rules are not present for the
  new IEs beyond what §4 lists.
- The 45 partial IE definitions and the remaining rule/codepoint gaps mean
  **this branch does not yet claim complete coverage of TS 24.501 V19.6.2**.
  Message coverage and occurrence metadata are complete; 74.6% of IE definitions
  are structurally modelled.
