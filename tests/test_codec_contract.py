"""Package-specific gates for the NAS 5GSM Release Request Codec READ contract.

The contract is a Provider decode-result Schema, not an OpenAPI document, so the generic
registry gates only check identity and byte layout. These tests execute the contract's
own declared conformance fixtures against the packaged bytes.
"""

from __future__ import annotations

import hashlib
import json
import unittest
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
PKG = ROOT / "packages/ca/codec/nas-5gsm-release-request-read"
MANIFEST = yaml.safe_load((PKG / "manifest.yaml").read_text(encoding="utf-8"))
LOCK = yaml.safe_load((PKG / "source.lock.yaml").read_text(encoding="utf-8"))
SCHEMA_PATH = PKG / "schemas/codec/nas-pdu-session-release-request-output.schema.json"
CONF_PATH = PKG / "schemas/codec/nas-pdu-session-release-request-output.conformance.json"

EXPECTED_ID = (
    "urn:wtlab:ca-client-tools:openamsm:"
    "codec-nas-pdu-session-release-request-output:v1"
)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class CodecContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        cls.conformance = json.loads(CONF_PATH.read_text(encoding="utf-8"))
        cls.validator = Draft202012Validator(cls.schema)

    def test_files_are_exported_verbatim(self):
        declared = {item["path"]: item["sha256"] for item in MANIFEST["files"]}
        locked = {item["path"]: item for item in LOCK["files"]}
        for rel, digest in declared.items():
            path = PKG / rel
            self.assertTrue(path.is_file(), rel)
            self.assertEqual(sha256(path), digest, f"{rel} does not match its declared sha256")
            info = locked[rel]
            self.assertEqual(path.stat().st_size, info["byte_length"])
            blob = hashlib.sha1(b"blob %d\0" % path.stat().st_size + path.read_bytes()).hexdigest()
            self.assertEqual(blob, info["git_blob_sha1"], f"{rel} does not match its lock blob identity")

    def test_schema_declares_its_own_identity(self):
        self.assertEqual(self.schema["$id"], EXPECTED_ID)
        self.assertEqual(self.schema["$schema"], "https://json-schema.org/draft/2020-12/schema")
        Draft202012Validator.check_schema(self.schema)
        self.assertEqual(LOCK["metadata"]["contract_schema_id"], EXPECTED_ID)

    def test_declared_coverage_is_bounded(self):
        meta = LOCK["metadata"]
        self.assertEqual(meta["protocol"], "NAS")
        self.assertEqual(meta["qualified_message_types"], 1)
        self.assertEqual(meta["qualified_message_type_codes"], [209])
        self.assertEqual(meta["qualified_message_type_names"], ["PDU_SESSION_RELEASE_REQUEST"])
        self.assertEqual(meta["ngap_qualified_message_count"], 0)
        self.assertFalse(meta["executable"])
        self.assertEqual(meta["product_acceptance"], "NOT_RUN")
        self.assertFalse(MANIFEST["publication"]["release_enabled"])

    def test_conformance_cases_all_execute(self):
        cases = self.conformance["cases"]
        self.assertEqual(len(cases), 32)
        self.assertEqual(len({case["id"] for case in cases}), 32)
        mismatches = []
        for case in cases:
            actual = self.validator.is_valid(case["instance"])
            if actual != case["expectSchemaValid"]:
                mismatches.append((case["id"], case["expectSchemaValid"], actual))
        self.assertEqual(mismatches, [], f"conformance mismatches: {mismatches}")

    def test_conformance_cases_target_this_schema(self):
        self.assertEqual(self.conformance["schema"], SCHEMA_PATH.name)
        # The fixture set declares a shorter, differently worded subset of the invariants that the
        # schema records in x-ca-normative-invariants (8 vs 21 statements). They are not string-equal,
        # so invariant-level conformance is NOT verified here and must not be claimed: only the
        # schema-level expectations of the fixtures are executed. Recorded as a known limitation.
        self.assertTrue(self.conformance["normativeInvariants"])
        self.assertGreater(len(self.schema["x-ca-normative-invariants"]), len(self.conformance["normativeInvariants"]))
        self.assertNotEqual(self.conformance["normativeInvariants"], self.schema["x-ca-normative-invariants"])


if __name__ == "__main__":
    unittest.main()
