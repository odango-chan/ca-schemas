from __future__ import annotations

import copy
import unittest
from collections import Counter
import os
from pathlib import Path
from urllib.parse import unquote

import yaml
from jsonschema import Draft202012Validator, ValidationError

ROOT = Path(__file__).resolve().parents[1]
PACKAGE_ROOT = ROOT / "packages/ca/3gpp/nsmf-pdusession/r19-capabilities"
INVENTORY_PATH = PACKAGE_ROOT / "capability-inventory.yaml"
SCHEMA_PATH = ROOT / "contracts/capability-inventory.schema.yaml"
STANDARD_DIR = os.environ.get("CA_R19_STANDARD_DIR")

EXPECTED_OPERATION_IDS = {
    "PostSmContexts", "RetrieveSmContext", "UpdateSmContext", "ReleaseSmContext",
    "SendMoData", "PostPduSessions", "NotifyStatus", "NotifyStatus-isfm",
    "ModifyPduSession", "ModifyPduSession-ismf", "TransferMtData",
    "TransferMtData-ismf", "UpdatePduSession", "ReleasePduSession",
    "RetrievePduSession", "TransferMoData",
    # Callback declared by TS 29.502 without an operationId; identity is the callback key.
    "smContextStatusNotification",
}


def load_standard(stem):
    return yaml.safe_load((Path(STANDARD_DIR) / f"{stem}.yaml").read_text(encoding="utf-8"))


def _has_operation_id(node):
    if isinstance(node, dict):
        if isinstance(node.get("operationId"), str):
            return True
        return any(_has_operation_id(child) for child in node.values())
    if isinstance(node, list):
        return any(_has_operation_id(child) for child in node)
    return False


def unnamed_callback_keys(value):
    """Return the keys of every callback declared without an operationId."""
    found = set()
    if isinstance(value, dict):
        callbacks = value.get("callbacks")
        if isinstance(callbacks, dict):
            for name, callback in callbacks.items():
                if not _has_operation_id(callback):
                    found.add(name)
        for child in value.values():
            found |= unnamed_callback_keys(child)
    elif isinstance(value, list):
        for child in value:
            found |= unnamed_callback_keys(child)
    return found


def walk_operation_ids(value):
    """Collect every operation identity in the document.

    3GPP declares some callbacks without an ``operationId``. Those operations are still
    operations in the selected source, so they are identified by their callback key and
    must appear in the inventory. Skipping them is what made the earlier catalogue
    silently incomplete (17 operations in TS 29.502, 15 in TS 29.510).
    """
    found = []
    if isinstance(value, dict):
        if isinstance(value.get("operationId"), str):
            found.append(value["operationId"])
        callbacks = value.get("callbacks")
        if isinstance(callbacks, dict):
            for name, callback in callbacks.items():
                if not _has_operation_id(callback):
                    found.append(name)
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

    def test_inventory_matches_its_schema(self):
        Draft202012Validator.check_schema(self.schema)
        Draft202012Validator(self.schema).validate(self.inventory)

    @unittest.skipUnless(STANDARD_DIR, "requires independently acquired pinned 3GPP files")
    def test_every_ts29502_operation_has_exactly_one_inventory_entry(self):
        source_ids = walk_operation_ids(load_standard("TS29502_Nsmf_PDUSession"))
        inventory_ids = [item["source"]["operationId"] for item in self.inventory["spec"]["capabilities"]]
        self.assertEqual(len(source_ids), 17)
        self.assertEqual(set(source_ids), EXPECTED_OPERATION_IDS)
        self.assertEqual(len(inventory_ids), 17)
        self.assertEqual(len(set(inventory_ids)), 17)
        self.assertEqual(set(inventory_ids), set(source_ids))

    def test_openamsm_implementation_status_matches_evidence(self):
        items = self.inventory["spec"]["capabilities"]
        implemented = [x for x in items if x["openamsmImplementation"]["status"] == "implemented"]
        missing = [x for x in items if x["openamsmImplementation"]["status"] == "not_implemented"]
        self.assertEqual((len(implemented), len(missing)), (8, 8))
        for item in implemented:
            self.assertNotEqual(item["openamsmImplementation"]["role"], "none")
        for item in missing:
            self.assertEqual(item["openamsmImplementation"]["role"], "none")
            self.assertTrue(all(e["type"] == "absence_audit" for e in item["openamsmImplementation"]["evidence"]))

    def test_ca_client_tools_is_a_separate_operation_binding_plane(self):
        target = self.inventory["metadata"]["clientImplementationTarget"]
        self.assertEqual(target["commit"], "950067baee55e32ef7f57c92518ee6163bd8f333")
        self.assertEqual(target["providerCatalogGitBlobSha1"], "49e5884d6cdef10f3b24eae57ee17ba437e1f17f")
        self.assertEqual(target["sharedSbiTransport"], "implemented")
        self.assertEqual(target["genericSbiExecutor"], "implemented")
        self.assertEqual(target["productionGenericSbiBindingCount"], 0)
        for item in self.inventory["spec"]["capabilities"]:
            client = item["caClientToolsImplementation"]
            callback = "/callbacks/" in item["standardRef"]
            if callback:
                self.assertEqual(item["source"]["operationKind"], "callback_operation")
                self.assertEqual(client["status"], "not_applicable")
                self.assertEqual(client["mode"], "not_applicable")
                self.assertEqual(client["verificationStatus"], "not_applicable")
                self.assertEqual(client["evidence"], [])
            else:
                self.assertEqual(item["source"]["operationKind"], "service_operation")
                self.assertEqual(client["status"], "not_implemented")
                self.assertEqual(client["mode"], "none")
                self.assertEqual(client["verificationStatus"], "catalog_audit_passed")
                self.assertEqual(len(client["evidence"]), 1)
                evidence = client["evidence"][0]
                self.assertEqual(evidence["repository"], "odango-chan/ca-client-tools")
                self.assertEqual(evidence["commit"], target["commit"])
                self.assertEqual(evidence["path"], target["providerCatalogPath"])
                self.assertEqual(evidence["gitBlobSha1"], target["providerCatalogGitBlobSha1"])

    @unittest.skipUnless(STANDARD_DIR, "requires independently acquired pinned 3GPP files")
    def test_standard_refs_resolve_to_the_declared_operations(self):
        document = load_standard("TS29502_Nsmf_PDUSession")
        standard = self.inventory["metadata"]["standard"]
        prefix = f"3gpp:{Path(standard['openapiFile']).stem}@{standard['version']}"
        for item in self.inventory["spec"]["capabilities"]:
            with self.subTest(ref=item["standardRef"]):
                identity, fragment = item["standardRef"].split("#")
                self.assertEqual(identity, prefix)
                tokens = unquote(fragment).split("/")
                self.assertEqual(tokens[:2], ["", "paths"])
                self.assertEqual(tokens[-1], item["source"]["method"].lower())
                node = document
                for token in tokens[1:]:
                    node = node[token.replace("~1", "/").replace("~0", "~")]
                if isinstance(node.get("operationId"), str):
                    self.assertEqual(node["operationId"], item["source"]["operationId"])
                else:
                    # Unnamed 3GPP callback: identity is the callback key token.
                    self.assertIn(item["source"]["operationId"], tokens)

    def test_inventory_is_not_a_runtime_capability_contract(self):
        self.assertFalse(self.inventory["metadata"]["executable"])
        self.assertEqual(self.inventory["metadata"]["productAcceptance"], "NOT_RUN")
        for item in self.inventory["spec"]["capabilities"]:
            self.assertFalse(item["runtime"]["runtimeEligible"])
            self.assertIsNone(item["runtime"]["callable"])

    def test_inventory_schema_accepts_future_binding_and_agent_exposure_states(self):
        future = copy.deepcopy(self.inventory)
        target = future["metadata"]["clientImplementationTarget"]
        target["providerCatalogVersion"] = "4"
        target["providerCatalogPath"] = "contracts/provider-bindings/v4/provider-bindings.yaml"
        target["providerCatalogGitBlobSha1"] = "a" * 40
        target["commit"] = "b" * 40
        target["productionGenericSbiBindingCount"] = 1
        target["packageQualification"] = "CANDIDATE"
        future["metadata"]["productAcceptance"] = "PASS"
        future["spec"]["caClientToolsImplementationStatuses"] = [
            "implemented", "not_implemented", "not_applicable"
        ]

        item = next(
            x for x in future["spec"]["capabilities"]
            if x["source"]["operationKind"] == "service_operation"
        )
        item["caClientToolsImplementation"] = {
            "status": "implemented",
            "mode": "generic_sbi",
            "verificationStatus": "integration_test_passed",
            "evidence": [{
                "type": "integration_test",
                "repository": "odango-chan/ca-client-tools",
                "commit": "c" * 40,
                "path": "tests/integration/test_generic_sbi.py",
                "gitBlobSha1": "d" * 40,
                "note": "Future-state schema fixture only",
            }],
        }
        item["runtime"] = {
            "agentExposure": "AVAILABLE",
            "runtimeEligible": True,
            "callable": "ca-client-tools.test.get-nf-instance",
        }
        Draft202012Validator(self.schema).validate(future)

        invalid = copy.deepcopy(future)
        invalid_item = next(
            x for x in invalid["spec"]["capabilities"]
            if x["source"]["operationKind"] == "service_operation"
        )
        invalid_item["runtime"]["runtimeEligible"] = False
        with self.assertRaises(ValidationError):
            Draft202012Validator(self.schema).validate(invalid)


    def test_implementation_evidence_is_pinned_to_one_openamsm_snapshot(self):
        target = self.inventory["metadata"]["implementationTarget"]
        for item in self.inventory["spec"]["capabilities"]:
            for evidence in item["openamsmImplementation"]["evidence"]:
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
                if item["openamsmImplementation"]["status"] == "not_verified":
                    # Callbacks that the pinned document declares without an operationId cannot be
                    # reached by an operationId-keyed source audit, so the manifest's audit-level
                    # claim deliberately does not cover them. They must still be catalogued.
                    self.assertIn("/callbacks/", item["standardRef"])
                    self.assertEqual(item["openamsmImplementation"]["verificationStatus"], "not_run")
                    self.assertFalse(item["runtime"]["runtimeEligible"])
                    self.assertIsNone(item["runtime"]["callable"])
                    continue
                verified = "static_audit_passed" if (
                    stem == "TS29510_Nnrf_NFManagement"
                    and item["source"]["operationId"] == "DeregisterNFInstance"
                ) else level
                self.assertEqual(item["openamsmImplementation"]["verificationStatus"], verified)
                if verified == "static_audit_passed" and stem == "TS29510_Nnrf_NFManagement":
                    self.assertEqual(item["openamsmImplementation"]["status"], "implemented")
                    paths = {e["path"] for e in item["openamsmImplementation"]["evidence"]}
                    self.assertEqual(paths, {
                        "upstream/openamsm/src/nrf/nrf-sm.c",
                        "upstream/openamsm/src/nrf/nf-sm.c",
                    })
                    self.assertEqual(item["openamsmImplementation"]["role"], "server_endpoint")
                    self.assertEqual(item["runtime"]["agentExposure"], "NOT_EXPOSED")
                self.assertFalse(item["runtime"]["runtimeEligible"])
                self.assertIsNone(item["runtime"]["callable"])
        self.assertEqual(seen, set(expected))

    @unittest.skipUnless(STANDARD_DIR, "requires independently acquired pinned 3GPP files")
    def test_catalog_matches_each_pinned_document(self):
        # Expected total, implementation candidates, callbacks at the SR-038 snapshot.
        expected = {
            "TS29502_Nsmf_PDUSession": (17, 8, 7),
            "TS29510_Nnrf_NFManagement": (15, 8, 1),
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
                document = load_standard(stem)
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
                    if isinstance(node.get("operationId"), str):
                        self.assertEqual(node["operationId"], item["source"]["operationId"])
                    else:
                        # Unnamed 3GPP callback: the identity is the callback key, which sits
                        # three tokens before the end of the pointer (…/callbacks/<key>/<expr>/<method>).
                        self.assertEqual(tokens[-3], item["source"]["operationId"])
                    callback = "callbacks" in tokens
                    expected_kind = "callback_operation" if callback else "service_operation"
                    self.assertEqual(item["source"]["operationKind"], expected_kind)
                    client = item["caClientToolsImplementation"]
                    if callback:
                        self.assertEqual(client["status"], "not_applicable")
                        self.assertEqual(client["mode"], "not_applicable")
                        self.assertEqual(client["verificationStatus"], "not_applicable")
                        self.assertEqual(client["evidence"], [])
                    else:
                        self.assertEqual(client["status"], "not_implemented")
                        self.assertEqual(client["mode"], "none")
                        self.assertEqual(client["verificationStatus"], "catalog_audit_passed")
                        self.assertEqual(len(client["evidence"]), 1)
                    candidate = item["openamsmImplementation"]["status"] == "implemented"
                    exposure = "NOT_APPLICABLE" if callback else ("NOT_EXPOSED" if candidate else "BLOCKED")
                    self.assertEqual(item["runtime"]["agentExposure"], exposure)
                    self.assertFalse(item["runtime"]["runtimeEligible"])
                    self.assertIsNone(item["runtime"]["callable"])
                    callbacks += callback
                    implemented += candidate
                self.assertEqual((len(items), implemented, callbacks), counts)
                # A not_verified entry is only legitimate for an unnamed callback, and every
                # unnamed callback in the document must have exactly one such entry. This stops
                # the exemption from becoming a way to dodge the audit-level claim.
                self.assertEqual(
                    {
                        item["source"]["operationId"]
                        for item in items
                        if item["openamsmImplementation"]["status"] == "not_verified"
                    },
                    unnamed_callback_keys(document),
                )
                service_count = len(items) - callbacks
                client_not_implemented = sum(
                    item["caClientToolsImplementation"]["status"] == "not_implemented"
                    for item in items
                )
                client_not_applicable = sum(
                    item["caClientToolsImplementation"]["status"] == "not_applicable"
                    for item in items
                )
                self.assertEqual((client_not_implemented, client_not_applicable), (service_count, callbacks))


if __name__ == "__main__":
    unittest.main()
