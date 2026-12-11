# Validation evidence: commands and results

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
