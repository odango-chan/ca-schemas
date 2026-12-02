"""Rights clearance rules (docs/sign-off-dossiers.md item 4).

``not-applicable`` must not become a way to release third-party content, so the relief is
narrow: it needs a ``ca-authored`` class in **both** the manifest and the source lock.
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from rights import rights_clearance  # noqa: E402


def manifest(rights_status, source_status="ca-authored", release_enabled=True):
    return {
        "package": {"id": "ca.test.sample", "version": "0.1.0", "status": "released"},
        "publication": {
            "release_enabled": release_enabled,
            "rights_status": rights_status,
            "license": "Apache-2.0",
        },
        "source": {"status": source_status},
    }


def lock(kind="ca-authored", package_id="ca.test.sample", version="0.1.0"):
    return {
        "package": {"id": package_id, "version": version, "snapshot_id": "ca-test-sample-20261203"},
        "source": {"kind": kind},
    }


class RightsClearanceTests(unittest.TestCase):
    def test_approved_is_allowed(self):
        allowed, reason = rights_clearance(manifest("approved"), lock("upstream-pinned"))
        self.assertTrue(allowed, reason)

    def test_review_required_is_refused(self):
        allowed, reason = rights_clearance(manifest("review-required"), lock())
        self.assertFalse(allowed)
        self.assertIn("review-required", reason)

    def test_blocked_is_refused(self):
        allowed, _ = rights_clearance(manifest("blocked"), lock())
        self.assertFalse(allowed)

    def test_not_applicable_with_both_readings_ca_authored_is_allowed(self):
        allowed, reason = rights_clearance(manifest("not-applicable"), lock("ca-authored"))
        self.assertTrue(allowed, reason)

    def test_not_applicable_with_a_third_party_manifest_class_is_refused(self):
        # The relief must not cover specification-derived or owner-supplied content.
        for klass in ("provenance-recorded", "upstream-pinned", "derived", "owner-supplied"):
            with self.subTest(manifest_class=klass):
                allowed, reason = rights_clearance(manifest("not-applicable", klass), lock())
                self.assertFalse(allowed)
                self.assertIn(klass, reason)

    def test_not_applicable_with_a_third_party_lock_kind_is_refused(self):
        # This is the real mismatch shape: manifest says ca-authored, lock records provenance.
        for kind in ("upstream-pinned", "provenance-recorded", "derived", "owner-supplied"):
            with self.subTest(lock_kind=kind):
                allowed, reason = rights_clearance(manifest("not-applicable"), lock(kind))
                self.assertFalse(allowed)
                self.assertIn(kind, reason)

    def test_not_applicable_without_a_lock_is_refused(self):
        allowed, reason = rights_clearance(manifest("not-applicable"), None)
        self.assertFalse(allowed)
        self.assertIn("no usable source lock", reason)

    def test_lock_from_another_package_is_refused(self):
        # The cheapest way to fake corroboration: copy a ca-authored lock from elsewhere.
        allowed, reason = rights_clearance(
            manifest("not-applicable"), lock(package_id="ca.shared.artifact-slots")
        )
        self.assertFalse(allowed)
        self.assertIn("another package cannot corroborate", reason)

    def test_lock_version_mismatch_is_refused(self):
        allowed, reason = rights_clearance(manifest("not-applicable"), lock(version="9.9.9"))
        self.assertFalse(allowed)
        self.assertIn("version", reason)

    def test_malformed_inputs_refuse_instead_of_raising(self):
        # Fail closed with a reason, not a traceback.
        cases = [
            None,
            {},
            {"publication": "not-a-mapping"},
            {"publication": {"rights_status": "not-applicable"}, "source": "not-a-mapping"},
            {"publication": {"rights_status": "not-applicable"}, "package": "nope"},
        ]
        for case in cases:
            for bad_lock in (None, [], "", {"source": "nope"}, {"package": []}):
                with self.subTest(manifest=case, lock=bad_lock):
                    allowed, reason = rights_clearance(case, bad_lock)
                    self.assertFalse(allowed)

    def test_unknown_status_is_refused(self):
        allowed, _ = rights_clearance(manifest("something-else"), lock())
        self.assertFalse(allowed)


class RepositoryRightsClearanceTests(unittest.TestCase):
    """The real packages must land where the dossiers say they do."""

    def setUp(self):
        import yaml

        self.yaml = yaml

    def _load(self, package_dir: str):
        base = ROOT / package_dir
        manifest = self.yaml.safe_load((base / "manifest.yaml").read_text(encoding="utf-8"))
        lock_path = base / "source.lock.yaml"
        lock = self.yaml.safe_load(lock_path.read_text(encoding="utf-8")) if lock_path.is_file() else None
        return manifest, lock

    def test_the_three_inventories_clear_because_they_are_ca_authored_only(self):
        for package_dir in (
            "packages/ca/3gpp/nsmf-pdusession/r19-capabilities",
            "packages/ca/3gpp/nnrf-nfmanagement/r19-capabilities",
            "packages/ca/3gpp/namf-communication/r19-capabilities",
        ):
            with self.subTest(package=package_dir):
                manifest, lock = self._load(package_dir)
                self.assertEqual(manifest["publication"]["rights_status"], "not-applicable")
                allowed, reason = rights_clearance(manifest, lock)
                self.assertTrue(allowed, reason)

    def test_provenance_packages_still_need_approval(self):
        # Both declare review-required today, so they must stay refused without a decision.
        for package_dir in (
            "packages/ca/codec/nas-5gsm-release-request-read",
            "packages/ca/shared/artifact-slots",
        ):
            with self.subTest(package=package_dir):
                manifest, lock = self._load(package_dir)
                self.assertEqual(manifest["publication"]["rights_status"], "review-required")
                allowed, _ = rights_clearance(manifest, lock)
                self.assertFalse(allowed)

    def test_artifact_slots_mismatch_would_be_caught(self):
        # It declares provenance-recorded in the manifest; if the declaration alone were used the
        # lock would still refuse. This test pins the reason the rule reads both places.
        manifest, lock = self._load("packages/ca/shared/artifact-slots")
        self.assertEqual(manifest["source"]["status"], "provenance-recorded")
        self.assertEqual(lock["source"]["kind"], "ca-authored")
        forced = dict(manifest)
        forced["publication"] = dict(manifest["publication"], rights_status="not-applicable")
        allowed, reason = rights_clearance(forced, lock)
        self.assertFalse(allowed, "manifest provenance class must refuse even with a ca-authored lock")
        self.assertIn("provenance-recorded", reason)


if __name__ == "__main__":
    unittest.main()
