from __future__ import annotations
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import generate_nas_spec_fixture as fixture  # noqa: E402

HEADER = ["IEI", "Information Element", "Type/Reference", "Presence", "Format", "Length"]
MANDATORY_ROWS = [
    ["", "Extended protocol discriminator", "Extended protocol discriminator 9.2", "M", "V", "1"],
    ["", "PDU session ID", "PDU session identity 9.4", "M", "V", "1"],
    ["", "PTI", "Procedure transaction identity 9.6", "M", "V", "1"],
    ["", "PDU SESSION MODIFICATION REQUEST message identity", "Message type 9.7", "M", "V", "1"],
]
EXPECTATIONS = dict(
    expected_mandatory_rows=4,
    expected_optional_rows=17,
    expected_total_rows=21,
    expected_first_mandatory_name="Extended protocol discriminator",
    expected_last_mandatory_name="PDU SESSION MODIFICATION REQUEST message identity",
    expected_first_name="IE 1",
    expected_last_name="IE 17",
)


def optional_rows(count=17):
    return [[f"{i + 1:02X}", f"IE {i + 1}", f"IE type 9.11.4.{i + 1}", "O", "TLV", "3"] for i in range(count)]


def raw_table(*, mandatory=None, optional=17):
    mandatory = MANDATORY_ROWS if mandatory is None else mandatory
    return [HEADER] + mandatory + optional_rows(optional)


class NasSpecFixtureGeneratorTests(unittest.TestCase):
    def test_extracts_all_message_rows(self):
        rows = fixture.parse_table_rows(raw_table(), **EXPECTATIONS)
        self.assertEqual(len(rows), 21)
        self.assertEqual(sum(1 for row in rows if row["presence"] == "M"), 4)
        self.assertEqual(sum(1 for row in rows if row["presence"] == "O"), 17)
        self.assertEqual(rows[0]["name"], "Extended protocol discriminator")
        self.assertEqual(rows[-1]["name"], "IE 17")
        self.assertEqual(rows[-1]["presence"], "O")

    def test_rejects_unexpected_total_row_count(self):
        with self.assertRaisesRegex(ValueError, "IE rows; expected 21"):
            fixture.parse_table_rows(raw_table(optional=16), **EXPECTATIONS)

    def test_rejects_unexpected_mandatory_row_count(self):
        with self.assertRaisesRegex(ValueError, "mandatory IE rows"):
            fixture.parse_table_rows(
                raw_table(mandatory=MANDATORY_ROWS[:3], optional=18), **EXPECTATIONS
            )

    def test_rejects_missing_header_row(self):
        with self.assertRaisesRegex(ValueError, "header row"):
            fixture.parse_table_rows(raw_table()[1:], **EXPECTATIONS)

    def test_rejects_empty_mandatory_iei_typing(self):
        bad = [list(row) for row in MANDATORY_ROWS]
        bad[0][0] = "28"
        with self.assertRaisesRegex(ValueError, "mandatory row"):
            fixture.parse_table_rows(raw_table(mandatory=bad), **EXPECTATIONS)

    def test_rejects_wrong_source_hash(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "bad.docx"
            source.write_bytes(b"not pinned")
            with self.assertRaisesRegex(ValueError, "sha256 mismatch"):
                fixture.verify_source_sha256(source, "0" * 64)

    def test_refuses_repository_output_path(self):
        with self.assertRaisesRegex(ValueError, "outside the repository"):
            fixture.ensure_output_outside_repo(ROOT / "fixture.json")

    def test_refuses_repository_source_path(self):
        with self.assertRaisesRegex(ValueError, "outside the repository"):
            fixture.ensure_source_outside_repo(ROOT / "source.docx")


if __name__ == "__main__":
    unittest.main()
