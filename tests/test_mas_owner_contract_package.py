from __future__ import annotations

import hashlib
import importlib.util
import json
import tempfile
import unittest
import zipfile
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
PACKAGE_ROOT = ROOT / "packages/openamsm/mas/v1_6_0"
REGISTRY_MANIFEST = PACKAGE_ROOT / "manifest.yaml"
OWNER_MANIFEST = PACKAGE_ROOT / "manifest.json"
LOCK_PATH = PACKAGE_ROOT / "source.lock.yaml"
LOCK_SCHEMA_PATH = ROOT / "contracts/package-artifact-lock.schema.yaml"

SPEC = importlib.util.spec_from_file_location("source_bundle", ROOT / "scripts/source_bundle.py")
SOURCE_BUNDLE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(SOURCE_BUNDLE)


class MasOwnerContractPackageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry = yaml.safe_load(REGISTRY_MANIFEST.read_text(encoding="utf-8"))
        cls.lock = yaml.safe_load(LOCK_PATH.read_text(encoding="utf-8"))
        cls.owner = json.loads(OWNER_MANIFEST.read_text(encoding="utf-8"))

    def test_owner_contract_package_identity_and_source_lock(self):
        schema = yaml.safe_load(LOCK_SCHEMA_PATH.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        Draft202012Validator(schema).validate(self.lock)
        self.assertEqual(self.registry["package"]["version"], "1.6.0")
        self.assertEqual(self.lock["package"]["version"], "1.6.0")
        self.assertEqual(self.lock["source"]["product_version"], "2.8.0")
        self.assertEqual(self.lock["source"]["language_target"], "connectionagent.io/v1.6.0")
        self.assertEqual(self.lock["metadata"]["public_capabilities"], 22)
        self.assertEqual(self.lock["metadata"]["public_callables"], 22)
        self.assertEqual(self.lock["metadata"]["internal_only_callables"], 1)
        self.assertEqual(self.lock["metadata"]["not_published_legacy_operations"], 7)

    def test_owner_contract_documents_match_published_schemas(self):
        def validate(document_name, schema_name):
            document = yaml.safe_load((PACKAGE_ROOT / document_name).read_text(encoding="utf-8"))
            schema = json.loads((PACKAGE_ROOT / schema_name).read_text(encoding="utf-8"))
            Draft202012Validator.check_schema(schema)
            Draft202012Validator(schema).validate(document)
            return document

        caps = validate("capability-contracts.yaml", "publication/capability-contracts.schema.json")
        tools = validate("tool-catalog.yaml", "publication/tool-catalog.schema.json")
        guarantees = validate("evidence-guarantees.yaml", "publication/evidence-guarantees.schema.json")
        owner_schema = json.loads((PACKAGE_ROOT / "publication/manifest.schema.json").read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(owner_schema)
        Draft202012Validator(owner_schema).validate(self.owner)

        self.assertEqual(len(caps["spec"]["capabilities"]), 22)
        self.assertTrue(all(len(item["callables"]) == 1 for item in caps["spec"]["capabilities"]))
        self.assertEqual(len(tools["spec"]["contracts"]), 23)
        self.assertEqual(len(guarantees), 22)

    def test_all_owner_artifact_digests_match_the_owner_manifest(self):
        self.assertEqual(self.owner["artifactCount"], 58)
        self.assertEqual(len(self.owner["artifacts"]), 58)
        for relative, digest in self.owner["artifacts"].items():
            raw = (PACKAGE_ROOT / relative).read_bytes()
            self.assertEqual(hashlib.sha256(raw).hexdigest(), digest.removeprefix("sha256:"), relative)

    def test_owner_package_archive_is_deterministic_and_complete(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = Path(tmp) / "first.zip"
            second = Path(tmp) / "second.zip"
            SOURCE_BUNDLE.build_source_bundle(PACKAGE_ROOT, self.registry, first)
            SOURCE_BUNDLE.build_source_bundle(PACKAGE_ROOT, self.registry, second)
            self.assertEqual(first.read_bytes(), second.read_bytes())
            expected = {"source.lock.yaml"} | {item["path"] for item in self.registry["files"]}
            with zipfile.ZipFile(first) as archive:
                self.assertEqual(set(archive.namelist()), expected)
                self.assertNotIn("manifest.yaml", archive.namelist())
                self.assertIn("manifest.json", archive.namelist())


if __name__ == "__main__":
    unittest.main()
