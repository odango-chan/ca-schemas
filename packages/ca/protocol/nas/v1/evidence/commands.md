# Validation evidence: commands and results

> **Historical command log.** Sections 1–7 record pre-round-2 validation runs
> (55–101 rules, earlier descriptor sizes, and generated paths before the
> contract move); sections 8–12 are earlier round records. Section 13 records
> the first 2026-12-16 codec-probe remediation (engine preflight, structured
> `error_offset`, the valid-outer-length INCOMPLETE vector and the refreshed
> evidence); section 14 records the build-time engine attestation round; section
> 15 records the build-trust remediation (GOENV/GOFLAGS isolation, unified
> remote normalization and explicit exit-code semantics). Round-2 schema
> commands and results are in
> [../docs/full-schema-20261215.md](../docs/full-schema-20261215.md) §7 and
> `evidence/conformance.json`.

Environment notes:

- Authoring environment: Windows, CPython 3.14.6, protobuf runtime 7.37.0,
  official protoc 37.0 (win64 release asset sha256
  `52c6d9c7e3172f1b4fdd4fe4701f6f743acd95a0cb8cbc8d780cf540ce98ec54`),
  pyright 1.1.414 (local only).
- Repository CI: `.github/workflows/validate.yml`, job `nas-proto-schema`,
  installs the pinned official protoc 37.0 linux asset
  (`protoc-37.0-linux-x86_64.zip`, sha256
  `afa8f4004b4c8f446c03359258f6819d57bf061e6a92d5d52b42949a28c6ba88`,
  verified with `sha256sum --check`), then runs the compile, the
  `generate_nas_proto.py --check` drift gate and the NAS test modules
  (`tests.test_nas_proto_schema tests.test_nas_spec_fixture`).
  **Observed CI evidence:** GitHub Actions run **48708179689** on commit
  `4f1c58d` (2026-12-11T03:45Z) completed **success**; job `nas-proto-schema`
  passed the pinned-protoc install, the drift gate and the NAS schema gates
  (90 tests: 88 passed, 2 external-DOCX table comparisons skipped by design),
  and the `registry` job passed the full test suite (189 tests, 10 skipped:
  6 pre-existing external-source skips + 2 protoc-dependent + 2 external-DOCX),
  the registry/package gates and the portal build.
  The commands/results in sections 1鈥? below are local authoring results; section
  1a records the CI run and section 1b records the local-only table-backed
  comparisons, so CI and local results are never conflated.
- Pyright is **not** part of repository CI in this round. Its report is a local
  authoring result and is labelled as such in `evidence/pyright-report.json`
  and `evidence/conformance.json`.
- The local sandbox temp directory is not writable, so local test commands set
  `TEMP`/`TMP` to a writable workspace directory; this is an environment quirk,
  not a repository requirement. CI has no such quirk.

## 1a. Observed CI run (separate from the local commands below)

```console
$ gh run view 48708179689 --json headSha,conclusion,jobs
headSha: 4f1c58d82342452d1049d6e2c9efea92c4c172ec
conclusion: success
job nas-proto-schema: success
  - Set up job
  - Run actions/checkout@v4
  - Run actions/setup-python@v5
  - Install validation dependencies
  - Install pinned official protoc 37.0
  - Verify proto compilation and generated-artifact drift
  - Run the ProtoBuf NAS schema gates
  - Report local-only specification comparison scope
  - Report Pyright scope honestly
job registry: success
  - Test package and release safety gates
  - Validate the workflow files themselves
  - Validate manifests, catalogs, locks and source files
  ...
```

This run executed on the repository CI runner (Linux, CPython 3.12), with the
pinned protoc downloaded and verified, and therefore is the authoritative
evidence that the ProtoBuf compile and the `--check` drift gate run in CI and
pass. It covers the 2026-12-11 review-correction code/test state at commit
`4f1c58d` (90 NAS tests: 88 passed + 2 external-DOCX skips; registry job 189
tests with 10 skips as listed above). The workflow does **not** provision the
external 3GPP DOCX: it prints a `::notice::` that the two table-backed
comparisons are local-only and skips them. Run 48706406912 on commit `5ed5b24`
validated the pre-citation-correction state; run 48695488331 on commit
`8b12230` validated the pre-correction Rights option B state.

## 1b. Local-only table-backed comparison against the external DOCX

The two comparisons that were previously skipped were executed locally at the
2026-12-11 correction code/test commit `4f1c58d` against the exact OpenAMSM
snapshot named by `evidence/toolchain.json`:

```console
$ python -c "import hashlib; print(hashlib.sha256(open(r'<OpenAMSM>/.../24501-j62-ch8-ch9.docx','rb').read()).hexdigest())"
c9529ab724caae9ccf8342b735ccdeebb92ca92d5349ad759c09ed38e5ebcbcc

$ CA_NAS_SPEC_SOURCE_DOCX=<OpenAMSM>/.../24501-j62-ch8-ch9.docx \
  NAS_PROTOC=<protoc-37.0>/bin/protoc \
  python -m unittest tests.test_nas_proto_schema.SpecDerivedComparisonTests -v
OK: generated 21 local-only rows from sha256:c9529ab7...ebcbcc
test_spec_table_fixture_matches_descriptor ... ok
test_type_reference_column_maps_to_schema_clause ... ok
...
Ran 8 tests in 1.296s
OK
```

- `test_spec_table_fixture_matches_descriptor` compares all 21 IE rows (4
  mandatory header rows + 17 optional rows) extracted from table 8.3.7.1.1 of
  the DOCX (name, IEI, presence, format, length, order) with the committed
  ProtoBuf descriptor and the inventory.
- `test_type_reference_column_maps_to_schema_clause` compares each of the 21
  rows' Type/Reference clause with the schema `(nas_ie).clause` / field
  `spec_clause`.
- The table is located by its caption (`Table 8.3.7.1.1: PDU SESSION
  MODIFICATION REQUEST message content`), not by a hard-coded index; the
  extraction fails closed if the row counts or boundary names differ.
- The fixture is generated to a temporary path outside the repository from the
  SHA-256-verified DOCX; no table extract is committed.
- **This is a local authoring result, not a CI result.** It is recorded here
  because the Rights option B decision forbids provisioning or committing the
  3GPP source in CI; the test code is the same code CI runs, and CI reports the
  two comparisons as explicitly skipped.


## 1c. Official 3GPP archive re-verification (local, 2026-12-11)

To confirm that the internal OpenAMSM snapshot used for authoring really
corresponds to official TS 24.501 V19.6.2 (and is not a re-derived or modified
copy), the official archive was re-downloaded and compared locally:

```console
$ Invoke-WebRequest -Uri 'https://www.3gpp.org/ftp/Specs/archive/24_series/24.501/24501-j62.zip' -OutFile 24501-j62.zip
$ (Get-FileHash 24501-j62.zip -Algorithm SHA256).Hash
AC94ED9674F1DA9125EE00D530A56A46ACAFAADBEDB11C883E1D71A514757D9D   (5,060,763 bytes)

$ python -c "import zipfile; z=zipfile.ZipFile('24501-j62.zip'); z.extract('24501-j62.docx', 'official')"
$ python -c "import hashlib; print(hashlib.sha256(open('official/24501-j62.docx','rb').read()).hexdigest())"
b21fa8f20e939067a338f85c9375179d5f6cd1c9368c395232c5e8bcae819eaa   (5,204,818 bytes)
```

- Both hashes match `evidence/toolchain.json` (`official_archive.sha256` and
  `official_archive.docx_sha256`); the ZIP entry date is 2026-03-23 14:14,
  matching the recorded official version date (2026-03-23).
- Table 8.3.7.1.1 was located in the official DOCX by its caption
  `Table 8.3.7.1.1: PDU SESSION MODIFICATION REQUEST message content` (not by a
  hard-coded index) and has 22 rows (header + 4 M + 17 O).
- All 22 rows (IEI, information element, Type/Reference, presence, format,
  length) were compared with table index 45 of the OpenAMSM chapters 8-9
  snapshot: **the rows are identical**. The snapshot is a faithful chapters 8-9
  excerpt for the table used by the schema, so the schema authoring traces to
  official V19.6.2 bytes.
- The official archive/DOCX are external evidence only; they are not committed
  and no table content is redistributed by this repository.

## 2. Compile the schema with the pinned official protoc

```console
$ protoc --version
libprotoc 37.0

$ python scripts/generate_nas_proto.py --protoc <protoc-37.0>/bin/protoc
libprotoc 37.0: regenerated 4 proto files
descriptor set: packages/ca/protocol/nas/v1/evidence/nas_schema.descriptor.pb
python output:  packages/ca/protocol/nas/v1/generated/python
rule registry:  packages/ca/protocol/nas/v1/conditional-rules.json

$ python scripts/generate_nas_proto.py --protoc <protoc-37.0>/bin/protoc --check
OK: generated artifacts, descriptor set and conditional-rules.json match the .proto sources
```

A compiler whose version is not exactly `libprotoc 37.0` is rejected, so a
differently generated artefact cannot be committed by accident.

Generated artifacts:

- `generated/python/nas_options_pb2.py` + `.pyi`
- `generated/python/nas_5gsm_common_pb2.py` + `.pyi`
- `generated/python/nas_5gsm_ies_pb2.py` + `.pyi`
- `generated/python/nas_5gsm_pb2.py` + `.pyi`
- `evidence/nas_schema.descriptor.pb` (FileDescriptorSet with imports)
- `conditional-rules.json` (deterministic projection of the embedded
  `(nas_file).rules` registry; byte-compared by `--check`)

Binary fixture protection (the repository has `packages/** text eol=lf`, which
would corrupt a protobuf binary on checkout):

```console
$ git check-attr text eol binary diff -- packages/ca/protocol/nas/v1/evidence/nas_schema.descriptor.pb
... text: unset
... eol: lf
... binary: set
... diff: unset

$ python -c "from google.protobuf import descriptor_pb2; descriptor_pb2.FileDescriptorSet().ParseFromString(open('packages/ca/protocol/nas/v1/evidence/nas_schema.descriptor.pb','rb').read()); print('parse OK')"
parse OK
```

## 2. Descriptor and embedded rule-registry inspection

```console
$ python -c "from google.protobuf import descriptor_pb2; ds=descriptor_pb2.FileDescriptorSet(); ds.ParseFromString(open('packages/ca/protocol/nas/v1/evidence/nas_schema.descriptor.pb','rb').read()); print(len(ds.file), [f.name for f in ds.file])"
5 ['google/protobuf/descriptor.proto', 'nas_options.proto', 'nas_5gsm_common.proto', 'nas_5gsm_ies.proto', 'nas_5gsm.proto']

$ python -c "import sys; sys.path.insert(0,'packages/ca/protocol/nas/v1/generated/python'); import nas_5gsm_pb2 as m, nas_options_pb2 as o; d=m.PduSessionModificationRequest.DESCRIPTOR; print(d.GetOptions().Extensions[o.nas_message].name); print(len([f for f in d.fields if f.GetOptions().HasExtension(o.nas) and f.GetOptions().Extensions[o.nas].HasField('iei')]))"
PDU SESSION MODIFICATION REQUEST
17
```

The rule registry is no longer a side-car file only: `nas_options.proto`
carries `(nas_file).rules` with 55 structured rule definitions, and the
descriptor set above contains them. `conditional-rules.json` is regenerated
from that descriptor and byte-checked.

## 3. Automated tests

The package gates are in `tests/test_nas_proto_schema.py` and
`tests/test_nas_spec_fixture.py`. The full repository gate is
`python -m unittest discover -s tests`.

Local form with the pinned protoc and the hash-pinned external DOCX (all package
tests actually execute, no skips):

```console
$ NAS_PROTOC=<protoc> CA_NAS_SPEC_SOURCE_DOCX=<docx> \
  python -m unittest tests.test_nas_proto_schema tests.test_nas_spec_fixture -v
Ran 90 tests
OK

$ NAS_PROTOC=<protoc> CA_NAS_SPEC_SOURCE_DOCX=<docx> python -m unittest discover -s tests
Ran 189 tests
OK (skipped=6)

$ python scripts/validate_registry.py
PASS: 5 package manifest(s), 3 capability inventory payload(s), catalog consistency,
Source Bundle Locks, Git blob identities, declared files, cross-package standardRef
uniqueness, and inventory document/version agreement
```

The six remaining skips are pre-existing skips for separately acquired pinned
3GPP source documents (`CA_OPENAMSM_SOURCE_ROOT`) and optional local fixtures;
they are unrelated to the NAS table comparisons.

CI-equivalent form (CPython 3.12 with `requirements.txt`; the CI job installs the
pinned protoc but no external DOCX, so the four external-source tests skip):

```console
$ NAS_PROTOC=<protoc> python -m unittest tests.test_nas_proto_schema tests.test_nas_spec_fixture -v
Ran 90 tests
OK (skipped=2)     # exactly the two external-DOCX table comparisons

$ python -m unittest discover -s tests        # no NAS_PROTOC / no external DOCX
Ran 189 tests
OK (skipped=10)   # +2 protoc-dependent tests, +2 external-DOCX table comparisons

$ NAS_PROTOC=<protoc> python -m unittest discover -s tests   # protoc installed, no external DOCX
Ran 189 tests
OK (skipped=8)    # +2 external-DOCX table comparisons

$ python scripts/validate_registry.py
PASS: 5 package manifest(s), ...
$ python scripts/generate_nas_proto.py --check
OK: generated artifacts, descriptor set and conditional-rules.json match the .proto sources
```

The skip difference is exactly the four external-source tests: the two
protoc-dependent tests (`test_protos_compile_with_official_protoc`,
`test_reserved_field_numbers_reject_reuse`) and the two table-backed comparisons
(`test_spec_table_fixture_matches_descriptor`,
`test_type_reference_column_maps_to_schema_clause`). Section 1b records the
external-DOCX run where the latter two actually execute.

## 4. Generated Python import and typed example

```console
$ python packages/ca/protocol/nas/v1/examples/pdu_session_modification_request_example.py
proto bytes: 172
ProtoBuf round trip OK; this is not a 5GS NAS encoding.
```

## 5. Pyright type checking (local-only, not CI)

```console
$ pyright -p . --pythonpath <python-with-protobuf> --outputjson
{ "filesAnalyzed": 9, "errorCount": 0, "warningCount": 0 }
```

The checked modules are the typed example plus the generated `_pb2` modules and
their stubs. Raw report: `evidence/pyright-raw.json`. Pyright is not in
`requirements.txt` and does not run in repository CI; this is a local evidence
gate only. The CI workflow prints an explicit notice saying so.

## 6. ProtoBuf serialization versus NAS binary encoding

`test_protobuf_bytes_are_not_nas_wire_bytes` demonstrates that the ProtoBuf
encoding of the modelled structure is not a 5GS NAS message: the first byte is a
ProtoBuf field tag, not the 5GSM extended protocol discriminator `0x2E`, and the
first four bytes are not `2E 05 01 C9`. No NAS encoder or decoder exists in this
package; `test_no_nas_encoder_or_decoder_symbol_exists` fails if one is added.

## 7. Rights and provenance evidence

- `rights_status` is `review-required` in the package README and
  `evidence/conformance.json`; no artefact records an approved rights state. The
  full-table extract is no longer in the current tree (Rights option B); its
  earlier appearance in public branch history is not erased by the deletion.
- `docs/nas-rights-risk.md` records the independent rights analysis, the owner
  decision options and the owner's Rights option B decision.
- `evidence/toolchain.json` records the official TS 24.501 V19.6.2 archive
  publication date (2026-03-23, 3GPP FTP `24501-j62.zip`, sha256
  `ac94ed96鈥?57d9d`) separately from the OpenAMSM internal snapshot import date
  (2026-11-16, sha256 `c9529ab7鈥bcbcc`); the two artefacts have different
  bytes.
- `docs/registry-protobuf-extension.md` records the minimal registry extension
  proposal. The package is still not registered, not released and not tagged.

## 8. Phase A executable-rule validation, pre-remediation head 147dbb9 (2026-12-11)

This section is kept as history for the first Phase A head. The independent
review found defects in it (TMGI length model, recursive layout validation,
Non-3GPP packet filter list layout, spec-conflict/fixed-bit/IEI validation);
section 9 records the remediation results for the current head.

All commands below were executed on Windows with the pinned official protoc 37.0
and protobuf runtime 7.37.0. CI runs the same generator/validator gates with the
Linux protoc asset installed by the workflow.

```console
$ python scripts/generate_nas_proto.py --protoc <protoc-37.0> --check
OK: generated artifacts, descriptor set, descriptor identity and conditional-rules.json match the .proto sources

$ python scripts/validate_nas_rules.py --check-coverage
OK: rule metadata is internally consistent; 97/97 rules are reachable from 0xC9.
KNOWN INCOMPLETE RULES: R-DELEGATED-TMGI, R-MBS-TMGI-SESSION-ID-LAYOUT, R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT
0xC9 known wire metadata complete: NO

$ python -m unittest tests.test_nas_proto_schema tests.test_nas_spec_fixture tests.test_nas_rule_readiness
Ran 118 tests ... OK (skipped=2; the two external-DOCX comparisons are local-only)

$ python -m unittest discover -s tests
Ran 217 tests ... OK (skipped=8)

$ python scripts/validate_registry.py
PASS: 5 package manifest(s), 3 capability inventory payload(s), catalog consistency, Source Bundle Locks, Git blob identities, declared files, cross-package standardRef uniqueness, and inventory document/version agreement
```

`evidence/nas_schema.descriptor.identity.json` and
`evidence/rule-coverage-0xc9.json` are generated by those commands and
byte-checked by them. `known_wire_metadata_complete` is **false** because three
known rules are explicitly `INCOMPLETE`; the coverage artifact names the
affected fields and rule ids. This is a metadata result, not a NAS Codec.

CI evidence for the same gates (2026-12-11):

- Run **48744978916** on branch `feat/nas-phase-a-executable-rules-20261211`
  (commit `147dbb9`), dispatched because the PR is stacked on the PR #39 branch:
  `nas-proto-schema` SUCCESS (protoc 37.0 sha256-verified; generator/identity/
  registry drift gate; rule validator + coverage gate; 118 NAS tests, 2
  external-DOCX skips), `registry` SUCCESS (217 tests, 12 skips, registry,
  catalog, lock and portal gates). Local and CI results agree; the CI counts are
  the authoritative ones for the PR.

## 9. Phase A independent-review remediation (2026-12-11)

P1-01 (TMGI length model), P1-02 (recursive layout validation), P1-03 (Non-3GPP
delay budget packet filter list layout) and P2-01..P2-03 (spec-conflict
semantics, fixed bit regions, IEI/encoding-order completeness) were addressed.
The schema version is 2.1.0 and the embedded rule registry version is 4
(101 rules). The commands below were executed on Windows with the pinned
official protoc 37.0 (win64 asset sha256
`52c6d9c7e3172f1b4fdd4fe4701f6f743acd95a0cb8cbc8d780cf540ce98ec54`),
protobuf runtime 7.37.0 and CPython 3.14.6, with the hash-pinned external DOCX
available for the local-only table comparisons. The DOCX SHA-256 was verified
at execution time:

```console
$ python -c "import hashlib; print(hashlib.sha256(open(r'24501-j62-ch8-ch9.docx','rb').read()).hexdigest())"
c9529ab724caae9ccf8342b735ccdeebb92ca92d5349ad759c09ed38e5ebcbcc
```

Regeneration and drift gates:

```console
$ python scripts/generate_nas_proto.py --protoc <protoc-37.0>
libprotoc 37.0: regenerated 4 proto files
descriptor set: packages/ca/protocol/nas/v1/evidence/nas_schema.descriptor.pb
descriptor identity: packages/ca/protocol/nas/v1/evidence/nas_schema.descriptor.identity.json
python output:  packages/ca/protocol/nas/v1/generated/python
rule registry:  packages/ca/protocol/nas/v1/conditional-rules.json

$ python scripts/generate_nas_proto.py --protoc <protoc-37.0> --check
OK: generated artifacts, descriptor set, descriptor identity and conditional-rules.json match the .proto sources

$ python scripts/validate_nas_rules.py --write-coverage
wrote packages\ca\protocol\nas\v1\evidence\rule-coverage-0xc9.json

$ python scripts/validate_nas_rules.py --check-coverage
OK: rule metadata is internally consistent; 101/101 rules are reachable from 0xC9.
KNOWN INCOMPLETE RULES: R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT
0xC9 known wire metadata complete: NO
```

The remaining `KNOWN INCOMPLETE` rule is the Non-3GPP delay budget entry layout:
the packet filter list wrapper is now modelled correctly, but neither a
packet-filter count nor a per-entry length exists, so the entry boundary is not
derivable when entries are concatenated. The TMGI rule family is no longer
INCOMPLETE: the embedded TS 24.008 length octet makes the outer framing
executable. The second INCOMPLETE rule in the readiness counts is the
forward-compatibility `R-DELEGATED-UNKNOWN-PACKET-FILTER-COMPONENT`, reported
separately and also fail-closed.

Tests and local gates:

```console
$ NAS_PROTOC=<protoc-37.0>/bin/protoc \
  CA_NAS_SPEC_SOURCE_DOCX=<OpenAMSM>/.../24501-j62-ch8-ch9.docx \
  python -m unittest tests.test_nas_proto_schema tests.test_nas_spec_fixture tests.test_nas_rule_readiness
Ran 150 tests in 2.8s
OK

$ NAS_PROTOC=<protoc-37.0>/bin/protoc \
  CA_NAS_SPEC_SOURCE_DOCX=<OpenAMSM>/.../24501-j62-ch8-ch9.docx \
  python -m unittest discover -s tests
Ran 249 tests in 37.2s
OK (skipped=6)

$ python scripts/validate_registry.py
PASS: 5 package manifest(s), 3 capability inventory payload(s), catalog consistency, Source Bundle Locks, Git blob identities, declared files, cross-package standardRef uniqueness, and inventory document/version agreement

$ python -m pyright -p packages/ca/protocol/nas/v1 --pythonpath <python with protobuf 7.37.0> --outputjson
{ "summary": { "filesAnalyzed": 9, "errorCount": 0, "warningCount": 0, "informationCount": 0 } }
```

The two external-DOCX comparisons were executed in this local run
(`SpecDerivedComparisonTests`, 8 tests OK, all 21 table rows compared); CI
skips them by design because the 3GPP source is not provisioned. The skip count
in the full local suite (6) covers the pre-existing optional external-source
gates only.

Evidence files regenerated or updated by the remediation:

- `evidence/nas_schema.descriptor.pb` 鈥?descriptor SHA-256
  `8139ade6e31a767e7bddc04260a87b697ff48c27fff3d91c1059758961022787`
  (164,051 bytes), recorded in the side-car
  `evidence/nas_schema.descriptor.identity.json`.
- `conditional-rules.json` and `evidence/rule-coverage-0xc9.json` 鈥?generated,
  byte-checked projections of the embedded registry.
- `evidence/pyright-report.json` / `evidence/pyright-raw.json` 鈥?local-only
  Pyright result, not a CI result.
- `evidence/conformance.json`, `evidence/toolchain.json` and this file 鈥?the
  remediation evidence, with local and CI results kept separate.

CI for the remediation head is a `workflow_dispatch` run on
`feat/nas-phase-a-executable-rules-20261211` (the PR is stacked on the PR #39
branch, so the `pull_request` trigger for `main` does not fire). It is **not** a
`pull_request` automatic check:

```console
$ gh run view 48762852104 --json headSha,conclusion,jobs
run_id: 48762852104
run_url: https://github.com/odango-chan/ca-schemas/actions/runs/48762852104
headSha: fb2bafd1cbd1aaba179b8d8eea873690ce266877
event: workflow_dispatch
conclusion: success
job nas-proto-schema: success
  - pinned official protoc 37.0 installed with sha256 verification
  - generate_nas_proto.py --check: OK
  - validate_nas_rules.py --check-coverage: OK; 101/101 rules reachable;
    known_incomplete rule R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT;
    known_wire_metadata_complete=false
  - 150 NAS tests OK (skipped=2: the external-DOCX table comparisons, which CI
    does not provision by design)
job registry: success
  - full suite 249 tests OK (skipped=12: 2 protoc-dependent + 2 external-DOCX +
    8 optional gate/provisioning skips)
  - registry, lock, catalog, standardRef and portal gates passed
```

The local and CI NAS module counts refer to the same 150 tests; the difference
is only the two external-DOCX comparisons (executed locally, skipped in CI) and
the protoc-dependent tests in the registry job. Neither result is used to
overstate the other.

## 10. Second-round Phase A remediation (2026-12-14)

The second independent Phase A review of PR #40 returned CHANGES_REQUIRED with
five remaining items: multi-octet bit-field overlap validation (P2-01), IEI
format/category consistency (P2-02), conditional-block/field condition
consistency (P2-03), oneof encoding-order consistency (P2-04) and TMGI
specification-source/documentation consistency (P2-05). This section records the
local execution of the remediation plus the CI run for the resulting code head
(GitHub Actions run 49203914047, commit 28c05db; details at the end of this
section, also recorded in `evidence/toolchain.json` and
`evidence/conformance.json`). Local results and CI results are kept separate.

The commands below were executed on Windows with the pinned official protoc 37.0
(win64 asset sha256
`52c6d9c7e3172f1b4fdd4fe4701f6f743acd95a0cb8cbc8d780cf540ce98ec54`), protobuf
runtime 7.37.0 and CPython 3.14.6, with the hash-pinned external DOCX available
for the local-only table comparisons. The sandbox temp directory is not
writable for `protoc`, so `TEMP`/`TMP` were pointed at a writable workspace
directory (environment quirk only; CI has no such restriction).

Regeneration and drift gates:

```console
$ python scripts/generate_nas_proto.py --protoc <protoc-37.0>
libprotoc 37.0: regenerated 4 proto files
descriptor set: packages/ca/protocol/nas/v1/evidence/nas_schema.descriptor.pb
descriptor identity: packages/ca/protocol/nas/v1/evidence/nas_schema.descriptor.identity.json
python output:  packages/ca/protocol/nas/v1/generated/python
rule registry:  packages/ca/protocol/nas/v1/conditional-rules.json

$ python scripts/generate_nas_proto.py --protoc <protoc-37.0> --check
OK: generated artifacts, descriptor set, descriptor identity and conditional-rules.json match the .proto sources

$ python scripts/validate_nas_rules.py --write-coverage
wrote packages\ca\protocol\nas\v1\evidence\rule-coverage-0xc9.json

$ python scripts/validate_nas_rules.py --check-coverage
OK: rule metadata is internally consistent; 101/101 rules are reachable from 0xC9.
KNOWN INCOMPLETE RULES: R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT
0xC9 known wire metadata complete: NO
```

DescriptorSet SHA-256 changed from
`8139ade6e31a767e7bddc04260a87b697ff48c27fff3d91c1059758961022787` (164,051
bytes) to
`3de8e1eb0182d4294b7fdf9ada8fd2c2cb21e61b70ad15642f11901975d58658` (still
164,051 bytes). The only semantic change is that the two mutually exclusive
IPv6 address/prefix members in `Ipv6ConnectionInformation` and
`Ipv4v6ConnectionInformation` now share one encoding position (4→3 and 9→8);
`nas_options.proto` additionally clarifies the existing bit-coordinate
semantics in comments. Comments are not part of the descriptor bytes, and the
field/message structure, rule payloads and encoded widths are unchanged. The
coverage artifact and identity record were regenerated accordingly.

Tests and local gates:

```console
$ NAS_PROTOC=<protoc-37.0>/bin/protoc \
  CA_NAS_SPEC_SOURCE_DOCX=<OpenAMSM>/.../24501-j62-ch8-ch9.docx \
  python -m unittest tests.test_nas_proto_schema tests.test_nas_spec_fixture tests.test_nas_rule_readiness
Ran 170 tests in 4.1s
OK

$ NAS_PROTOC=<protoc-37.0>/bin/protoc \
  CA_NAS_SPEC_SOURCE_DOCX=<OpenAMSM>/.../24501-j62-ch8-ch9.docx \
  python -m unittest discover -s tests
Ran 269 tests in 38.1s
OK (skipped=6)

$ python scripts/validate_registry.py
PASS: 5 package manifest(s), 3 capability inventory payload(s), catalog consistency, Source Bundle Locks, Git blob identities, declared files, cross-package standardRef uniqueness, and inventory document/version agreement
RESOLUTION: NOT_RUN - no --source-root supplied, so standardRef pointers were not resolved against the source documents
CAPABILITY_CALLABLE: NOT_RUN - no --capability-contracts supplied, so the one-to-one rule was not measured
```

The 20 new tests are the positive/negative cases described in
`docs/phase-a-rule-readiness.md` section 6. The two external-DOCX comparisons
were executed locally (`170 tests OK`, no skips) and remain skipped in CI by
design; the full local suite reported 6 skips, all pre-existing optional
external-source gates. `RESOLUTION`/`CAPABILITY_CALLABLE` are NOT_RUN, not PASS,
because their inputs were not provisioned.

Specification re-verification for the TMGI source list (P2-05). The official
3GPP FTP archives were re-downloaded on 2026-12-14 and hashed locally; the
documents are external evidence and are not committed:

```console
$ curl -O https://www.3gpp.org/ftp/Specs/archive/24_series/24.007/24007-j50.zip
24007-j50.zip  1,674,152 bytes  sha256 2d9950fe4c289cbc97bd5a75c81a4f6500794acbff24e13d38f1a4c86ab7ac4b
  inner 24007-j50.docx  1,776,889 bytes  sha256 8e2371ba2ee18a17d7546f6f55fa5e5256d357f3a0303a8b381510e95306c742

$ curl -O https://www.3gpp.org/ftp/Specs/archive/24_series/24.008/24008-j50.zip
24008-j50.zip  4,139,574 bytes  sha256 8f207733d33bd93111d00800ac76941fb2cabcd5850b3486e3e2e5467298cca0
  inner 24008-j50.docx  4,208,662 bytes  sha256 3ef48f2870a5716723f9ca1d94b12e93dfc476d63b056fe7f5eab8dfb4398162

$ curl -O https://www.3gpp.org/ftp/Specs/archive/23_series/23.003/23003-j80.zip
23003-j80.zip  1,062,334 bytes  sha256 25c53264d422085b586a23a50d93505853a5ee763edfc5541a85a82fb8e6fd10
  inner 23003-j80.docx  1,117,344 bytes  sha256 6de959080ac4df2b9649ccccb5b76356829dfd1b5bd8b1cf68bf2bd3f18573a1
```

The 2026-12-14 downloads of `24007-j50.zip` and `24008-j50.zip` have the same
SHA-256 as the copies downloaded on 2026-12-10, so the recorded hashes are
reproducible from the 3GPP FTP. The official TS 24.501 V19.6.2 archive was also
re-downloaded and its inner docx hash matched the recorded
`b21fa8f20e939067a338f85c9375179d5f6cd1c9368c395232c5e8bcae819eaa`. The TS
23.003 archive is the **Release 19** `j80` revision: its title table reads
`3GPP TS 23.003 V19.8.0 (2026-09) ... (Release 19)`. The similarly named
`23003-i80.zip` is a different document (`V18.8.0 (2026-06)`, Release 18) and is
**not** used as the Release 19 source. Clause checks performed on the official
DOCX files:

```console
$ python <locate TMGI clauses with python-docx>
# TS 24.501 V19.6.2, table 9.11.4.30.1 (paraphrased): the MBS session ID
#   carries the TMGI in octets 5..i; digit coding is delegated to TS 24.008
#   clause 10.5.6.13 from octet 2, and TMGI structure to TS 23.003.
# TS 24.008 V19.5.0, clause 10.5.6.13: TMGI content is shown in figure
#   10.5.154 and table 10.5.168.
# TS 23.003 V19.8.0, clause 30.2: 5GS MBS TMGI = 3-octet (6 hex digit) MBS
#   Service ID + MCC (3 digits) + MNC (2 or 3 digits); the NOTE compares it
#   with the EPS MBMS structure of clause 15.2.
```

Interpretation boundaries kept explicit:

- The **official specification versions** (24.501 V19.6.2, 24.007 V19.5.0,
  24.008 V19.5.0, 23.003 V19.8.0), the **OpenAMSM internal DOCX snapshot**
  (imported 2026-11-16) and the **schema authoring date** (2026-12-10 /
  remediation 2026-12-14) remain separate provenance facts.
- The two table-backed tests are **local-only** results (they were executed with
  the hash-pinned snapshot); CI skips them and the CI run must never be
  described as having run them.
- `RESOLUTION` and `CAPABILITY_CALLABLE` are **NOT_RUN** (their inputs are not
  provisioned), not PASS.
- No hash is claimed for ITU-T Rec. E.212 Annex A, which `R-DELEGATED-TMGI-MCC-MNC`
  cites for the MCC/MNC value assignment; that document was not obtained or
  verified in this round.
- No NAS Encoder/Decoder exists or is claimed; Pyright remains a local-only gate
  and is **not** run by repository CI.

CI for the second-round remediation code head `28c05db` is a
`workflow_dispatch` run on `feat/nas-phase-a-executable-rules-20261211` (the PR
is stacked on the PR #39 branch, so the `pull_request` trigger for `main` does
not fire). It is **not** a `pull_request` automatic check:

```console
$ gh run view 49203914047 --json headSha,conclusion,jobs
run_id: 49203914047
run_url: https://github.com/odango-chan/ca-schemas/actions/runs/49203914047
headSha: 28c05dbbcdd37d7eb7b51abd7c31fe0cb0ad7155
event: workflow_dispatch
conclusion: success
job nas-proto-schema: success
  - pinned official protoc 37.0 installed with sha256 verification
  - generate_nas_proto.py --check: OK
  - validate_nas_rules.py --check-coverage: OK; 101/101 rules reachable;
    known_incomplete rule R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT;
    known_wire_metadata_complete=false
  - 170 NAS tests OK (skipped=2: the external-DOCX table comparisons, which CI
    does not provision by design)
job registry: success
  - full suite 269 tests OK (skipped=12: 2 protoc-dependent + 2 external-DOCX +
    8 optional gate/provisioning skips)
  - registry, lock, catalog, standardRef and portal gates passed
  - RESOLUTION and CAPABILITY_CALLABLE reported NOT_RUN (inputs not provisioned),
    not PASS
```

The follow-up commit that records this run changes evidence/documentation files
only; it does not change the descriptor, generated artifacts, validator or
tests. The local and CI NAS module counts refer to the same 170 tests; the
difference is only the two external-DOCX comparisons (executed locally, skipped
in CI) and the protoc-dependent tests in the registry job. Neither result is
used to overstate the other.

## 11. ca-client-tools Phase B P1 follow-up (2026-12-14)

> Historical record. The `value_min: 1` strict-reject decision in this section was
> superseded by §12 after the independent re-review confirmed TS 24.501
> 9.11.4.12 table 9.11.4.12.1 NOTE 2: a receiver must interpret a received unit 0
> as 1 Kbps. The mandatory-presence part of this section remains in force.

Scope: close the independent-review P1 finding where a GFBR/MFBR parameter with
short contents could be accepted. The fix is schema-side only: declare the
mandatory presence (and the unit coding constraint) of the two
`QosFlowBitRate` fields so a DescriptorSet-driven decoder can reject shortened
parameter contents instead of skipping a field that starts beyond the available
octets. No Codec Engine, rule kind, message, field number, wire bit position or
registry entry changed; PR #39/#40 were not modified.

Schema edit (`packages/ca/protocol/nas/v1/nas_5gsm_ies.proto`, `QosFlowBitRate`):

- `unit`: `presence: NAS_IE_PRESENCE_MANDATORY`, `value_min: 1`
  (TS 24.501 table 9.11.4.12.1 codes unit 0 as "value is not used"; NOTE 2
  records the historical receive interpretation, modelled as a strict reject
  here).
- `value`: `presence: NAS_IE_PRESENCE_MANDATORY` (value 0 remains legal; no
  `value_min`).

Schema version / registry: unchanged at 2.1.0 / registry v4. No message, field,
type, enum, rule or wire position changed; this unreleased validation branch
records `schema_version` as validation metadata rather than a released contract
version, and the descriptor identity side-car pins the exact bytes. Precedent for
an option-metadata correction without a version bump: commit `4f1c58d`.

Generated artifacts: descriptor set, descriptor identity and
`generated/python/nas_5gsm_ies_pb2.py` regenerated with the pinned official
protoc 37.0; `evidence/rule-coverage-0xc9.json` rewritten by
`validate_nas_rules.py --write-coverage` (descriptor digest changed only); no
`.pyi` change because no field/type changed. `conditional-rules.json` is
unchanged because no rule changed.

Descriptor identity:

```
schema:            2.1.0
registry:          4 (101 rules)
descriptor bytes:  164140
descriptor sha256: fc17a2101b676bdf894f00f38b969cb4b258b9f0205f71bbc1cc505dd500f9d3
previous sha256:   3de8e1eb0182d4294b7fdf9ada8fd2c2cb21e61b70ad15642f11901975d58658
```

Commands and local results (Windows 11, Python 3.14.6, protobuf runtime 7.37.0,
pinned protoc 37.0):

```
python scripts/generate_nas_proto.py --protoc <pinned protoc 37.0>
python scripts/generate_nas_proto.py --protoc <pinned protoc 37.0> --check
python scripts/validate_nas_rules.py --write-coverage
python scripts/validate_nas_rules.py --check-coverage
python -m unittest tests.test_nas_proto_schema tests.test_nas_spec_fixture tests.test_nas_rule_readiness
python -m unittest discover -s tests
python scripts/validate_registry.py
python scripts/validate_workflows.py .github/workflows/validate.yml
```

- generate_nas_proto.py (write): OK, 4 proto files regenerated
- generate_nas_proto.py --check: OK (descriptor, identity, Python modules and
  conditional-rules.json match the .proto sources)
- validate_nas_rules.py --check-coverage: OK; 101/101 rules reachable;
  known_wire_metadata_complete=false; known incomplete rule
  R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT
- NAS schema/rule test modules: 173 tests OK (skipped=6: the pre-existing
  optional external-source gates; no new skips)
- full test suite: 272 tests OK (skipped=12: pre-existing optional external-source
  gates; no new skips)
- validate_registry.py: PASS; RESOLUTION and CAPABILITY_CALLABLE are NOT_RUN
  because their inputs are not provisioned
- validate_workflows.py: OK

New gates protecting the finding:

- `tests/test_nas_proto_schema.py::QosFlowBitRateMandatoryTests` asserts unit and
  value are metadata-mandatory, unit carries `value_min: 1`, value carries no
  `value_min` (0 legal), field number/type/cardinality are unchanged, and the
  contents are exactly three contiguous octets (8 + 16 bits).
- `evidence/spec-bit-expectations.json` now carries the two `QosFlowBitRate`
  bit fields, checked against the descriptor by
  `SpecDerivedComparisonTests.test_expected_bit_fields_match_descriptor`.

The Codec Engine regression against this descriptor (GFBR/MFBR shortened
contents rejected with explicit error codes, `unit=0` rejected, `unit=1/value=0`
accepted and encoded as three octets, both golden vectors still byte-identical)
lives in `ca-client-tools` PR #62; it is executed against the exact descriptor
digest above and is not claimed as a result of this repository.

CI run for the follow-up content head (`workflow_dispatch` because the follow-up
PR is based on the PR #40 branch and the repository `validate.yml` pull_request
trigger only targets `main`):

```
workflow: Validate Registry
run:      49227082846
url:      https://github.com/odango-chan/ca-schemas/actions/runs/49227082846
commit:   f1b028115f0018c05d121c2001758dc563a7cc91 (branch feat/nas-qos-flow-bitrate-presence-20261214)
job nas-proto-schema: SUCCESS
  - pinned official protoc 37.0 installed with sha256 verification
  - generate_nas_proto.py --check: OK
  - validate_nas_rules.py --check-coverage: OK; 101/101 rules reachable
  - 173 NAS tests OK (skipped=2: the external-DOCX table comparisons, which CI
    does not provision by design)
job registry: SUCCESS
  - full suite 272 tests OK (skipped=12: 2 protoc-dependent + 2 external-DOCX +
    8 optional gate/provisioning skips)
  - registry, catalog, lock, standardRef and portal gates passed
  - RESOLUTION and CAPABILITY_CALLABLE reported NOT_RUN (inputs not
    provisioned), not PASS
```

The first dispatched run 49226337993 on commit `e1f4693` failed the drift gate
because that commit's identity side-car recorded the CRLF-normalized
generator-script hash of the Windows authoring worktree. Commit `f1b0281`
regenerated the identity from the LF checkout (the committed blob and the CI
checkout are LF) without changing the descriptor, generated Python,
conditional-rules.json or rule coverage; the same content then passed. This is a
line-ending/tooling provenance fact, not a schema change.


## 12. P1 receive-semantics correction: GFBR/MFBR unit=0 (2026-12-14)

Scope: correct the §11 strict-reject decision for unit coding 0. TS 24.501
V19.6.2 §9.11.4.12 (figure 9.11.4.12.4, table 9.11.4.12.1, NOTE 2) marks unit 0
as a coding that is not used for sending, but requires a receiver that receives
it to interpret it as a **1 Kbps** unit. The generic `value_min: 1` introduced in
§11 is evaluated by a DescriptorSet-driven codec in both directions, so it
rejected a complete three-octet receive parameter (`02 03 00 00 00`) that the
current Release requires the receiver to accept. The correction is schema-side
only: no Codec Engine, rule, rule kind, message, field number, type, bit
coordinate or registry entry changed.

Schema edit (`packages/ca/protocol/nas/v1/nas_5gsm_ies.proto`, `QosFlowBitRate`):

- `unit` (octet 1, 8 bits): keep `presence: NAS_IE_PRESENCE_MANDATORY`, remove
  the generic `value_min: 1`, and record in `notes` that coding 0 is not used
  for sending and that a received 0 means 1 Kbps per NOTE 2.
- `value` (octets 2-3, 16 bits): keep `presence: NAS_IE_PRESENCE_MANDATORY`;
  value 0 remains legal; the note points at the unit-field receive
  interpretation.

Decode/Encode split recorded explicitly:

- **Decode**: a complete three-octet parameter with unit 0 is accepted; the raw
  `unit=0` is preserved in the ProtoBuf message; the 1 Kbps interpretation is a
  consumer/normalization concern, not a wire rejection.
- **Encode**: the "not used for sending" restriction is **not implemented**.
  Registry v4 has no direction-scoped value-domain constraint and no new rule
  kind is introduced for one field. An encoder driven only by this descriptor
  may emit unit 0; this sender-side conformance gap is recorded and not claimed
  as conformant.
- **Length**: both fields stay metadata-mandatory, so contents of 0/1 octets
  still fail with a missing-mandatory error, 2 octets with a truncation error
  and 4 octets with a trailing-octets error. The repair does not reopen the
  original short-parameter defect.

Schema version / registry: unchanged at 2.1.0 / registry v4, same rationale as
§11 (option-metadata only, no model/wire/rule change; the descriptor identity
side-car pins the exact bytes). No new rule kind and no direction-scoped rule
framework was added.

Generated artifacts (pinned official protoc 37.0, Python 3.14.6, protobuf
runtime 7.37.0):

- `evidence/nas_schema.descriptor.pb`: 164,140 → **164,213 bytes**;
  SHA-256 `fc17a2101b676bdf894f00f38b969cb4b258b9f0205f71bbc1cc505dd500f9d3`
  → **`fc032a71e96dab7a2268b8d28cce2550d2c0da20561e97d7df7994ea520461fa`**;
- `evidence/nas_schema.descriptor.identity.json`: digest, byte count and
  `nas_5gsm_ies.proto` SHA-256 updated by the generator;
- `generated/python/nas_5gsm_ies_pb2.py`: regenerated (serialized field options
  changed); no `.pyi` change because no field/type changed;
- `evidence/rule-coverage-0xc9.json`: descriptor digest updated by
  `validate_nas_rules.py --write-coverage`; rule coverage unchanged (101/101);
- `conditional-rules.json`: unchanged (no rule changed), verified by `--check`;
- `evidence/spec-bit-expectations.json`: the unit entry keeps the bit
  coordinates but no `value_min`, with the NOTE 2 receive wording.

Commands and local results (Windows 11):

```
python scripts/generate_nas_proto.py --protoc <pinned protoc 37.0>
python scripts/generate_nas_proto.py --protoc <pinned protoc 37.0> --check
python scripts/validate_nas_rules.py --write-coverage
python scripts/validate_nas_rules.py --check-coverage
python -m unittest tests.test_nas_proto_schema tests.test_nas_spec_fixture tests.test_nas_rule_readiness
python -m unittest discover -s tests
python scripts/validate_registry.py
python scripts/validate_workflows.py .github/workflows/validate.yml
```

- generate_nas_proto.py (write): OK, 4 proto files regenerated
- generate_nas_proto.py --check: OK
- validate_nas_rules.py --check-coverage: OK; 101/101 rules reachable;
  known_wire_metadata_complete=false; known incomplete rule
  R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT
- NAS schema/rule test modules: 173 tests OK (skipped=2: the two external-DOCX
  comparisons were not provisioned in this local run)
- full test suite: 272 tests OK (skipped=8: 2 external-DOCX + 6 pre-existing
  optional external-source gates)
- validate_registry.py: PASS; RESOLUTION and CAPABILITY_CALLABLE are NOT_RUN
  because their inputs are not provisioned
- validate_workflows.py: OK

New gates protecting the correction:

- `tests/test_nas_proto_schema.py::QosFlowBitRateMandatoryTests` asserts both
  fields stay metadata-mandatory, unit has no `value_min`/`value_max`, the
  notes retain the NOTE 2 1 Kbps receive interpretation, and the contents are
  exactly three contiguous octets (8 + 16 bits).
- `evidence/spec-bit-expectations.json` no longer carries a unit `value_min`, so
  the descriptor-level expectation check cannot silently reintroduce the
  bidirectional reject.

PR base correction (P2): PR #41's GitHub base was
`feat/nas-proto-schema-validation-20261210` (the PR #39 branch) although the
commits are based on the PR #40 head `ca77838eec86ca7e130afec888aa9285a4ed7be6`.
The base was retargeted to `feat/nas-phase-a-executable-rules-20261211` (the
PR #40 branch) without rewriting commits, without force-push and without
touching PR #39/#40. The PR diff then contains only the follow-up changes
relative to the PR #40 head.

The Codec Engine regression against this descriptor (unit=0 receive positive
case, shortened/oversized negative cases, golden vectors, ProtoBuf round trip)
lives in `ca-client-tools` PR #62 and is not claimed as a result of this
repository.

CI run for the correction content head `2d31ebd` (`workflow_dispatch` because
the follow-up PR is based on the PR #40 branch and the repository
`validate.yml` pull_request trigger only targets `main`):

```
workflow: Validate Registry
run:      49232579686
url:      https://github.com/odango-chan/ca-schemas/actions/runs/49232579686
commit:   2d31ebdfc7157f27525d50dbc388474c32918e53 (branch feat/nas-qos-flow-bitrate-presence-20261214)
job nas-proto-schema: SUCCESS
  - pinned official protoc 37.0 installed with sha256 verification
  - generate_nas_proto.py --check: OK (corrected descriptor and identity)
  - validate_nas_rules.py --check-coverage: OK; 101/101 rules reachable
  - 173 NAS tests OK (skipped=2: the external-DOCX table comparisons, which CI
    does not provision by design)
job registry: SUCCESS
  - full suite 272 tests OK (skipped=12: 2 protoc-dependent + 2 external-DOCX +
    8 optional gate/provisioning skips)
  - registry, catalog, lock, standardRef and portal gates passed
  - RESOLUTION and CAPABILITY_CALLABLE reported NOT_RUN (inputs not
    provisioned), not PASS
```

The follow-up evidence commit that records this run changes documentation and
evidence files only; it does not change the descriptor, generated artifacts,
validator or tests. The final evidence head's own CI run is reported in the
PR #41 self-review comment.

## 13. Codec probe remediation (2026-12-16)

This round changed only the probe harness, probe evidence and probe/schema
documentation; no `.proto`, formal DescriptorSet, rule registry, engine source or
`ca-client-tools` file was modified. Local environment: Windows, Go 1.26.2,
Python 3.14.6, protobuf 7.37.0, protoc 37.0, the official TS 24.501 V19.6.2 DOCX
(sha256 `b21fa8f20e939067a338f85c9375179d5f6cd1c9368c395232c5e8bcae819eaa`) and
the OpenAMSM 0xC9 snapshot (sha256 `c9529ab724caae9ccf8342b735ccdeebb92ca92d5349ad759c09ed38e5ebcbcc`).

### 13.1 Subset builder

```powershell
python scripts/build_nas_codec_probe_subset.py --out <path>/nas_0xc9_108.descriptor.pb
python scripts/build_nas_codec_probe_subset.py --out <path>/nas_0xc9_108_repeat.descriptor.pb
python scripts/build_nas_codec_probe_subset.py --filter-unsupported --out <path>/nas_0xc9_100.descriptor.pb
python scripts/build_nas_codec_probe_subset.py --filter-unsupported --out <path>/nas_0xc9_100_repeat.descriptor.pb
python -m unittest tests.test_nas_codec_probe_subset -v
```

Results:

- 108-rule subset: 204,090 bytes, sha256
  `9ba6e798239b44f596acfe5a3fe5935e30368490d392ce4bf1bfed33706e7861`;
  108 rules reachable, 108 kept, 0 dropped; 136 messages retained; 8 descriptor
  files; dependency-only `nas_5gmm_common.proto`; repeated generation
  byte-identical.
- 100-rule subset: 198,181 bytes, sha256
  `c6de459ff85e35f8827b20be5abc0d4278bc33d8f223fab891efd676a2e77524`;
  108 rules reachable, 100 kept, 8 dropped; repeated generation byte-identical.
- The 8 dropped rules are the ones listed in
  `evidence/codec-probe.json` under `verification_subset.filtered_100_rules`.
- Subset builder tests: **Ran 14 tests, OK**.

### 13.2 Probe harness (Go)

```powershell
go test -v ./...
go build -o codecprobe .
go version -m codecprobe.exe
```

Results:

- `go test`: **4 top-level tests (5 subtests), all PASS**. Coverage includes
  `nascodec.Error.Offset` 0, positive, -1, plain and wrapped errors; preserving
  the outer engine error; JSON serialization of `error_offset`; and the
  expected relative module replace path.
- `go build`: **OK**.
- `go version -m`: `go1.26.2`; dependency
  `github.com/odango-chan/nas-codec v0.0.0 => ../nas-codec-pinned`.
- A deliberately wrong replace path (`../nas-codec-pinned-bad`) built and then
  exited 2 before reading the descriptor:
  `preflight failed: actual module replace path "../nas-codec-pinned-bad" does not match expected "../nas-codec-pinned"`.
- The Go probe is **not part of repository CI**; it is a local verification
  harness.

### 13.3 Probe runs

Commands (the full descriptor path is relative to the repository; the subset
paths are the local outputs above):

```sh
codecprobe packages/ca/protocol/nas/v1/evidence/nas_schema.descriptor.pb
PROBE_ACCEPT_REGISTRY=5 codecprobe packages/ca/protocol/nas/v1/evidence/nas_schema.descriptor.pb
PROBE_ACCEPT_REGISTRY=5 \
PROBE_CONTEXT=ue_indicates_5gsm_cause,ue_indicates_5gsm_capability \
codecprobe /path/nas_0xc9_108.descriptor.pb \
  2e0501c9 2e0501c9591a 2e0501c9280100 2e0501c92a0100 7e00640f \
  2e0501c9730000 2e0501c9730003000001
PROBE_ACCEPT_REGISTRY=5 \
PROBE_CONTEXT=ue_indicates_5gsm_cause,ue_indicates_5gsm_capability \
codecprobe /path/nas_0xc9_100.descriptor.pb \
  2e0501c9 2e0501c9591a 2e0501c9280100 2e0501c92a0100 7e00640f \
  2e0501c9730000 2e0501c9730003000001
```

Results:

- Full DescriptorSet, default options: **FAIL**
  `UNSUPPORTED_REGISTRY_VERSION`; `error_offset` null.
- Full DescriptorSet, `SupportedRegistryVersions:[5]`: **FAIL**
  `INVALID_DESCRIPTOR` at a mandatory non-IEI LV/LV-E field; `error_offset`
  null. The first reported field varies between runs because the pinned engine
  iterates files through `protoregistry.Files.RangeFiles`; observed messages
  include `AuthenticationRequest.abba` (format LV, enum 4) and
  `PduSessionEstablishmentAccept.authorized_qos_rules` (format LV-E, enum 6).
  The evidence records the message for its run and a repeat-run observation.
  The error code and capability class did not change.
- 108-rule subset Load: **PASS** (schema 2.2.0, registry 5, 1 `nas_message`).
- 100-rule subset Load: **PASS** (schema 2.2.0, registry 5, 1 `nas_message`).
- `2e0501c9`, `2e0501c9591a`, `2e0501c9280100`: decode → encode → round-trip
  equal **PASS** on both subsets.
- `2e0501c92a0100`: **FAIL** `UNKNOWN_IEI`, `error_offset=4`, on both subsets.
- `7e00640f`: **FAIL** `UNKNOWN_EPD`, `error_offset=0`, on both subsets.
- `2e0501c9730000`: 108 subset **FAIL** `INCOMPLETE_RULE` for
  `R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT` (`error_offset` null); 100 subset
  **FAIL** `INVALID_LENGTH` (`error_offset` null).
- `2e0501c9730003000001` (valid outer length, incomplete inner packet-filter
  list): 108 subset **FAIL** `INCOMPLETE_RULE` for
  `R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT` (`error_offset` null), field
  `non_3gpp_delay_budget`; 100 subset **FAIL** `UNSUPPORTED_RULE`
  (`error_offset=0`), field `non_3gpp_delay_budget`. Neither subset silently
  succeeded.
- Engine provenance recorded by every run: repository
  `odango-chan/nas-codec`, commit
  `1ad5f90dc810967974d31d6bc311c827703bc6be`, worktree clean,
  module replace path `../nas-codec-pinned`, Go `go1.26.2` (go.mod requirement
  `1.26.2`), preflight **PASS**.
- `error_offset` is copied from `nascodec.Error.Offset`; it is not parsed from
  the error string. `error_location` in the evidence is a human-authored
  description. The 100-subset new-vector offset `0` is the engine value; the
  pinned engine's nested IE-value decoder reports offsets relative to the IE
  value buffer rather than the full NAS input (the IE value starts at NAS octet
  7). The harness preserves the value verbatim.
- OpenAMSM C-oracle comparison: **NOT_RUN** (no independent golden vector in the
  repository tree).

### 13.4 Schema, registry and full-suite checks

```powershell
python scripts/validate_nas_rules.py --check-coverage
python scripts/generate_nas_proto.py --protoc <pinned-protoc-37.0> --check
python scripts/verify_nas_full_schema.py --docx <official-24501-j62.docx>
python -m unittest tests.test_nas_proto_schema tests.test_nas_spec_fixture tests.test_nas_rule_readiness tests.test_nas_full_schema_spec
python -m unittest discover -s tests
```

Results:

- `validate_nas_rules.py --check-coverage`: **OK**; 108/833 rules reachable from
  0xC9; known incomplete rule `R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT`.
- `generate_nas_proto.py --check`: **OK**; generated artifacts, descriptor set,
  descriptor identity and `conditional-rules.json` match the `.proto` sources.
- `verify_nas_full_schema.py`: **PASS=10017 FAIL=0 SKIP=73 PARTIAL=0**.
- Four NAS test modules: **Ran 178 tests, OK** with the DOCX, 0xC9 snapshot and
  pinned protoc provisioned.
- Full suite (`unittest discover -s tests`): **Ran 291 tests, OK (skipped=6)**.
- Environment note: the first 178-test invocation used the default process TEMP
  directory, which denied three protoc-generated file writes
  (`Permission denied`). Re-running with `TEMP`/`TMP` pointed at a writable
  workspace directory passed all 178 tests. The failure was environmental, not
  a schema or test failure. The full suite used the same writable TEMP setting.
- The repository CI (Python schema/registry jobs) does not run the Go probe.
  Results above are local unless the PR description cites a GitHub Actions run.

## 14. Codec probe build-time engine attestation (2026-12-16)

This corrective round addressed the two items from the second independent
review of PR #42 at head `77dae24b3c1e97aadcd1e3b2a97a7ff8dc6b65af`: P2, bind
the engine commit into the compiled probe and verify it at runtime; P3, correct
the `error_offset` source comment. No `nas-codec` source, formal `.proto`,
DescriptorSet, Registry v5, 833-rule registry, 108/100-rule subset definition,
vector expectation, `ca-client-tools` file or generated schema artifact was
changed.

Local environment: Windows, Go `go1.26.6` (the probe `go.mod` requires
`1.26.2`), Python 3.14.6, protobuf 7.37.0, pinned official protoc 37.0
(`libprotoc 37.0`), and a clean checkout of `odango-chan/nas-codec` at
`1ad5f90dc810967974d31d6bc311c827703bc6be` at
`packages/ca/protocol/nas/v1/nas-codec-pinned` (the module replace
`../nas-codec-pinned`). The local parent directory contains a `go.work` that
does not include the standalone probe module, so the Go commands below set
`GOWORK=off`; the controlled build script sets the same value internally.

### 14.1 Build-time identity and Go tests

The single commit pin is `codec-probe/engine-pin.json`. The Go harness embeds
that file, and `codec-probe/build-probe.ps1` reads the same file. The script
resolves the replace through `go list`, checks the replace path, origin remote,
Git HEAD and clean worktree, and only then injects the verified HEAD with
`-X main.buildEngineCommit=<verified HEAD>`.

```powershell
$env:GOWORK = 'off'
go test -v -count=1 ./...
.\build-probe.ps1 -Output <local-work>/codecprobe.exe
go version -m <local-work>/codecprobe.exe
```

Results:

- `go test -v -count=1 ./...`: **exit 0**, `ok codecprobe 20.600s`.
  **10 top-level tests and 11 subtests, all PASS** (21 `PASS` records). The
  existing offset tests and replace-path test remain PASS.
- EP-01 to EP-06 pass in `TestEP01ToEP06EngineIdentityPreflight`: correct
  identity PASS; empty build commit, build commit different from pin, runtime
  HEAD different from pin, dirty worktree and wrong replace path all FAIL with
  the expected diagnostic.
- EP-07 (`TestEP07ControlledBuildAndPreflightPass`) builds the probe with the
  controlled script, runs it, and observes a valid report with pinned/build/
  runtime commits all equal to the pin, `commit_match=true`, clean worktree and
  `preflight_status=PASS`.
- EP-08 (`TestEP08WrongBuildCommitBinaryFailsPreflightBeforeEvidence`) builds a
  real wrong-identity binary, runs it against the valid full descriptor and
  against a nonexistent descriptor, and observes exit 2, empty stdout, and the
  preflight build-commit mismatch **before** the descriptor is read.
- `TestControlledBuildDoesNotReplaceBinaryWhenGoBuildFails` injects a failing
  compiler flag, observes failure at the `go build` step, and confirms the
  previous binary is byte-identical.
- Controlled build: **exit 0**, output:
  `built <local-work>\codecprobe.exe with build_engine_commit=1ad5f90dc810967974d31d6bc311c827703bc6be`.
- `go version -m`: `go1.26.6`; module replace
  `github.com/odango-chan/nas-codec v0.0.0 => ../nas-codec-pinned`; build
  metadata includes
  `-ldflags="-X main.buildEngineCommit=1ad5f90dc810967974d31d6bc311c827703bc6be"`.

The deliberate wrong-identity binary was built only for the negative test:

```powershell
go build -ldflags "-X main.buildEngineCommit=0000000000000000000000000000000000000000" -o <local-work>/codecprobe-wrong.exe .
<local-work>/codecprobe-wrong.exe packages/ca/protocol/nas/v1/evidence/nas_schema.descriptor.pb
```

Results: wrong-identity build **exit 0**; probe run **exit 2**; stdout
**0 bytes**; stderr:
`preflight failed: build engine commit 0000000000000000000000000000000000000000 does not match pinned engine commit 1ad5f90dc810967974d31d6bc311c827703bc6be`.
The same exit and message were observed with a nonexistent descriptor path.
This direct linker command is a negative-test harness only; the supported
`build-probe.ps1` entry point has no commit override.

A separate rebuild-preservation check on an existing valid binary forced a
build failure with `GOFLAGS=-gcflags=all=-definitely-not-a-compiler-flag`. The
script exited **1** with `go build failed ... existing output ... was not
replaced`; the SHA-256 before and after was unchanged
`c9aa27f52adbd1487ea276723fc5cfb5cb4d4043bf7f6c5cb4d1a36efd05019c`.

### 14.2 Probe runs and evidence version 4

The probe was rebuilt with `build-probe.ps1`. The subset builder was run from
the repository root, with outputs outside the repository:

```powershell
python scripts/build_nas_codec_probe_subset.py --out <local-work>/nas_0xc9_108.descriptor.pb
python scripts/build_nas_codec_probe_subset.py --filter-unsupported --out <local-work>/nas_0xc9_100.descriptor.pb
```

Subset builder exits: **0** and **0**. The 108-rule subset is 204,090 bytes with
sha256 `9ba6e798239b44f596acfe5a3fe5935e30368490d392ce4bf1bfed33706e7861`;
the filtered 100-rule subset is 198,181 bytes with sha256
`c6de459ff85e35f8827b20be5abc0d4278bc33d8f223fab891efd676a2e77524`.
These are unchanged from the prior evidence.

The full descriptor and both subsets were run with the controlled binary.
Full-descriptor default, full-descriptor registry-5 override, both subset Load
runs, both seven-vector runs, and both single new-incomplete-vector runs all
exited **0** and emitted JSON. This exit code is the probe process contract
(preflight passed and a report was emitted); it does **not** mean the full
descriptor loaded.

Results:

- Full DescriptorSet, default options: **Load FAIL**
  `UNSUPPORTED_REGISTRY_VERSION`, `error_offset=null`.
- Full DescriptorSet, `SupportedRegistryVersions:[5]`: **Load FAIL**
  `INVALID_DESCRIPTOR` at
  `field ca.protocol.nas.v1.PduSessionEstablishmentAccept.authorized_qos_rules has no IEI but format 6`,
  `error_offset=null`.
- 108-rule subset Load: **PASS**, schema 2.2.0, registry 5, 1 `nas_message`,
  descriptor sha256 `9ba6e798...`.
- 100-rule filtered subset Load: **PASS**, schema 2.2.0, registry 5, 1
  `nas_message`, descriptor sha256 `c6de459f...`.
- Vectors, 108-rule subset: `2e0501c9`, `2e0501c9591a` and `2e0501c9280100`
  decode/encode/round-trip **PASS**; `2e0501c92a0100` **FAIL** `UNKNOWN_IEI`
  with `error_offset=4`; `7e00640f` **FAIL** `UNKNOWN_EPD` with
  `error_offset=0`; `2e0501c9730000` and `2e0501c9730003000001` **FAIL**
  `INCOMPLETE_RULE` for `R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT`,
  `error_offset=null`.
- Vectors, 100-rule subset: the three positive vectors **PASS**
  round-trip; `2e0501c92a0100` **FAIL** `UNKNOWN_IEI`, offset 4;
  `7e00640f` **FAIL** `UNKNOWN_EPD`, offset 0; `2e0501c9730000` **FAIL**
  `INVALID_LENGTH`, offset null; `2e0501c9730003000001` **FAIL**
  `UNSUPPORTED_RULE`, offset 0. These are unchanged from the prior evidence.
- Every run's `engine_provenance` records
  `pinned_engine_commit=build_engine_commit=runtime_engine_commit=1ad5f90dc810967974d31d6bc311c827703bc6be`,
  `commit_match=true`, `worktree_clean=true`, module replace path
  `../nas-codec-pinned`, Go `go1.26.6`, required `1.26.2`, and
  `preflight_status=PASS`.
- `error_offset` remains the verbatim `nascodec.Error.Offset`; it is not
  reinterpreted. The source comment now states that nested IE-value decoders
  may report an offset relative to the IE value buffer rather than the full
  NAS input.
- OpenAMSM C-oracle: **NOT_RUN** (no independent golden vector in the tree).
  The full-descriptor failure and the subset-only scope are unchanged; no
  subset Load PASS is presented as full NAS Codec PASS.

`evidence/codec-probe.json` was updated from evidence version 3 to **version 4**.
It records `harness_commit=951ab615719d18f5f4486ac553b11d9828857674`, the
corrective harness/test/build-script/pin SHA-256 values, all eight probe runs
with build/runtime identity, and the build-identity note. The formal descriptor
sha256 remains
`6d965cb63a6ca289595fd124e7a8e3f0dda45fc00dd3b28ff831c44e6fa836f1`
(1,237,115 bytes); no schema artifact was regenerated.
A field-by-field comparison of the evidence against the eight captured probe
JSON outputs (full-descriptor Load errors, both subset Load states, all seven
vectors and build/runtime provenance) completed with **exit 0** and no mismatch.

### 14.3 Schema, registry and full-suite checks

```powershell
python scripts/validate_nas_rules.py --check-coverage
$env:NAS_PROTOC = '<pinned protoc 37.0>/bin/protoc.exe'
$env:TEMP = '<writable-temp>'; $env:TMP = '<writable-temp>'
python scripts/generate_nas_proto.py --check
python -m unittest discover -s tests
```

Results:

- `validate_nas_rules.py --check-coverage`: **exit 0**;
  `OK: rule metadata is internally consistent; 108/833 rules are reachable from 0xC9.`
  Known incomplete rule: `R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT`;
  `0xC9 known wire metadata complete: NO` (unchanged).
- `generate_nas_proto.py --check`: the first attempt without `NAS_PROTOC`
  exited **1** with `protoc was not found`; a second attempt with the pinned
  protoc but the default process TEMP exited **1** with a TEMP write
  `Permission denied`. With `NAS_PROTOC` set to the pinned `libprotoc 37.0` and
  TEMP/TMP set to a writable workspace directory, the check exited **0**:
  `OK: generated artifacts, descriptor set, descriptor identity and conditional-rules.json match the .proto sources`.
- `python -m unittest discover -s tests`: **exit 0**, **Ran 291 tests**,
  **OK (skipped=9)**. The nine skips are optional external-source gates
  requiring separately acquired pinned 3GPP files or the CA_NAS_FULL_SPEC_DOCX /
  CA_NAS_SPEC_SOURCE_DOCX environment inputs; they were not provisioned in
  this run and are not reported as PASS. The verbose run confirms the same
  exit and skip reasons.
- The Python schema/registry test suite is unrelated to the Go probe source but
  was rerun to confirm the schema baseline is unchanged.

The repository CI does not run the Go probe; its Go tests and EP-07/EP-08
real-binary checks are local verification. The final pushed head's GitHub
Actions result is reported with the PR delivery, not inferred from these local
results.

## 15. Codec probe build-trust remediation (2026-12-16)

This round addressed the three independent-review items for PR #42 from
reviewed head `b42519a9d15a3f04dad133af3e3566721bd6859a`:

- **CP-ATT-01 (P2):** isolate the Go build environment. `build-probe.ps1` now
  sets `GOENV=off`, retains `GOWORK=off`, checks the inherited `GOFLAGS`
  separately, and rejects any non-empty value fail-closed before `go list` and
  `go build`. Both Go commands run under the same controlled environment.
- **CP-ATT-02 (P3):** unify engine-remote normalization. PowerShell
  `Test-EngineRemote` and Go `matchesExpectedRemote` trim whitespace, lowercase,
  drop one trailing slash, drop a `.git` suffix, then require an exact match of
  an allowed GitHub form and the full path `odango-chan/nas-codec`. Tests cover
  the accepted forms and other-organisation, other-repository, other-domain,
  extra-path and fake-domain rejections.
- **CP-ATT-03 (P3):** document that probe execution success is not codec
  verification success. The exit-code table is in
  `codec-probe/README.md`; automation must inspect `loaded`, `error_code`,
  `vectors[].decoded`, `vectors[].encoded` and `vectors[].round_trip_equal`.
  The failure-evidence collection design is unchanged.

No `nas-codec` source, formal `.proto`, DescriptorSet, Registry v5, 833-rule
registry, 108/100-rule subset definition, vector expectation, `ca-client-tools`
file or public contract was changed.

Local environment: Windows, Go `go1.26.6` (the probe `go.mod` requires
`1.26.2`), Python 3.14.6, protobuf 7.37.0, pinned official protoc 37.0
(`libprotoc 37.0`), and a clean checkout of `odango-chan/nas-codec` at
`1ad5f90dc810967974d31d6bc311c827703bc6be` at
`packages/ca/protocol/nas/v1/nas-codec-pinned` (the module replace
`../nas-codec-pinned`). The local parent directory contains a `go.work` that
does not include the standalone probe module, so the Go commands below set
`GOWORK=off`; the controlled build script sets the same value internally.

### 15.1 Harness tests and controlled build

The harness source commit containing the CP-ATT changes is
`074796800671465d9cc22d3b10abb1957890680f`. The build was invoked through the
formal script (the machine's execution policy required the explicit bypass):

```powershell
$env:GOWORK = 'off'
$env:GOENV = 'off'
$env:GOFLAGS = ''
go test -v -count=1 ./...
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\build-probe.ps1 -Output <local-work>\codecprobe.exe
go version -m <local-work>\codecprobe.exe
```

Results:

- `go test -v -count=1 ./...`: **exit 0**, `ok codecprobe 20.755s`.
  **12 top-level tests and 24 subtests, all PASS** (36 `PASS` records).
- EP-01 to EP-06 pass in `TestEP01ToEP06EngineIdentityPreflight`.
- EP-07 (`TestEP07ControlledBuildAndPreflightPass`) passes with a report whose
  pinned, build-time and runtime commits all equal
  `1ad5f90dc810967974d31d6bc311c827703bc6be`, `commit_match=true`, a clean
  worktree and `preflight_status=PASS`.
- EP-08 (`TestEP08WrongBuildCommitBinaryFailsPreflightBeforeEvidence`) passes
  with exit 2, empty stdout, and the build-commit mismatch before the
  descriptor is read.
- EP-09 (`TestEP09ControlledBuildIsolatesGoBuildEnvironment`) passes:
  `GOFLAGS=-overlay=<temporary overlay>` is rejected before `go build`, the
  existing binary is byte-identical, no probe evidence is emitted, and a
  persisted `GOENV` file containing an invalid `GOFLAGS` is not inherited.
- `TestBuildProbePowerShellRemoteIdentityMatchesGoNormalization` passes all 11
  PowerShell cases (6 accepted forms and 5 rejection classes); the Go matcher
  returns the same expected result for each case.
- `TestControlledBuildDoesNotReplaceBinaryWhenGoBuildFails` now forces a real
  `go build` failure with `GOOS=definitely-not-a-goos` (an unsupported GOOS
  passes `go list -m` and fails the build), because a non-empty `GOFLAGS` is
  now rejected by policy before the build. It still confirms the previous
  binary is not replaced.
- Controlled build: **exit 0**,
  `built <local-work>\codecprobe.exe with build_engine_commit=1ad5f90dc810967974d31d6bc311c827703bc6be`;
  binary sha256
  `54eb92621b2cd413915e2949237d1393a162d951a701cc99c79e706714541c83`,
  7,352,832 bytes.
- `go version -m`: `go1.26.6`; module replace
  `github.com/odango-chan/nas-codec v0.0.0 => ../nas-codec-pinned`; build
  metadata includes
  `-ldflags="-X main.buildEngineCommit=1ad5f90dc810967974d31d6bc311c827703bc6be"`.
- Build environment: `GOWORK=off`, `GOENV=off`, `GOFLAGS` empty; the script
  rejects a non-empty inherited `GOFLAGS` and reads no persisted Go env file.
  The evidence records these as `source_integrity.go_build_environment`.

### 15.2 Probe runs and evidence version 5

The subset builder was run from the repository root, with outputs outside the
repository:

```powershell
python scripts/build_nas_codec_probe_subset.py --out <local-work>/nas_0xc9_108.descriptor.pb
python scripts/build_nas_codec_probe_subset.py --filter-unsupported --out <local-work>/nas_0xc9_100.descriptor.pb
```

Subset builder exits: **0** and **0**. Both outputs were regenerated and
compared byte-for-byte. The 108-rule subset is 204,090 bytes with sha256
`9ba6e798239b44f596acfe5a3fe5935e30368490d392ce4bf1bfed33706e7861`; the
filtered 100-rule subset is 198,181 bytes with sha256
`c6de459ff85e35f8827b20be5abc0d4278bc33d8f223fab891efd676a2e77524`. These are
the same fixed SHAs as the prior evidence.

The full descriptor and both subsets were run with the controlled binary. All
eight runs exited **0** and emitted JSON; stderr was empty. This exit code is
the probe process contract (the probe executed and emitted a report); it does
**not** mean the full descriptor loaded or that a codec verification passed.

Results (run times are recorded in `engine_provenance.probe_runs` in the
evidence JSON; all are 2026-12-16 +08:00):

- Full DescriptorSet, default options: **Load FAIL**
  `UNSUPPORTED_REGISTRY_VERSION`, `error_offset=null`.
- Full DescriptorSet, `SupportedRegistryVersions:[5]`: **Load FAIL**
  `INVALID_DESCRIPTOR`; this run observed
  `field ca.protocol.nas.v1.AuthenticationRequest.abba has no IEI but format 4`,
  `error_offset=null`. A separate 12-run repeat observation of the same
  override reported that message 5 times and
  `field ca.protocol.nas.v1.PduSessionEstablishmentAccept.authorized_qos_rules has no IEI but format 6`
  7 times; the error code and capability class were unchanged.
- 108-rule subset Load: **PASS**, schema 2.2.0, registry 5, 1 `nas_message`,
  descriptor sha256 `9ba6e798...`.
- 100-rule filtered subset Load: **PASS**, schema 2.2.0, registry 5, 1
  `nas_message`, descriptor sha256 `c6de459f...`.
- Vectors, 108-rule subset: `2e0501c9`, `2e0501c9591a` and `2e0501c9280100`
  decode/encode/round-trip **PASS**; `2e0501c92a0100` **FAIL** `UNKNOWN_IEI`
  with `error_offset=4`; `7e00640f` **FAIL** `UNKNOWN_EPD` with
  `error_offset=0`; `2e0501c9730000` and `2e0501c9730003000001` **FAIL**
  `INCOMPLETE_RULE` for `R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT`,
  `error_offset=null`.
- Vectors, 100-rule subset: the three positive vectors **PASS**
  round-trip; `2e0501c92a0100` **FAIL** `UNKNOWN_IEI`, offset 4;
  `7e00640f` **FAIL** `UNKNOWN_EPD`, offset 0; `2e0501c9730000` **FAIL**
  `INVALID_LENGTH`, offset null; `2e0501c9730003000001` **FAIL**
  `UNSUPPORTED_RULE`, offset 0.
- Every run's `engine_provenance` records
  `pinned_engine_commit=build_engine_commit=runtime_engine_commit=1ad5f90dc810967974d31d6bc311c827703bc6be`,
  `commit_match=true`, `worktree_clean=true`, module replace path
  `../nas-codec-pinned`, Go `go1.26.6`, required `1.26.2`, and
  `preflight_status=PASS`.
- OpenAMSM C-oracle: **NOT_RUN** (no independent golden vector in the tree).
  The full-descriptor failure and the subset-only scope are unchanged; no
  subset Load PASS is presented as full NAS Codec PASS.

`evidence/codec-probe.json` was updated from evidence version 4 to **version
5**. It records harness commit
`074796800671465d9cc22d3b10abb1957890680f`, the corrective
harness/test/build-script SHA-256 values, the eight probe runs with
build/runtime identity, the `source_integrity` environment-isolation and
remote-normalization records, and the explicit `exit_code_semantics` record.
The formal descriptor sha256 remains
`6d965cb63a6ca289595fd124e7a8e3f0dda45fc00dd3b28ff831c44e6fa836f1`
(1,237,115 bytes); no schema artifact was regenerated.

### 15.3 Schema, registry, coverage and Python checks

```powershell
python scripts/generate_nas_proto.py --check
python scripts/validate_nas_rules.py --check-coverage
python scripts/nas_coverage_report.py --check
python scripts/verify_nas_full_schema.py --docx <pinned official 24501-j62.docx>
python -m unittest discover -s tests
```

Results:

- `generate_nas_proto.py --check`: **exit 0**;
  `OK: generated artifacts, descriptor set, descriptor identity and conditional-rules.json match the .proto sources`.
- `validate_nas_rules.py --check-coverage`: **exit 0**;
  `OK: rule metadata is internally consistent; 108/833 rules are reachable from 0xC9.`;
  known incomplete rule `R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT`;
  `0xC9 known wire metadata complete: NO`.
- `nas_coverage_report.py --check`: **exit 0**;
  `OK: coverage-full.json matches the descriptor`.
- `verify_nas_full_schema.py --docx <official DOCX>`: **exit 0**;
  `SUMMARY checks: PASS=10017 FAIL=0 SKIP=73 PARTIAL=0`.
- `python -m unittest discover -s tests`: **exit 0**, **Ran 291 tests**,
  **OK (skipped=6)**, with the pinned protoc and both local DOCX inputs
  provisioned; the six skips are the pre-existing optional external-source
  gates. A run without `NAS_PROTOC` correctly skipped four additional
  protoc-dependent tests (skipped=10) and is not reported as the provisioned
  result.
- Git diff check: the round changes only the probe harness, its README, the
  evidence JSON, `evidence/commands.md` and the two NAS evidence documents
  named in this section. There is no Schema, Descriptor, Registry or public
  Contract change.

The repository CI does not run the Go probe. The final pushed head's GitHub
Actions result is reported with the PR delivery, not inferred from these local
results.
