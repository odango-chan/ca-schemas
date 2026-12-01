from __future__ import annotations

import unittest
from collections import Counter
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


class R19OperationCatalogTests(unittest.TestCase):
    def test_inventory_audit_level_matches_manifest_claims(self):
        catalog = yaml.safe_load((ROOT / "catalog/index.yaml").read_text(encoding="utf-8"))
        expected = {
            "TS29502_Nsmf_PDUSession": ("static_audit_passed", "implementation-evidence-static-audit"),
            "TS29510_Nnrf_NFManagement": ("static_candidate", "implementation-evidence-static-candidate"),
            "TS29518_Namf_Communication": ("static_candidate", "implementation-evidence-static-candidate"),
        }
        seen = set()
        for entry in catalog["packages"]:
            if entry["family"] != "ca-capability-inventory":
                continue
            manifest_path = ROOT / entry["manifest"]
            manifest = yaml.safe_load(manifest_path.read_text(encoding="utf-8"))
            inventory = yaml.safe_load(manifest_path.with_name("capability-inventory.yaml").read_text(encoding="utf-8"))
            stem = Path(inventory["metadata"]["standard"]["openapiFile"]).stem
            self.assertIn(stem, expected)
            self.assertNotIn(stem, seen)
            seen.add(stem)
            level, required_profile = expected[stem]
            self.assertIn(required_profile, manifest["validation"]["required_profiles"])
            self.assertEqual(inventory["metadata"]["productAcceptance"], "NOT_RUN")
            for item in inventory["spec"]["capabilities"]:
                verified = "static_audit_passed" if (
                    stem == "TS29510_Nnrf_NFManagement"
                    and item["source"]["operationId"] == "DeregisterNFInstance"
                ) else level
                self.assertEqual(item["implementation"]["verificationStatus"], verified)
                if verified == "static_audit_passed" and stem == "TS29510_Nnrf_NFManagement":
                    self.assertEqual(item["implementation"]["status"], "implemented")
                    paths = {e["path"] for e in item["implementation"]["evidence"]}
                    self.assertEqual(paths, {
                        "upstream/openamsm/src/nrf/nrf-sm.c",
                        "upstream/openamsm/src/nrf/nf-sm.c",
                    })
                    self.assertEqual(item["runtime"]["exposure"], "server_endpoint")
                    self.assertEqual(item["runtime"]["agentExposure"], "NOT_EXPOSED")
                self.assertFalse(item["runtime"]["runtimeEligible"])
                self.assertIsNone(item["runtime"]["callable"])
        self.assertEqual(seen, set(expected))

    def test_catalog_matches_each_pinned_document(self):
        # Expected total, implementation candidates, callbacks at the SR-038 snapshot.
        expected = {
            "TS29502_Nsmf_PDUSession": (16, 8, 6),
            "TS29510_Nnrf_NFManagement": (14, 8, 0),
            "TS29518_Namf_Communication": (23, 3, 7),
            "TS29571_CommonData": (0, 0, 0),
        }
        catalog = yaml.safe_load((ROOT / "catalog/index.yaml").read_text())
        inventories = {}
        for package in catalog["packages"]:
            if package["family"] == "ca-capability-inventory":
                path = (ROOT / package["manifest"]).with_name("capability-inventory.yaml")
                inventory = yaml.safe_load(path.read_text(encoding="utf-8"))
                stem = Path(inventory["metadata"]["standard"]["openapiFile"]).stem
                self.assertNotIn(stem, inventories)
                inventories[stem] = inventory
        self.assertEqual(set(inventories), {name for name, counts in expected.items() if counts[0]})
        validator = Draft202012Validator(yaml.safe_load(SCHEMA_PATH.read_text()))
        for stem, counts in expected.items():
            with self.subTest(document=stem):
                document = yaml.safe_load(STANDARD_PATH.with_name(stem + ".yaml").read_text(encoding="utf-8"))
                source_ids = walk_operation_ids(document)
                self.assertEqual(len(source_ids), counts[0])
                if not source_ids:
                    continue
                inventory = inventories[stem]
                validator.validate(inventory)
                items = inventory["spec"]["capabilities"]
                self.assertEqual(Counter(source_ids), Counter(item["source"]["operationId"] for item in items))
                self.assertEqual(inventory["metadata"]["capabilityCount"], len(items))
                implemented = callbacks = 0
                for item in items:
                    identity, fragment = item["standardRef"].split("#")
                    version = "V19.5.0" if stem.startswith("TS29502") else "V19.6.0"
                    self.assertEqual(identity, f"3gpp:{stem}@{version}")
                    tokens = [t.replace("~1", "/").replace("~0", "~") for t in unquote(fragment).split("/")[1:]]
                    self.assertEqual(tokens[0], "paths")
                    self.assertEqual(tokens[-2:], [item["source"]["path"], item["source"]["method"].lower()])
                    node = document
                    for token in tokens:
                        node = node[token]
                    self.assertEqual(node["operationId"], item["source"]["operationId"])
                    callback = "callbacks" in tokens
                    candidate = item["implementation"]["status"] == "implemented"
                    exposure = "NOT_APPLICABLE" if callback else ("NOT_EXPOSED" if candidate else "BLOCKED")
                    self.assertEqual(item["runtime"]["agentExposure"], exposure)
                    self.assertFalse(item["runtime"]["runtimeEligible"])
                    self.assertIsNone(item["runtime"]["callable"])
                    callbacks += callback
                    implemented += candidate
                self.assertEqual((len(items), implemented, callbacks), counts)


if __name__ == "__main__":
    unittest.main()
