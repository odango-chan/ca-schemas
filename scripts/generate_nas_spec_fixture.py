#!/usr/bin/env python3
"""Generate a local-only NAS spec comparison fixture from a hash-pinned external DOCX."""
from __future__ import annotations
import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "packages/ca/protocol/nas/v1"
TOOLCHAIN = PACKAGE / "evidence/toolchain.json"

def load_config():
    toolchain = json.loads(TOOLCHAIN.read_text(encoding="utf-8"))
    return toolchain["source_specifications"]["3GPP TS 24.501"]["internal_snapshot"], toolchain["local_spec_fixture"]

def sha256_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def verify_source_sha256(source, expected):
    if not source.is_file():
        raise ValueError(f"source DOCX does not exist: {source}")
    actual = sha256_file(source)
    if actual.lower() != expected.lower():
        raise ValueError(f"source DOCX sha256 mismatch; expected {expected}, got {actual}")
    return actual

def _outside_repo(path, label):
    resolved = path.expanduser().resolve()
    try:
        resolved.relative_to(ROOT)
    except ValueError:
        return resolved
    raise ValueError(f"{label} must be outside the repository; refusing: {resolved}")

def ensure_output_outside_repo(output):
    return _outside_repo(output, "fixture output")

def ensure_source_outside_repo(source):
    return _outside_repo(source, "source DOCX")

def normalize_cells(cells):
    return [" ".join((cell or "").replace("\u00a0", " ").split()) for cell in cells]

def parse_table_rows(raw_rows, *, expected_rows, expected_first_name, expected_last_name):
    rows = []
    message_type_seen = False
    for row_number, raw_cells in enumerate(raw_rows, start=1):
        cells = normalize_cells(raw_cells)
        if len(cells) < 6:
            continue
        if not message_type_seen:
            if re.search(r"\bmessage\s+type\b", cells[2], flags=re.IGNORECASE):
                message_type_seen = True
            continue
        if len(cells) != 6:
            raise ValueError(f"table row {row_number} has {len(cells)} cells; expected exactly 6")
        iei, name, reference, presence, fmt, length = cells
        if presence not in {"M", "O"}:
            continue
        if presence != "O":
            raise ValueError(f"unexpected non-optional row after message type: {presence!r}")
        if not all((iei, name, reference, fmt, length)):
            raise ValueError(f"table row {row_number} is missing a required cell")
        if fmt not in {"V", "TV", "TLV", "TLV-E"}:
            raise ValueError(f"unsupported NAS format: {fmt!r}")
        if not re.search(r"\d+(?:\.\d+)+$", reference):
            raise ValueError(f"unrecognized Type/Reference: {reference!r}")
        name = re.sub(r"\s*\([^)]*\)", "", name).strip()
        rows.append({"iei": iei, "name": name, "reference": reference, "presence": presence, "format": fmt, "length": length})
    if not message_type_seen:
        raise ValueError("table 45 has no Message type row")
    if len(rows) != expected_rows:
        raise ValueError(f"table 45 yielded {len(rows)} optional IE rows; expected {expected_rows}")
    if rows[0]["name"] != expected_first_name or rows[-1]["name"] != expected_last_name:
        raise ValueError(f"table 45 boundary rows differ: {rows[0]['name']!r} ... {rows[-1]['name']!r}")
    return rows

def extract_rows_from_docx(source, config):
    try:
        from docx import Document
    except ImportError as exc:
        raise RuntimeError("python-docx is required; install requirements-nas-spec.txt") from exc
    document = Document(str(source))
    table_index = config["table_index"]
    if len(document.tables) <= table_index:
        raise ValueError(f"pinned DOCX has {len(document.tables)} tables; table index {table_index} unavailable")
    table = document.tables[table_index]
    return parse_table_rows(
        [[cell.text for cell in row.cells] for row in table.rows],
        expected_rows=config["expected_optional_ie_rows"],
        expected_first_name=config["expected_first_name"],
        expected_last_name=config["expected_last_name"],
    )

def generate(source, output):
    source = ensure_source_outside_repo(source)
    output = ensure_output_outside_repo(output)
    if source == output:
        raise ValueError("fixture output must not overwrite source DOCX")
    source_meta, config = load_config()
    digest = verify_source_sha256(source, source_meta["sha256"])
    rows = extract_rows_from_docx(source, config)
    result = {
        "fixture_version": 1,
        "specification": "3GPP TS 24.501 V19.6.2",
        "source": {"kind": "OpenAMSM pinned upstream snapshot", "file_name": source.name,
                   "sha256": digest, "table_index": config["table_index"]},
        "message": "PDU SESSION MODIFICATION REQUEST",
        "rows": rows,
        "generated_by": "scripts/generate_nas_spec_fixture.py",
        "local_only": True,
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return result

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-docx", default=os.environ.get("CA_NAS_SPEC_SOURCE_DOCX"))
    parser.add_argument("--output", required=True)
    args = parser.parse_args(argv)
    if not args.source_docx:
        parser.error("provide --source-docx or set CA_NAS_SPEC_SOURCE_DOCX")
    try:
        result = generate(Path(args.source_docx), Path(args.output))
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(f"OK: generated {len(result['rows'])} local-only rows from sha256:{result['source']['sha256']}")
    print(f"output: {Path(args.output).expanduser().resolve()}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
