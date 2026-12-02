"""Item 6 catalog integrity: a standard operation must be claimed by exactly one inventory.

Two inventories claiming the same ``standardRef`` would double-count the catalog while every
per-package count still looked correct, so the check is enforced across packages.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VALIDATOR = ROOT / "scripts" / "validate_registry.py"


def refresh_lock_identity(payload: Path) -> None:
    """Recompute the package lock's byte_length / git_blob_sha1 for one edited payload.

    The lock is machine-owned data, so it is round-tripped through YAML rather than
    hand-edited: string surgery on the sequence layout kept corrupting the block structure.
    """
    import hashlib

    import yaml

    lock_path = payload.parent / "source.lock.yaml"
    data = payload.read_bytes()
    blob = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
    lock = yaml.safe_load(lock_path.read_text(encoding="utf-8"))
    updated = False
    for entry in lock.get("files", []):
        if str(entry.get("path")) == payload.name:
            entry["byte_length"] = len(data)
            entry["git_blob_sha1"] = blob
            updated = True
    assert updated, f"{payload.name} is not listed in {lock_path.name}"
    lock_path.write_text(
        yaml.safe_dump(lock, sort_keys=False, allow_unicode=True),
        encoding="utf-8",
    )


def run_validator(cwd: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(cwd / "scripts" / "validate_registry.py")],
        cwd=str(cwd),
        capture_output=True,
        text=True,
    )


class StandardRefUniquenessTests(unittest.TestCase):
    def test_repository_has_no_duplicate_standard_refs(self):
        result = run_validator(ROOT)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("standardRef uniqueness", result.stdout)

    def test_duplicate_standard_ref_across_packages_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            probe = Path(tmp) / "repo"
            shutil.copytree(
                ROOT,
                probe,
                ignore=shutil.ignore_patterns(".git", "dist", "dist2", "__pycache__"),
            )
            inventories = sorted(probe.glob("packages/**/capability-inventory.yaml"))
            self.assertGreaterEqual(len(inventories), 2, "need two inventories to cross the gate")
            donor, victim = inventories[0], inventories[1]

            donor_text = donor.read_text(encoding="utf-8")
            marker = "standardRef: "
            start = donor_text.find(marker)
            self.assertGreater(start, 0)
            end = donor_text.find("\n", start)
            donor_ref = donor_text[start + len(marker):end].strip().strip("'\"")
            self.assertTrue(donor_ref, "donor inventory must carry a standardRef")

            victim_text = victim.read_text(encoding="utf-8")
            self.assertNotIn(donor_ref, victim_text, "fixture must start without the duplicate")
            newline = "\r\n" if "\r\n" in victim_text else "\n"
            # Append the donor's identity to the victim inventory under a fresh list entry,
            # quoting it the same way the payloads already do.
            victim.write_bytes(
                (
                    victim_text.rstrip("\r\n")
                    + newline
                    + "duplicateProbe:"
                    + newline
                    + "  - standardRef: '"
                    + donor_ref
                    + "'"
                    + newline
                ).encode("utf-8")
            )
            # Keep the byte identity honest, otherwise the identity check fails first and the
            # uniqueness gate is never reached: recompute the lock's entry for this file.
            refresh_lock_identity(victim)

            result = run_validator(probe)
            self.assertNotEqual(result.returncode, 0, "duplicate standardRef must fail the registry")
            combined = result.stdout + result.stderr
            self.assertIn("standardRef claimed by two packages", combined)
            self.assertIn(donor_ref, combined)

    def test_single_claim_is_accepted(self):
        # Guard against a gate that rejects everything: the untouched repository passes,
        # and every inventory that owns refs still contributes them.
        result = run_validator(ROOT)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn("standardRef claimed by two packages", result.stdout + result.stderr)

    def test_non_string_standard_ref_is_rejected(self):
        # A malformed claim must fail rather than be skipped silently, otherwise the gate
        # could be walked past with a value it never compares.
        with tempfile.TemporaryDirectory() as tmp:
            probe = Path(tmp) / "repo"
            shutil.copytree(
                ROOT,
                probe,
                ignore=shutil.ignore_patterns(".git", "dist", "dist2", "__pycache__"),
            )
            victim = sorted(probe.glob("packages/**/capability-inventory.yaml"))[1]
            newline = "\r\n" if "\r\n" in victim.read_text(encoding="utf-8") else "\n"
            victim.write_bytes(
                (
                    victim.read_text(encoding="utf-8").rstrip("\r\n")
                    + newline
                    + "badProbe:"
                    + newline
                    + "  - standardRef: 12345"
                    + newline
                ).encode("utf-8")
            )
            refresh_lock_identity(victim)
            result = run_validator(probe)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("standardRef must be a string", result.stdout + result.stderr)

    def test_inventory_missing_its_declared_document_is_rejected(self):
        # Without a declared document there is nothing to compare the refs against, so the
        # agreement gate must fail rather than silently check nothing.
        with tempfile.TemporaryDirectory() as tmp:
            probe = _copy_repo(tmp)
            payload = sorted(probe.glob("packages/**/capability-inventory.yaml"))[1]
            text = payload.read_text(encoding="utf-8")
            self.assertIn("openapiFile:", text)
            line = next(ln for ln in text.splitlines() if "openapiFile:" in ln)
            _rewrite_payload(payload, line + "\n", "")
            result = run_validator(probe)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("does not declare metadata.standard", result.stdout + result.stderr)

    def test_mistyped_kind_cannot_hide_a_payload(self):
        # Changing the kind used to remove the payload from both gates while PASS still
        # claimed they ran. A contract document that carries claims must be an inventory.
        with tempfile.TemporaryDirectory() as tmp:
            probe = _copy_repo(tmp)
            payload = sorted(probe.glob("packages/**/capability-inventory.yaml"))[0]
            _rewrite_payload(payload, "kind: CapabilityInventory", "kind: CapabilityInventoryX")
            result = run_validator(probe)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("both inventory gates would skip it", result.stdout + result.stderr)

    def test_renamed_claim_key_is_rejected(self):
        # A renamed key would be skipped by the collector, so the claim would go unchecked.
        with tempfile.TemporaryDirectory() as tmp:
            probe = _copy_repo(tmp)
            payload = sorted(probe.glob("packages/**/capability-inventory.yaml"))[0]
            _rewrite_payload(payload, "standardRef:", "standard_ref:")
            result = run_validator(probe)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("instead of standardRef", result.stdout + result.stderr)

    def test_gate_fails_when_no_inventory_is_found(self):
        # Selection is by declared kind and the PASS line counts what it checked, so a tree
        # with no inventories must fail rather than print PASS having checked nothing.
        with tempfile.TemporaryDirectory() as tmp:
            probe = _copy_repo(tmp)
            for payload in sorted(probe.glob("packages/**/capability-inventory.yaml")):
                _rewrite_payload(payload, "kind: CapabilityInventory", "kind: Other")
            result = run_validator(probe)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("both inventory gates would skip it", result.stdout + result.stderr)


def _copy_repo(tmp: str) -> Path:
    probe = Path(tmp) / "repo"
    shutil.copytree(
        ROOT,
        probe,
        ignore=shutil.ignore_patterns(".git", "dist", "dist2", "__pycache__"),
    )
    return probe


def _rewrite_payload(payload: Path, old: str, new: str) -> None:
    text = payload.read_text(encoding="utf-8")
    assert old in text, f"{payload.name} does not contain {old!r}"
    payload.write_bytes(text.replace(old, new, 1).encode("utf-8"))
    refresh_lock_identity(payload)


class InventoryDocumentAgreementTests(unittest.TestCase):
    """An inventory must not file another document's (or version's) operations under its name."""

    def test_every_standard_ref_names_the_declared_document_and_version(self):
        result = run_validator(ROOT)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("inventory document/version agreement", result.stdout)

    def test_wrong_document_in_standard_ref_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            probe = _copy_repo(tmp)
            victim = sorted(probe.glob("packages/**/capability-inventory.yaml"))[1]
            text = victim.read_text(encoding="utf-8")
            marker = "3gpp:TS29510_Nnrf_NFManagement@"
            self.assertIn(marker, text)
            # File the Nnrf operation under the Nsmf document's identity.
            _rewrite_payload(victim, marker, "3gpp:TS29502_Nsmf_PDUSession@")
            result = run_validator(probe)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("standardRef names", result.stdout + result.stderr)

    def test_wrong_version_in_standard_ref_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            probe = _copy_repo(tmp)
            victim = sorted(probe.glob("packages/**/capability-inventory.yaml"))[1]
            text = victim.read_text(encoding="utf-8")
            self.assertIn("@V19.6.0#", text)
            _rewrite_payload(victim, "@V19.6.0#", "@V19.5.0#")
            result = run_validator(probe)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("is version V19.5.0", result.stdout + result.stderr)

    def test_unparseable_standard_ref_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            probe = _copy_repo(tmp)
            victim = sorted(probe.glob("packages/**/capability-inventory.yaml"))[0]
            newline = "\r\n" if "\r\n" in victim.read_text(encoding="utf-8") else "\n"
            victim.write_bytes(
                (
                    victim.read_text(encoding="utf-8").rstrip("\r\n")
                    + newline
                    + "probe:"
                    + newline
                    + "  - standardRef: 'not-a-versioned-identity'"
                    + newline
                ).encode("utf-8")
            )
            refresh_lock_identity(victim)
            result = run_validator(probe)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("not a versioned 3GPP identity", result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
