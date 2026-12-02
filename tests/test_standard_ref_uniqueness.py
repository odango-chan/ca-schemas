"""Item 6 catalog integrity: a standard operation must be claimed by exactly one inventory.

Two inventories claiming the same ``standardRef`` would double-count the catalog while every
per-package count still looked correct, so the check is enforced across packages.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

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
        # Realistic mistake: one inventory is replaced by a copy of another package's claims
        # AND its declaration, so the document agreement holds and only the cross-package
        # uniqueness rule can catch the double count.
        with tempfile.TemporaryDirectory() as tmp:
            probe = _copy_repo(tmp)
            inventories = sorted(probe.glob("packages/**/capability-inventory.yaml"))
            donor, victim = inventories[0], inventories[1]

            # Realistic mistake: the victim payload is replaced by a copy of the donor's, so
            # its declaration and every claim agree with each other and only the cross-package
            # uniqueness rule can catch the double count.
            victim.write_bytes(donor.read_bytes())
            refresh_lock_identity(victim)

            result = run_validator(probe)
            self.assertNotEqual(result.returncode, 0, "duplicate standardRef must fail the registry")
            combined = result.stdout + result.stderr
            self.assertIn("standardRef claimed by two packages", combined)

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


STANDARD_ROOT = os.environ.get("CA_OPENAMSM_SOURCE_ROOT")


class StandardRefResolutionTests(unittest.TestCase):
    """A correctly-prefixed but nonexistent operation must not be countable."""

    def test_validator_reports_not_run_without_a_source_root(self):
        # The gap this closes was invisible: the validator printed PASS while never resolving.
        result = subprocess.run(
            [sys.executable, str(VALIDATOR)], cwd=str(ROOT), capture_output=True, text=True
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("RESOLUTION: NOT_RUN", result.stdout)

    @unittest.skipUnless(
        STANDARD_ROOT, "requires separately acquired pinned 3GPP source documents"
    )
    def test_every_standard_ref_resolves_against_the_pinned_snapshot(self):
        result = subprocess.run(
            [sys.executable, str(VALIDATOR), "--source-root", STANDARD_ROOT],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("RESOLUTION: PASS", result.stdout)

    @unittest.skipUnless(
        STANDARD_ROOT, "requires separately acquired pinned 3GPP source documents"
    )
    def test_phantom_operation_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            probe = _copy_repo(tmp)
            victim = sorted(probe.glob("packages/**/capability-inventory.yaml"))[1]
            text = victim.read_text(encoding="utf-8")
            marker = "3gpp:TS29510_Nnrf_NFManagement@V19.6.0#/"
            self.assertIn(marker, text)
            # Correct document and version, nonexistent operation: only resolution can tell.
            _rewrite_payload(victim, marker, marker + "paths/~1does-not-exist/")
            result = subprocess.run(
                [sys.executable, str(probe / "scripts" / "validate_registry.py"),
                 "--source-root", STANDARD_ROOT],
                cwd=str(probe),
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("standardRef does not resolve", result.stdout + result.stderr)


    @unittest.skipUnless(
        STANDARD_ROOT, "requires separately acquired pinned 3GPP source documents"
    )
    def test_pointers_that_exist_but_are_not_operations_are_rejected(self):
        # The hole this closes: landing on *any* existing node used to count as an operation,
        # so a dropped method segment (the likeliest typo) was silently accepted.
        cases = {
            "#/paths is not an operation": "3gpp:TS29510_Nnrf_NFManagement@V19.6.0#/paths",
            "#/paths/<path> drops the method": (
                "3gpp:TS29510_Nnrf_NFManagement@V19.6.0#/paths/~1nf-instances"
            ),
            "a component schema is not an operation": (
                "3gpp:TS29510_Nnrf_NFManagement@V19.6.0#/components/schemas/NFProfile"
            ),
            "a scalar leaf is not an operation": (
                "3gpp:TS29510_Nnrf_NFManagement@V19.6.0#/info/title"
            ),
        }
        for label, replacement in cases.items():
            with self.subTest(case=label), tempfile.TemporaryDirectory() as tmp:
                probe = _copy_repo(tmp)
                victim = sorted(probe.glob("packages/**/capability-inventory.yaml"))[1]
                text = victim.read_text(encoding="utf-8")
                marker = "3gpp:TS29510_Nnrf_NFManagement@V19.6.0#/"
                start = text.find(marker)
                self.assertGreater(start, 0)
                end = text.find("\n", start)
                real = text[start:end].rstrip("'").strip()
                _rewrite_payload(victim, real, replacement)
                result = subprocess.run(
                    [sys.executable, str(probe / "scripts" / "validate_registry.py"),
                     "--source-root", STANDARD_ROOT],
                    cwd=str(probe),
                    capture_output=True,
                    text=True,
                )
                self.assertNotEqual(result.returncode, 0, label)
                self.assertIn("standardRef does not resolve", result.stdout + result.stderr)

    def test_require_resolution_without_a_source_root_fails_closed(self):
        # CI must not be able to drop to string-only checking without anyone noticing.
        result = subprocess.run(
            [sys.executable, str(VALIDATOR), "--require-resolution"],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("--require-resolution needs --source-root", result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
