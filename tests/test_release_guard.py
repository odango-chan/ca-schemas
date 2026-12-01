"""Regression tests for CA Schemas publication safety gates."""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ReleaseGuardTests(unittest.TestCase):
    def test_r19_candidate_is_not_released(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "scripts" / "package_release.py"),
                    "--tag",
                    "schema-3gpp-5gc-sm-lifecycle-r19-v0.1.0",
                    "--output",
                    tmp,
                ],
                cwd=ROOT,
                capture_output=True,
                text=True,
                check=False,
            )
            output = result.stdout + result.stderr
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Refusing release: package.status is not released", output)
            self.assertEqual(list(Path(tmp).glob("*.zip")), [])


if __name__ == "__main__":
    unittest.main()
