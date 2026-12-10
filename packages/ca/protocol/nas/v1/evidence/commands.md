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
  `generate_nas_proto.py --check` drift gate and the NAS test module.
  **Observed CI evidence:** GitHub Actions run **48530205903** on commit
  `a83c939` (2026-12-10T10:56:22Z) completed **success**; job `nas-proto-schema`
  passed the pinned-protoc install, the drift gate and the NAS schema gates, and
  the `registry` job passed the full test suite and registry validation.
  The commands/results in sections 1–4 below are local authoring results; section
  1a records the CI run so the two are never conflated.
- Pyright is **not** part of repository CI in this round. Its report is a local
  authoring result and is labelled as such in `evidence/pyright-report.json`
  and `evidence/conformance.json`.
- The local sandbox temp directory is not writable, so local test commands set
  `TEMP`/`TMP` to a writable workspace directory; this is an environment quirk,
  not a repository requirement. CI has no such quirk.

## 1a. Observed CI run (separate from the local commands below)

```console
$ gh run view 48530205903 --json headSha,conclusion,jobs
headSha: a83c9397f2c9593befe9f5102f769e11318c36a4
conclusion: success
job nas-proto-schema: success
  - Set up job
  - Run actions/checkout@v4
  - Run actions/setup-python@v5
  - Install validation dependencies
  - Install pinned official protoc 37.0
  - Verify proto compilation and generated-artifact drift
  - Run the ProtoBuf NAS schema gates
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
pass. The commands in the following sections document the local authoring
environment and are not CI results.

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

The package gates are in `tests/test_nas_proto_schema.py`. The full repository
gate is `python -m unittest discover -s tests`.

```console
$ NAS_PROTOC=<protoc> python -m unittest tests.test_nas_proto_schema -v
Ran 77 tests
OK

$ NAS_PROTOC=<protoc> python -m unittest discover -s tests -v
Ran 176 tests
OK (skipped=6)

$ python -m unittest discover -s tests        # no NAS_PROTOC: protoc tests skip
Ran 176 tests
OK (skipped=8)

$ python scripts/validate_registry.py
PASS: 5 package manifest(s), 3 capability inventory payload(s), catalog consistency,
Source Bundle Locks, Git blob identities, declared files, cross-package standardRef
uniqueness, and inventory document/version agreement
```

The skip difference is exactly the two protoc-dependent tests
(`test_protos_compile_with_official_protoc` and
`test_reserved_field_numbers_reject_reuse`). The remaining six skips are
pre-existing skips for separately acquired pinned 3GPP source documents
(`CA_OPENAMSM_SOURCE_ROOT`) and optional local fixtures.

CI-equivalent form (CPython 3.12 with `requirements.txt`; the CI job additionally
installs the pinned protoc and therefore does not skip the two compile/drift
tests):

```console
$ python -m unittest discover -s tests
Ran 176 tests
OK (skipped=8)
$ python scripts/validate_registry.py
PASS: 5 package manifest(s), ...
$ python scripts/generate_nas_proto.py --check
OK: generated artifacts, descriptor set and conditional-rules.json match the .proto sources
```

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

- `rights_status` is `review-required` in the package README, the committed
  table-extract fixture and `evidence/conformance.json`; no artefact records an
  approved rights state.
- `docs/nas-rights-risk.md` records the independent rights analysis and the
  owner decision options.
- `evidence/toolchain.json` records the official TS 24.501 V19.6.2 archive
  publication date (2026-03-23, 3GPP FTP `24501-j62.zip`, sha256
  `ac94ed96…757d9d`) separately from the OpenAMSM internal snapshot import date
  (2026-11-16, sha256 `c9529ab7…ebcbcc`); the two artefacts have different
  bytes.
- `docs/registry-protobuf-extension.md` records the minimal registry extension
  proposal. The package is still not registered, not released and not tagged.
