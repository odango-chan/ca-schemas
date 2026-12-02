"""Package-specific gates for the CA-owned shared artifactSlots Schema."""

from __future__ import annotations

import hashlib
import json
import unittest
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
PKG = ROOT / "packages/ca/shared/artifact-slots"
MANIFEST = yaml.safe_load((PKG / "manifest.yaml").read_text(encoding="utf-8"))
LOCK = yaml.safe_load((PKG / "source.lock.yaml").read_text(encoding="utf-8"))
SCHEMA_PATH = PKG / "schemas/catalog/artifact-slots.schema.json"
CONF_PATH = PKG / "schemas/catalog/artifact-slots.conformance.json"
EXPECTED_ID = "urn:wtlab:ca-client-tools:provider:artifact-slots:v1"


class SharedSchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        cls.conformance = json.loads(CONF_PATH.read_text(encoding="utf-8"))
        cls.validator = Draft202012Validator(cls.schema)

    def test_files_are_exported_verbatim(self):
        declared = {item["path"]: item["sha256"] for item in MANIFEST["files"]}
        locked = {item["path"]: item for item in LOCK["files"]}
        self.assertEqual(set(declared), set(locked))
        for rel, digest in declared.items():
            path = PKG / rel
            raw = path.read_bytes()
            self.assertEqual(hashlib.sha256(raw).hexdigest(), digest, rel)
            info = locked[rel]
            self.assertEqual(len(raw), info["byte_length"], rel)
            self.assertEqual(hashlib.sha1(b"blob %d\0" % len(raw) + raw).hexdigest(),
                             info["git_blob_sha1"], rel)

    def test_schema_identity(self):
        self.assertEqual(self.schema["$id"], EXPECTED_ID)
        self.assertEqual(self.schema["$schema"], "https://json-schema.org/draft/2020-12/schema")
        self.assertEqual(self.schema["title"], "Provider Backend Binding Catalog v3 artifactSlots")
        Draft202012Validator.check_schema(self.schema)
        self.assertEqual(LOCK["metadata"]["contract_schema_id"], EXPECTED_ID)

    def test_conformance_cases_execute(self):
        cases = self.conformance["cases"]
        self.assertEqual(len(cases), 15)
        self.assertEqual(len({case["id"] for case in cases}), 15)
        mismatches = [
            (case["id"], case["expectSchemaValid"], self.validator.is_valid(case["instance"]))
            for case in cases
            if self.validator.is_valid(case["instance"]) != case["expectSchemaValid"]
        ]
        self.assertEqual(mismatches, [])

    def test_limits_are_declared_not_claimed(self):
        meta = LOCK["metadata"]
        self.assertEqual(meta["conformance_case_count"], 15)
        self.assertEqual(meta["invariant_level_conformance"], "NOT_RUN")
        self.assertFalse(meta["executable"])
        self.assertEqual(meta["product_acceptance"], "NOT_RUN")
        self.assertFalse(MANIFEST["publication"]["release_enabled"])
        # Both invariant lists are non-empty, but no evaluator runs and their wording differs, so
        # nothing here asserts semantic equivalence - only that the declarations exist and that
        # invariant-level conformance is honestly recorded as NOT_RUN.
        self.assertTrue(self.conformance["normativeInvariants"])
        self.assertTrue(self.schema.get("x-ca-normative-invariants"))


if __name__ == "__main__":
    unittest.main()
