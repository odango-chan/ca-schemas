from __future__ import annotations
import sys
import tempfile
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import generate_nas_spec_fixture as fixture  # noqa: E402

class NasSpecFixtureGeneratorTests(unittest.TestCase):
    def test_extracts_optional_rows_after_message_type(self):
        raw = [["IEI","Information Element","Type/Reference","Presence","Format","Length"],
               ["","","Message type 9.7","M","V","1"]]
        raw += [[f"{i+1:02X}",f"IE {i+1}",f"IE type 9.11.4.{i+1}","O","TLV","3"] for i in range(17)]
        rows = fixture.parse_table_rows(raw, expected_rows=17, expected_first_name="IE 1", expected_last_name="IE 17")
        self.assertEqual(len(rows), 17)
        self.assertEqual(rows[0]["iei"], "01")
        self.assertEqual(rows[-1]["presence"], "O")

    def test_rejects_unexpected_row_count(self):
        raw = [["","","Message type 9.7","M","V","1"]]
        with self.assertRaisesRegex(ValueError, "yielded 0 optional IE rows"):
            fixture.parse_table_rows(raw, expected_rows=17, expected_first_name="IE 1", expected_last_name="IE 17")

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
