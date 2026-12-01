from __future__ import annotations

import unittest
from pathlib import Path
from urllib.parse import unquote

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
PACKAGE_ROOT = ROOT / "packages/ca/3gpp/nsmf-pdusession/r19-capabilities"
INVENTORY_PATH = PACKAGE_ROOT / "capability-inventory.yaml"
SCHEMA_PATH = ROOT / "contracts/capability-inventory.schema.yaml"
STANDARD_PATH = ROOT / "packages/3gpp/5gc/r19/sm-lifecycle/standard/TS29502_Nsmf_PDUSession.yaml"

EXPECTED_OPERATION_IDS = {
    "PostSmContexts", "RetrieveSmContext", "UpdateSmContext", "ReleaseSmContext",
    "SendMoData", "PostPduSessions", "NotifyStatus", "NotifyStatus-isfm",
    "ModifyPduSession", "ModifyPduSession-ismf", "TransferMtData",
    "TransferMtData-ismf", "UpdatePduSession", "ReleasePduSession",
    "RetrievePduSession", "TransferMoData",
}


def walk_operation_ids(value):
    found = []
    if isinstance(value, dict):
        if isinstance(value.get("operationId"), str):
            found.append(value["operationId"])
        for child in value.values():
            found.extend(walk_operation_ids(child))
    elif isinstance(value, list):
        for child in value:
            found.extend(walk_operation_ids(child))
    return found


class CapabilityInventoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inventory = yaml.safe_load(INVENTORY_PATH.read_text(encoding="utf-8"))
        cls.schema = yaml.safe_load(SCHEMA_PATH.read_text(encoding="utf-8"))
        cls.standard = yaml.safe_load(STANDARD_PATH.read_text(encoding="utf-8"))

    def test_inventory_matches_its_schema(self):
        Draft202012Validator.check_schema(self.schema)
        Draft202012Validator(self.schema).validate(self.inventory)

    def test_every_ts29502_operation_has_exactly_one_inventory_entry(self):
        source_ids = walk_operation_ids(self.standard)
        inventory_ids = [item["source"]["operationId"] for item in self.inventory["spec"]["capabilities"]]
        self.assertEqual(len(source_ids), 16)
        self.assertEqual(set(source_ids), EXPECTED_OPERATION_IDS)
        self.assertEqual(len(inventory_ids), 16)
        self.assertEqual(len(set(inventory_ids)), 16)
        self.assertEqual(set(inventory_ids), set(source_ids))

    def test_implementation_status_matches_evidence(self):
        items = self.inventory["spec"]["capabilities"]
        implemented = [x for x in items if x["implementation"]["status"] == "implemented"]
        missing = [x for x in items if x["implementation"]["status"] == "not_implemented"]
        self.assertEqual((len(implemented), len(missing)), (8, 8))
        for item in implemented:
            self.assertNotEqual(item["runtime"]["exposure"], "none")
        for item in missing:
            self.assertEqual(item["runtime"]["exposure"], "none")
            self.assertTrue(all(e["type"] == "absence_audit" for e in item["implementation"]["evidence"]))

    def test_standard_refs_resolve_to_the_declared_operations(self):
        standard = self.inventory["metadata"]["standard"]
        prefix = f"3gpp:{Path(standard['openapiFile']).stem}@{standard['version']}"
        for item in self.inventory["spec"]["capabilities"]:
            with self.subTest(ref=item["standardRef"]):
                identity, fragment = item["standardRef"].split("#")
                self.assertEqual(identity, prefix)
                tokens = unquote(fragment).split("/")
                self.assertEqual(tokens[:2], ["", "paths"])
                self.assertEqual(tokens[-1], item["source"]["method"].lower())
                node = self.standard
                for token in tokens[1:]:
                    node = node[token.replace("~1", "/").replace("~0", "~")]
                self.assertEqual(node["operationId"], item["source"]["operationId"])

    def test_inventory_is_not_a_runtime_capability_contract(self):
        self.assertFalse(self.inventory["metadata"]["executable"])
        self.assertEqual(self.inventory["metadata"]["productAcceptance"], "NOT_RUN")
        for item in self.inventory["spec"]["capabilities"]:
            self.assertFalse(item["runtime"]["runtimeEligible"])
            self.assertIsNone(item["runtime"]["callable"])

    def test_implementation_evidence_is_pinned_to_one_openamsm_snapshot(self):
        target = self.inventory["metadata"]["implementationTarget"]
        for item in self.inventory["spec"]["capabilities"]:
            for evidence in item["implementation"]["evidence"]:
                self.assertEqual(evidence["repository"], target["repository"])
                self.assertEqual(evidence["commit"], target["commit"])
                self.assertRegex(evidence["gitBlobSha1"], r"^[a-f0-9]{40}$")


if __name__ == "__main__":
    unittest.main()
