# Validation evidence: commands and results

Environment notes:

- Authoring environment: Windows, CPython 3.14.6, protobuf runtime 7.37.0,
  official protoc 37.0 (win64 release asset sha256
  `52c6d9c7e3172f1b4fdd4fe4701f6f743acd95a0cb8cbc8d780cf540ce98ec54`),
  pyright 1.1.414.
- CI-equivalent environment: clean CPython 3.12.13 virtualenv with only
  `requirements.txt` installed. The repository CI does **not** install protoc,
  so protoc-dependent tests skip there; the generated artifacts are committed so
  that CI still validates them.
- The local sandbox temp directory is not writable, so test commands set
  `TEMP`/`TMP` to a writable workspace directory; this is an environment quirk,
  not a repository requirement.

## 1. Compile the schema with the official protoc

```console
$ protoc --version
libprotoc 37.0

$ python scripts/generate_nas_proto.py --protoc <protoc-37.0>/bin/protoc
libprotoc 37.0: regenerated 4 proto files
descriptor set: packages/ca/protocol/nas/v1/evidence/nas_schema.descriptor.pb
python output:  packages/ca/protocol/nas/v1/generated/python

$ python scripts/generate_nas_proto.py --protoc <protoc-37.0>/bin/protoc --check
OK: generated artifacts and descriptor set match the .proto sources
```

Generated artifacts:

- `generated/python/nas_options_pb2.py` + `.pyi`
- `generated/python/nas_5gsm_common_pb2.py` + `.pyi`
- `generated/python/nas_5gsm_ies_pb2.py` + `.pyi`
- `generated/python/nas_5gsm_pb2.py` + `.pyi`
- `evidence/nas_schema.descriptor.pb` (FileDescriptorSet with imports)

Binary fixture protection (the repository has `packages/** text eol=lf`, which
would corrupt a protobuf binary on checkout):

```console
$ git check-attr text eol binary diff -- packages/ca/protocol/nas/v1/evidence/nas_schema.descriptor.pb
... text: unset
... eol: lf
... binary: set
... diff: unset

$ git cat-file -s :packages/ca/protocol/nas/v1/evidence/nas_schema.descriptor.pb
80934
$ python -c "from google.protobuf import descriptor_pb2; descriptor_pb2.FileDescriptorSet().ParseFromString(open('packages/ca/protocol/nas/v1/evidence/nas_schema.descriptor.pb','rb').read()); print('parse OK')"
parse OK
```

## 2. Descriptor and metadata inspection

```console
$ python -c "import nas_5gsm_pb2 as m, nas_options_pb2 as o; d=m.PduSessionModificationRequest.DESCRIPTOR; print(d.GetOptions().Extensions[o.nas_message].name); print(len([f for f in d.fields if f.GetOptions().HasExtension(o.nas) and f.GetOptions().Extensions[o.nas].HasField('iei')]))"
PDU SESSION MODIFICATION REQUEST
17
```

## 3. Automated tests

The package gates are in `tests/test_nas_proto_schema.py`. The full repository
gate is `python -m unittest discover -s tests`.

```console
$ NAS_PROTOC=<protoc> python -m unittest tests.test_nas_proto_schema -v
Ran 52 tests
OK

$ NAS_PROTOC=<protoc> python -m unittest discover -s tests
Ran 151 tests
OK (skipped=6)

$ python -m unittest discover -s tests        # CI form, no protoc
Ran 151 tests
OK (skipped=8)

$ python scripts/validate_registry.py
PASS: 5 package manifest(s), 3 capability inventory payload(s), catalog consistency,
Source Bundle Locks, Git blob identities, declared files, cross-package standardRef
uniqueness, and inventory document/version agreement
```

The skip difference is exactly the protoc-dependent tests
(`test_protos_compile_with_official_protoc` and
`test_reserved_field_numbers_reject_reuse`), which require the pinned protoc. The
remaining six skips are pre-existing skips for separately acquired pinned 3GPP
source documents (`CA_OPENAMSM_SOURCE_ROOT`) and optional local fixtures.

CI-equivalent run (clean CPython 3.12.13 virtualenv, only `requirements.txt`):

```console
(3.12.13 venv) $ python -m unittest discover -s tests
Ran 151 tests
OK (skipped=8)
(3.12.13 venv) $ python scripts/validate_registry.py
PASS: 5 package manifest(s), ...
```

## 4. Generated Python import and typed example

```console
$ python examples/pdu_session_modification_request_example.py
proto bytes: 178
ProtoBuf round trip OK; this is not a 5GS NAS encoding.
```

## 5. Pyright type checking (local-only)

```console
$ pyright -p . --pythonpath <python-with-protobuf> --outputjson
{ "filesAnalyzed": 9, "errorCount": 0, "warningCount": 0 }
```

The checked modules are the typed example plus the four generated `_pb2` modules
and their stubs. Raw report: `evidence/pyright-raw.json`. Pyright is not in
`requirements.txt` and does not run in repository CI; this is a local evidence
gate only.

## 6. ProtoBuf serialization versus NAS binary encoding

`test_protobuf_bytes_are_not_nas_wire_bytes` demonstrates that the ProtoBuf
encoding of the modelled structure is not a 5GS NAS message: the first byte is a
ProtoBuf field tag, not the 5GSM extended protocol discriminator `0x2E`, and the
first four bytes are not `2E 05 01 C9`. No NAS encoder or decoder exists in this
package; `test_no_nas_encoder_or_decoder_symbol_exists` fails if one is added.
