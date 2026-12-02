"""Regression tests for CA Schemas publication safety gates."""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ReleaseGuardTests(unittest.TestCase):
    def test_candidate_and_excluded_packages_are_not_released(self):
        # A passing Registry CI job and an uploaded candidate artifact are not
        # authorization for an immutable GitHub Release.
        tags = (
            "schema-3gpp-5gc-sm-lifecycle-r19-v0.1.0",
            "schema-ca-3gpp-5gc-sm-lifecycle-r19-v0.1.0",
            "schema-openamsm-mas-owner-contracts-v1.6.0",
            "schema-ca-3gpp-nsmf-pdusession-capabilities-r19-v0.1.0",
            "schema-ca-3gpp-nnrf-nfmanagement-capabilities-r19-v0.1.0",
            "schema-ca-3gpp-namf-communication-capabilities-r19-v0.1.0",
        )
        for index, tag in enumerate(tags):
            with self.subTest(tag=tag), tempfile.TemporaryDirectory() as tmp:
                result = subprocess.run(
                    [
                        sys.executable,
                        str(ROOT / "scripts" / "package_release.py"),
                        "--tag",
                        tag,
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
                expected = (
                    "found 0" if index < 3 else
                    "Refusing release: package.status is not released"
                )
                self.assertIn(expected, output)
                self.assertEqual(list(Path(tmp).glob("*.zip")), [])

if __name__ == "__main__":
    unittest.main()
