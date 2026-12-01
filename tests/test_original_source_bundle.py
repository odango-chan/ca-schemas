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
PACKAGE_ROOT = ROOT / "packages/3gpp/5gc/r19/sm-lifecycle"
LOCK_PATH = PACKAGE_ROOT / "source.lock.yaml"
LOCK_SCHEMA_PATH = ROOT / "contracts/source-bundle-lock.schema.yaml"

SPEC = importlib.util.spec_from_file_location("source_bundle", ROOT / "scripts/source_bundle.py")
SOURCE_BUNDLE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(SOURCE_BUNDLE)


class Original3GPPBundleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lock = yaml.safe_load(LOCK_PATH.read_text(encoding="utf-8"))
        cls.manifest = yaml.safe_load((PACKAGE_ROOT / "manifest.yaml").read_text(encoding="utf-8"))

    def test_original_source_lock_is_valid_and_has_no_overlay(self):
        schema = yaml.safe_load(LOCK_SCHEMA_PATH.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        Draft202012Validator(schema).validate(self.lock)
        self.assertEqual(self.lock["bundle"]["id"], "3gpp.5gc.sm-lifecycle.r19")
        self.assertEqual(self.lock["overlay"]["kind"], "none")
        self.assertEqual(self.lock["validation"]["rat_type_profile"], "not_applicable")
        self.assertFalse(self.lock["bundle"]["official_upstream_claim"])

    def test_all_files_are_byte_identical_to_the_pinned_original(self):
        for item in self.lock["files"]:
            raw = (PACKAGE_ROOT / item["path"]).read_bytes()
            self.assertEqual(len(raw), item["byte_length"], item["path"])
            blob = b"blob " + str(len(raw)).encode("ascii") + bytes([0]) + raw
            self.assertEqual(hashlib.sha1(blob).hexdigest(), item["git_blob_sha1"])
            self.assertEqual(item["git_blob_sha1"], item["base_git_blob_sha1"])
            self.assertEqual(item["relation"], "byte-identical-to-pinned-base")

    def test_original_bundle_keeps_the_known_rattype_source_limitation(self):
        common = yaml.safe_load(
            (PACKAGE_ROOT / "standard/TS29571_CommonData.yaml").read_bytes()
        )
        rat = common["components"]["schemas"]["RatType"]
        self.assertEqual(len(rat["anyOf"]), 1)
        self.assertIn({"HSPA_EVOLUTION        - type": "string"}, rat["anyOf"][0]["enum"])
        self.assertEqual(self.lock["overlay"]["kind"], "none")

    def test_original_consumer_archive_is_deterministic_and_excludes_registry_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = Path(tmp) / "first.zip"
            second = Path(tmp) / "second.zip"
            SOURCE_BUNDLE.build_source_bundle(PACKAGE_ROOT, self.manifest, first)
            SOURCE_BUNDLE.build_source_bundle(PACKAGE_ROOT, self.manifest, second)
            self.assertEqual(first.read_bytes(), second.read_bytes())
            expected = {"source.lock.yaml"} | {item["path"] for item in self.manifest["files"]}
            with zipfile.ZipFile(first) as archive:
                self.assertEqual(set(archive.namelist()), expected)
                self.assertNotIn("manifest.yaml", archive.namelist())


if __name__ == "__main__":
    unittest.main()
