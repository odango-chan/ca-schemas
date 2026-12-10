#!/usr/bin/env python3
"""Regenerate (or verify) the CA NAS ProtoBuf artifacts and rule registry.

Uses the official protoc compiler. The pinned toolchain for this schema
validation is recorded in evidence/toolchain.json:

  * protoc 37.0 (official release binary)
  * Python protobuf runtime 7.37.0

Usage:
    python scripts/generate_nas_proto.py [--protoc PATH] [--check]

--protoc may also be supplied through the NAS_PROTOC environment variable. The
script never silently downloads or installs a compiler; a missing compiler or a
compiler whose version differs from the pin is a hard error so that generated
artifacts cannot drift from the declared toolchain.

The script writes (or with --check verifies) three kinds of artifact:

  * generated/python/*_pb2.py and *_pb2.pyi;
  * evidence/nas_schema.descriptor.pb (FileDescriptorSet with imports);
  * conditional-rules.json, the deterministic projection of the rule registry
    embedded in the (nas_file).rules option of nas_options.proto. The registry
    is authoritative and is carried inside the descriptor set; the JSON file is
    a reviewed, byte-checked mirror for humans and tooling, not an independent
    source.

--check regenerates into a temporary directory and byte-compares every
generated file, the descriptor set and conditional-rules.json with the
committed artifacts; it exits non-zero on drift instead of writing. Repository
CI installs the pinned protoc and runs this check, so the drift gate is not a
maintainer-local convention.
"""

from __future__ import annotations

import argparse
import filecmp
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from google.protobuf import descriptor_pb2

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "packages/ca/protocol/nas/v1"
TOOLCHAIN = PACKAGE / "evidence/toolchain.json"
PROTO_FILES = [
    "nas_options.proto",
    "nas_5gsm_common.proto",
    "nas_5gsm_ies.proto",
    "nas_5gsm.proto",
]
GENERATED_FILES = [
    *(f"{proto.removesuffix('.proto')}_pb2.py" for proto in PROTO_FILES),
    *(f"{proto.removesuffix('.proto')}_pb2.pyi" for proto in PROTO_FILES),
]
DESCRIPTOR = "nas_schema.descriptor.pb"
RULE_REGISTRY_JSON = "conditional-rules.json"
RULE_REGISTRY_PROTO = "nas_options.proto"

KIND_TO_JSON = {
    "NAS_RULE_KIND_CONDITIONAL": "conditional",
    "NAS_RULE_KIND_ELEMENT_LAYOUT": "element-layout",
    "NAS_RULE_KIND_PLACEMENT": "placement",
    "NAS_RULE_KIND_LENGTH_WIDTH": "length-width",
    "NAS_RULE_KIND_ALTERNATE_IEI": "alternate-iei",
}
WIDTH_TO_JSON = {
    "NAS_LENGTH_INDICATOR_NONE": "none",
    "NAS_LENGTH_INDICATOR_ONE_OCTET": "one-octet",
    "NAS_LENGTH_INDICATOR_TWO_OCTETS": "two-octets",
}
DIRECTION_TO_JSON = {
    "NAS_MESSAGE_DIRECTION_UNSPECIFIED": "unspecified",
    "NAS_MESSAGE_DIRECTION_MS_TO_NETWORK": "ms-to-network",
    "NAS_MESSAGE_DIRECTION_NETWORK_TO_MS": "network-to-ms",
}


def pinned_protoc_version() -> str:
    toolchain = json.loads(TOOLCHAIN.read_text(encoding="utf-8"))
    return toolchain["protoc"]["version_output"]


def find_protoc(explicit: str | None) -> Path:
    candidate = explicit or os.environ.get("NAS_PROTOC")
    if candidate:
        path = Path(candidate)
        if not path.is_file():
            raise SystemExit(f"protoc not found at {path}")
        return path
    found = shutil.which("protoc")
    if found:
        return Path(found)
    raise SystemExit(
        "protoc was not found. Pin the official compiler (see evidence/toolchain.json) "
        "and pass --protoc PATH or set NAS_PROTOC."
    )


def generate(protoc: Path, output_dir: Path, descriptor_path: Path) -> None:
    include = protoc.parent.parent / "include"
    command = [
        str(protoc),
        f"--proto_path={PACKAGE}",
        f"--proto_path={include}",
        f"--descriptor_set_out={descriptor_path}",
        "--include_imports",
        f"--python_out={output_dir}",
        f"--pyi_out={output_dir}",
        *PROTO_FILES,
    ]
    subprocess.run(command, check=True, cwd=PACKAGE)


def rule_registry_projection(descriptor_path: Path, generated_dir: Path) -> dict:
    """Project the embedded rule registry to its deterministic JSON form.

    The generated options module is imported from the same output directory as
    the descriptor set so that the projection always describes the freshly
    compiled schema, never the committed pb2 module.
    """
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(generated_dir))
    try:
        for module_name in [name for name in sys.modules if name.startswith("nas_")]:
            del sys.modules[module_name]
        import nas_options_pb2  # noqa: PLC0415

        descriptor_set = descriptor_pb2.FileDescriptorSet()
        descriptor_set.ParseFromString(descriptor_path.read_bytes())
        file_proto = next((item for item in descriptor_set.file if item.name == RULE_REGISTRY_PROTO), None)
        if file_proto is None:
            raise SystemExit(f"{RULE_REGISTRY_PROTO} not found in the descriptor set")
        if not file_proto.options.HasExtension(nas_options_pb2.nas_file):
            raise SystemExit(f"{RULE_REGISTRY_PROTO} does not declare the (nas_file) option")
        meta = file_proto.options.Extensions[nas_options_pb2.nas_file]
        if not meta.rules:
            raise SystemExit("the embedded rule registry is empty")

        rules = []
        for rule in meta.rules:
            entry: dict = {
                "id": rule.id,
                "kind": KIND_TO_JSON[nas_options_pb2.NasRuleKind.Name(rule.kind)],
                "spec_ref": rule.spec_ref,
                "summary": rule.summary,
            }
            if rule.HasField("length_width"):
                entry["length_width"] = {
                    "default_width": WIDTH_TO_JSON[
                        nas_options_pb2.NasLengthIndicator.Name(rule.length_width.default_width)
                    ],
                    "cases": [
                        {
                            "discriminator_field": case.discriminator_field,
                            "when_value": case.when_value,
                            "width": WIDTH_TO_JSON[
                                nas_options_pb2.NasLengthIndicator.Name(case.width)
                            ],
                            "direction": DIRECTION_TO_JSON[
                                nas_options_pb2.NasMessageDirection.Name(case.direction)
                            ],
                        }
                        for case in rule.length_width.cases
                    ],
                }
            if rule.HasField("alternate_iei"):
                payload = rule.alternate_iei
                entry["alternate_iei"] = {
                    "primary_iei": payload.primary_iei,
                    "alternate_iei": payload.alternate_iei,
                    "iei_width_bits": payload.iei_width_bits,
                    "message_type_code": payload.message_type_code,
                    "message_name": payload.message_name,
                }
            rules.append(entry)
    finally:
        sys.path.pop(0)

    return {
        "registry_version": meta.rules_registry_version,
        "schema_version": meta.schema_version,
        "description": meta.rules_registry_description,
        "authoritative_source": (
            "packages/ca/protocol/nas/v1/nas_options.proto (nas_file).rules; "
            "serialized into evidence/nas_schema.descriptor.pb"
        ),
        "generation": {
            "script": "scripts/generate_nas_proto.py",
            "check": "python scripts/generate_nas_proto.py --check",
        },
        "rules": rules,
    }


def write_rule_registry(descriptor_path: Path, generated_dir: Path, json_path: Path) -> None:
    projection = rule_registry_projection(descriptor_path, generated_dir)
    # newline="\n" is explicit: the projection must be byte-identical across
    # Windows and Linux so the --check drift gate works in both environments.
    with open(json_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(projection, ensure_ascii=False, indent=2) + "\n")


def check(protoc: Path) -> int:
    committed_python = PACKAGE / "generated/python"
    committed_descriptor = PACKAGE / "evidence" / DESCRIPTOR
    committed_registry = PACKAGE / RULE_REGISTRY_JSON
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        fresh_descriptor = tmp_path / DESCRIPTOR
        generate(protoc, tmp_path, fresh_descriptor)
        write_rule_registry(fresh_descriptor, tmp_path, tmp_path / RULE_REGISTRY_JSON)
        drift = []
        for name in GENERATED_FILES:
            fresh = tmp_path / name
            committed = committed_python / name
            if not committed.is_file() or not filecmp.cmp(fresh, committed, shallow=False):
                drift.append(f"generated/python/{name}")
        if not filecmp.cmp(fresh_descriptor, committed_descriptor, shallow=False):
            drift.append(f"evidence/{DESCRIPTOR}")
        if not filecmp.cmp(tmp_path / RULE_REGISTRY_JSON, committed_registry, shallow=False):
            drift.append(RULE_REGISTRY_JSON)
        if drift:
            print("DRIFT: committed artifacts differ from the pinned protoc output:")
            for item in drift:
                print(f"  - {item}")
            print("Run scripts/generate_nas_proto.py with the pinned protoc and commit the result.")
            return 1
    print(
        "OK: generated artifacts, descriptor set and conditional-rules.json "
        "match the .proto sources"
    )
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--protoc", help="path to the official protoc binary")
    parser.add_argument("--check", action="store_true", help="verify instead of write")
    args = parser.parse_args(argv)

    protoc = find_protoc(args.protoc)
    version = subprocess.run(
        [str(protoc), "--version"], check=True, capture_output=True, text=True
    ).stdout.strip()
    expected = pinned_protoc_version()
    if version != expected:
        raise SystemExit(
            f"protoc version mismatch: found {version!r}, pinned toolchain requires {expected!r}. "
            "Install the pinned official protoc (evidence/toolchain.json) instead of regenerating "
            "with a different compiler."
        )

    if args.check:
        return check(protoc)

    generated = PACKAGE / "generated/python"
    generated.mkdir(parents=True, exist_ok=True)
    evidence = PACKAGE / "evidence"
    evidence.mkdir(parents=True, exist_ok=True)
    descriptor_path = evidence / DESCRIPTOR
    generate(protoc, generated, descriptor_path)
    write_rule_registry(descriptor_path, generated, PACKAGE / RULE_REGISTRY_JSON)
    print(f"{version}: regenerated {len(PROTO_FILES)} proto files")
    print(f"descriptor set: {descriptor_path}")
    print(f"python output:  {generated}")
    print(f"rule registry:  {PACKAGE / RULE_REGISTRY_JSON}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
