from __future__ import annotations

import hashlib
import importlib.util
import tempfile
import unittest
import zipfile
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
PACKAGE_ROOT = ROOT / "packages/ca/3gpp/5gc/r19/sm-lifecycle"
STANDARD = PACKAGE_ROOT / "standard"
LOCK_PATH = PACKAGE_ROOT / "source.lock.yaml"
LOCK_SCHEMA_PATH = ROOT / "contracts/source-bundle-lock.schema.yaml"

SPEC = importlib.util.spec_from_file_location(
    "r19_source_audit", ROOT / "scripts/audit_r19_sbi_source.py"
)
AUDIT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AUDIT)

BUNDLE_SPEC = importlib.util.spec_from_file_location(
    "source_bundle", ROOT / "scripts/source_bundle.py"
)
SOURCE_BUNDLE = importlib.util.module_from_spec(BUNDLE_SPEC)
BUNDLE_SPEC.loader.exec_module(SOURCE_BUNDLE)


class SourceBundleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lock = yaml.safe_load(LOCK_PATH.read_text(encoding="utf-8"))
        cls.manifest = yaml.safe_load(
            (PACKAGE_ROOT / "manifest.yaml").read_text(encoding="utf-8")
        )

    def test_source_lock_matches_published_v1_schema(self):
        schema = yaml.safe_load(LOCK_SCHEMA_PATH.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        Draft202012Validator(schema).validate(self.lock)
        self.assertEqual(self.lock["source_bundle_version"], 1)
        self.assertEqual(self.lock["bundle"]["id"], self.manifest["package"]["id"])
        self.assertEqual(self.lock["bundle"]["version"], self.manifest["package"]["version"])

    def test_all_source_files_match_git_blob_and_byte_length(self):
        for entry in self.lock["files"]:
            raw = (PACKAGE_ROOT / entry["path"]).read_bytes()
            self.assertEqual(len(raw), entry["byte_length"], entry["path"])
            blob = b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw
            self.assertEqual(hashlib.sha1(blob).hexdigest(), entry["git_blob_sha1"], entry["path"])

    def test_source_lock_does_not_add_digest_or_signature_fields(self):
        forbidden = {"sha256", "digest", "package_hash", "package_digest", "signature"}

        def walk(value):
            if isinstance(value, dict):
                for key, child in value.items():
                    self.assertNotIn(key.lower(), forbidden)
                    walk(child)
            elif isinstance(value, list):
                for child in value:
                    walk(child)

        walk(self.lock)

    def test_rat_type_matches_cr_0722_rev1_shape(self):
        common = yaml.safe_load(
            (STANDARD / "TS29571_CommonData.yaml").read_bytes()
        )
        rat = common["components"]["schemas"]["RatType"]
        branches = rat["anyOf"]
        self.assertEqual(len(branches), 2)
        self.assertEqual(branches[0]["type"], "string")
        self.assertIn("HSPA_EVOLUTION", branches[0]["enum"])
        self.assertTrue(all(isinstance(value, str) for value in branches[0]["enum"]))
        self.assertEqual(branches[1], {"type": "string"})

    def test_three_selected_lifecycle_closures(self):
        report = AUDIT.SourceAuditor(STANDARD).audit(
            "TS 29.571 V19.7.0+ (CA RatType overlay)", lifecycle="all"
        )
        self.assertEqual(report["status"], "STRUCTURE_OK_NOT_QUALIFIED")
        self.assertEqual(report["rat_type"], "STRUCTURE_OK_NOT_QUALIFIED")
        self.assertEqual(report["rat_type_blocked_roots"], [])
        self.assertEqual(report["union_component_count"], 119)
        self.assertEqual(report["union_file_count"], 4)
        for lifecycle in ("create", "modify", "release"):
            root = report["roots"][lifecycle]
            self.assertTrue(root["closure_complete"], lifecycle)
            self.assertEqual(root["errors"], [], lifecycle)
            self.assertEqual(root["status"], "STRUCTURE_OK_NOT_QUALIFIED", lifecycle)
        self.assertEqual(report["product_acceptance"], "NOT_RUN")

    def test_source_bundle_archive_is_deterministic_and_consumer_scoped(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = Path(tmp) / "first.zip"
            second = Path(tmp) / "second.zip"
            SOURCE_BUNDLE.build_source_bundle(PACKAGE_ROOT, self.manifest, first)
            SOURCE_BUNDLE.build_source_bundle(PACKAGE_ROOT, self.manifest, second)
            self.assertEqual(first.read_bytes(), second.read_bytes())
            expected = {"source.lock.yaml"} | {
                item["path"] for item in self.manifest["files"]
            }
            with zipfile.ZipFile(first) as archive:
                self.assertEqual(set(archive.namelist()), expected)
                self.assertNotIn("manifest.yaml", archive.namelist())
                for entry in self.lock["files"]:
                    self.assertEqual(
                        archive.read(entry["path"]),
                        (PACKAGE_ROOT / entry["path"]).read_bytes(),
                    )
                info = archive.getinfo("source.lock.yaml")
                self.assertEqual(info.date_time, (1980, 1, 1, 0, 0, 0))
                self.assertEqual(info.extra, b"")


if __name__ == "__main__":
    unittest.main()
