#!/usr/bin/env python3
"""Regenerate (or verify) the CA NAS ProtoBuf artifacts.

Uses the official protoc compiler. The pinned toolchain for this schema
validation is recorded in evidence/toolchain.json:

  * protoc 37.0 (official release binary)
  * Python protobuf runtime 7.37.0

Usage:
    python scripts/generate_nas_proto.py [--protoc PATH] [--check]

--protoc may also be supplied through the NAS_PROTOC environment variable. The
script never silently downloads or installs a compiler; a missing compiler is a
hard error so that generated artifacts cannot drift from the declared toolchain.

--check regenerates into a temporary directory and byte-compares every generated
file and the descriptor set with the committed artifacts; it exits non-zero on
drift instead of writing. The repository CI does not currently install protoc, so
this check is a local/maintainer gate until the protoc pin is provisioned in CI
(see README "Known limitations", item 7).
"""

from __future__ import annotations

import argparse
import filecmp
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "packages/ca/protocol/nas/v1"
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


def check(protoc: Path) -> int:
    committed_python = PACKAGE / "generated/python"
    committed_descriptor = PACKAGE / "evidence" / DESCRIPTOR
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        fresh_descriptor = tmp_path / DESCRIPTOR
        generate(protoc, tmp_path, fresh_descriptor)
        drift = []
        for name in GENERATED_FILES:
            fresh = tmp_path / name
            committed = committed_python / name
            if not committed.is_file() or not filecmp.cmp(fresh, committed, shallow=False):
                drift.append(f"generated/python/{name}")
        if not filecmp.cmp(fresh_descriptor, committed_descriptor, shallow=False):
            drift.append(f"evidence/{DESCRIPTOR}")
        if drift:
            print("DRIFT: committed artifacts differ from the pinned protoc output:")
            for item in drift:
                print(f"  - {item}")
            print("Run scripts/generate_nas_proto.py with the pinned protoc and commit the result.")
            return 1
    print("OK: generated artifacts and descriptor set match the .proto sources")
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

    if args.check:
        return check(protoc)

    generated = PACKAGE / "generated/python"
    generated.mkdir(parents=True, exist_ok=True)
    evidence = PACKAGE / "evidence"
    evidence.mkdir(parents=True, exist_ok=True)
    generate(protoc, generated, evidence / DESCRIPTOR)
    print(f"{version}: regenerated {len(PROTO_FILES)} proto files")
    print(f"descriptor set: {evidence / DESCRIPTOR}")
    print(f"python output:  {generated}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
