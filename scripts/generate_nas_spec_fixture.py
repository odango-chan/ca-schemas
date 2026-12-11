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

def locate_table(document, caption):
    """Locate the table whose immediately preceding paragraph is the caption."""
    # Imported lazily so that importing this module (for example from
    # tests/test_nas_spec_fixture.py in CI) does not require the optional
    # python-docx dependency; only actual DOCX extraction does.
    from docx.oxml.ns import qn
    from docx.table import Table
    from docx.text.paragraph import Paragraph

    last_paragraph = ""
    for child in document.element.body.iterchildren():
        if child.tag == qn("w:p"):
            text = " ".join(Paragraph(child, document).text.split())
            if text:
                last_paragraph = text
        elif child.tag == qn("w:tbl"):
            if last_paragraph.startswith(caption):
                return Table(child, document)
            last_paragraph = ""
    raise ValueError(f"no table found whose caption starts with {caption!r}")

def parse_table_rows(
    raw_rows,
    *,
    expected_mandatory_rows,
    expected_optional_rows,
    expected_total_rows,
    expected_first_mandatory_name,
    expected_last_mandatory_name,
    expected_first_name,
    expected_last_name,
):
    rows = []
    header_seen = False
    for row_number, raw_cells in enumerate(raw_rows, start=1):
        cells = normalize_cells(raw_cells)
        if len(cells) < 6:
            continue
        if not header_seen:
            if cells[0] == "IEI" and cells[1] == "Information Element":
                header_seen = True
            continue
        if len(cells) != 6:
            raise ValueError(f"table row {row_number} has {len(cells)} cells; expected exactly 6")
        iei, name, reference, presence, fmt, length = cells
        if presence not in {"M", "O"}:
            raise ValueError(f"unexpected presence {presence!r} in table row {row_number}")
        if fmt not in {"V", "TV", "TLV", "TLV-E"}:
            raise ValueError(f"unsupported NAS format: {fmt!r}")
        if not all((name, reference, length)):
            raise ValueError(f"table row {row_number} is missing a required cell")
        if not re.search(r"\d+(?:\.\d+)+$", reference):
            raise ValueError(f"unrecognized Type/Reference: {reference!r}")
        if presence == "M" and iei:
            raise ValueError(f"mandatory row {row_number} unexpectedly has IEI {iei!r}")
        if presence == "O" and not iei:
            raise ValueError(f"optional row {row_number} has no IEI")
        name = re.sub(r"\s*\([^)]*\)", "", name).strip()
        rows.append(
            {
                "iei": iei,
                "name": name,
                "reference": reference,
                "presence": presence,
                "format": fmt,
                "length": length,
            }
        )
    if not header_seen:
        raise ValueError("table header row (IEI | Information Element | ...) not found")
    if len(rows) != expected_total_rows:
        raise ValueError(
            f"table yielded {len(rows)} IE rows; expected {expected_total_rows}"
        )
    mandatory = [row for row in rows if row["presence"] == "M"]
    optional = [row for row in rows if row["presence"] == "O"]
    if len(mandatory) != expected_mandatory_rows:
        raise ValueError(
            f"table yielded {len(mandatory)} mandatory IE rows; expected {expected_mandatory_rows}"
        )
    if len(optional) != expected_optional_rows:
        raise ValueError(
            f"table yielded {len(optional)} optional IE rows; expected {expected_optional_rows}"
        )
    if rows[: len(mandatory)] != mandatory:
        raise ValueError("mandatory IE rows are not the leading rows of the table")
    if mandatory[0]["name"] != expected_first_mandatory_name:
        raise ValueError(f"first mandatory row differs: {mandatory[0]['name']!r}")
    if mandatory[-1]["name"] != expected_last_mandatory_name:
        raise ValueError(f"last mandatory row differs: {mandatory[-1]['name']!r}")
    if optional[0]["name"] != expected_first_name or optional[-1]["name"] != expected_last_name:
        raise ValueError(
            f"optional boundary rows differ: {optional[0]['name']!r} ... {optional[-1]['name']!r}"
        )
    return rows

def extract_rows_from_docx(source, config):
    try:
        from docx import Document
    except ImportError as exc:  # pragma: no cover - guarded by the CLI error path
        raise RuntimeError("python-docx is required; install requirements-nas-spec.txt") from exc
    document = Document(str(source))
    table = locate_table(document, config["table_caption"])
    return parse_table_rows(
        [[cell.text for cell in row.cells] for row in table.rows],
        expected_mandatory_rows=config["expected_mandatory_rows"],
        expected_optional_rows=config["expected_optional_ie_rows"],
        expected_total_rows=config["expected_total_rows"],
        expected_first_mandatory_name=config["expected_first_mandatory_name"],
        expected_last_mandatory_name=config["expected_last_mandatory_name"],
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
        "fixture_version": 2,
        "specification": "3GPP TS 24.501 V19.6.2",
        "source": {
            "kind": "OpenAMSM pinned upstream snapshot",
            "file_name": source.name,
            "sha256": digest,
            "table_caption": config["table_caption"],
        },
        "message": "PDU SESSION MODIFICATION REQUEST",
        "counts": {
            "total": len(rows),
            "mandatory": sum(1 for row in rows if row["presence"] == "M"),
            "optional": sum(1 for row in rows if row["presence"] == "O"),
        },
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
