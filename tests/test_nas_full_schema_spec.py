from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERIFIER = ROOT / "scripts/verify_nas_full_schema.py"
# The full-schema verifier needs the official TS 24.501 V19.6.2 DOCX; the older
# 0xC9 fixture comparison uses CA_NAS_SPEC_SOURCE_DOCX with a different,
# chapters-8-9 snapshot. Separate variables let both run in one test process.
SPEC_SOURCE_ENV = "CA_NAS_FULL_SPEC_DOCX"


class NasFullSchemaSpecVerifierTests(unittest.TestCase):
    """Independent specification verification of the full NAS schema.

    The DOCX-backed comparison requires the hash-pinned external 3GPP TS
    24.501 V19.6.2 document and is skipped in CI when the source is not
    provisioned. The verifier reads the DOCX directly with python-docx and
    writes no specification extract into the repository.
    """

    @unittest.skipUnless(
        os.environ.get(SPEC_SOURCE_ENV),
        "requires CA_NAS_FULL_SPEC_DOCX pointing to the hash-pinned official TS 24.501 V19.6.2 DOCX",
    )
    def test_verifier_passes_against_pinned_docx(self):
        source = os.environ[SPEC_SOURCE_ENV]
        completed = subprocess.run(
            [sys.executable, str(VERIFIER), "--docx", source],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        output = completed.stdout + "\n" + completed.stderr
        self.assertEqual(completed.returncode, 0, output)
        self.assertIn("SUMMARY checks:", output)
        self.assertIn("SUMMARY checks: PASS=10017 FAIL=0 SKIP=73 PARTIAL=0", output)
        self.assertIn("FAIL=0", output)
        self.assertIn("FAIL (0):", output)
        self.assertIn("IE classification:", output)
        self.assertIn("'structure_status': {'complete': 177, 'partial': 0}", output)
        self.assertIn("'partial': 0", output)
        self.assertIn("PARTIAL=0", output)
        self.assertIn("source docx sha256: b21fa8f20e939067a338f85c9375179d5f6cd1c9368c395232c5e8bcae819eaa", output)
        self.assertIn("Per-group check counts:", output)

    def test_rejects_unpinned_docx(self):
        with tempfile.TemporaryDirectory(prefix="ca-nas-full-spec-") as directory:
            fake_docx = Path(directory) / "not-the-pinned.docx"
            fake_docx.write_bytes(b"not the pinned official TS 24.501 DOCX")
            completed = subprocess.run(
                [sys.executable, str(VERIFIER), "--docx", str(fake_docx)],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
            )
            self.assertEqual(completed.returncode, 2)
            self.assertIn("sha256 mismatch", completed.stderr)

    def test_refuses_report_path_inside_repository(self):
        inside = ROOT / "packages/ca/protocol/nas/v1/evidence/should-not-exist.json"
        completed = subprocess.run(
            [
                sys.executable,
                str(VERIFIER),
                "--docx",
                str(ROOT / "README.md"),
                "--report",
                str(inside),
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        self.assertEqual(completed.returncode, 2)
        self.assertIn("outside the repository", completed.stderr)
        self.assertFalse(inside.exists())


if __name__ == "__main__":
    unittest.main()
