"""Tests for the Capability to Callable one-to-one check.

Every fixture here is synthetic. The real `v1alpha4` contract set and the MAS Owner 1.6.0 publication
are not copied into this repository: the check takes a path, so pointing it at a real set is a local
measurement and never a committed artefact. That matters because R-05 records an exposure incident
over contract bytes reaching this repository through CI artefacts.
"""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

import capability_callable_consistency as check  # noqa: E402


def contract(api_version: str, capabilities: list[dict]) -> dict:
    return {
        "apiVersion": api_version,
        "kind": "CapabilityContracts",
        "metadata": {"name": "synthetic"},
        "spec": {"capabilities": capabilities},
    }


def cap(cap_id: str, callables: list[str]) -> dict:
    return {
        "id": cap_id,
        "owner": "openamsm.smf.mas",
        "callables": [{"owner": "openamsm.smf.mas", "id": c} for c in callables],
    }


CANONICAL = "connectionagent.io/v1.6.0"
HISTORICAL = "connectionagent.io/capability-contracts/v1alpha4"


class OneToOneTests(unittest.TestCase):
    def test_clean_one_to_one_passes(self):
        doc = contract(CANONICAL, [cap("a.one", ["A.ONE"]), cap("a.two", ["A.TWO"])])
        report = check.analyse(doc)
        status, _ = check.verdict(report)
        self.assertTrue(report["oneToOneHolds"])
        self.assertEqual(status, "PASS")
        self.assertEqual((report["capabilityCount"], report["callableCount"]), (2, 2))

    def test_the_r07_shape_fails_on_the_canonical_view(self):
        # The measured defect: one capability maps to two callables, 24 -> 25.
        caps = [cap(f"mas.cap.{i}", [f"C.CALL_{i}"]) for i in range(23)]
        caps.append(cap("mas.se.events.emit", ["SE.EMIT_EVENTS", "SE.EMIT_RELEASE_EVENT_C"]))
        report = check.analyse(contract(CANONICAL, caps))
        status, reason = check.verdict(report)
        self.assertFalse(report["oneToOneHolds"])
        self.assertEqual(status, "FAIL")
        self.assertEqual((report["capabilityCount"], report["callableCount"]), (24, 25))
        self.assertEqual(
            report["capabilitiesFanningOut"],
            {"mas.se.events.emit": ["SE.EMIT_EVENTS", "SE.EMIT_RELEASE_EVENT_C"]},
        )
        self.assertIn("fan out", reason)

    def test_the_same_shape_is_historical_not_a_failure_on_the_old_view(self):
        caps = [cap("mas.se.events.emit", ["SE.EMIT_EVENTS", "SE.EMIT_RELEASE_EVENT_C"])]
        report = check.analyse(contract(HISTORICAL, caps))
        status, reason = check.verdict(report)
        # The mapping is still measured and still reported as not one-to-one...
        self.assertFalse(report["oneToOneHolds"])
        # ...but it is not an enforcement failure, because that view is historical record only.
        self.assertEqual(status, "HISTORICAL")
        self.assertIn("historical record only", reason)

    def test_a_callable_reached_from_two_capabilities_fails(self):
        doc = contract(CANONICAL, [cap("a.one", ["SHARED"]), cap("a.two", ["SHARED"])])
        report = check.analyse(doc)
        self.assertFalse(report["oneToOneHolds"])
        self.assertEqual(report["callablesFanningIn"], {"SHARED": ["a.one", "a.two"]})
        self.assertEqual(check.verdict(report)[0], "FAIL")

    def test_a_capability_with_no_callable_fails(self):
        report = check.analyse(contract(CANONICAL, [cap("a.one", [])]))
        self.assertFalse(report["oneToOneHolds"])
        self.assertEqual(report["capabilitiesWithoutCallables"], ["a.one"])
        self.assertEqual(check.verdict(report)[0], "FAIL")

    def test_duplicate_capability_ids_fail(self):
        doc = contract(CANONICAL, [cap("a.one", ["A.ONE"]), cap("a.one", ["A.ONE"])])
        report = check.analyse(doc)
        self.assertEqual(report["duplicateCapabilityIds"], ["a.one"])
        self.assertEqual(check.verdict(report)[0], "FAIL")


class NamingQuestionTests(unittest.TestCase):
    def test_openamsm_synonyms_are_reported_not_decided(self):
        doc = contract(
            CANONICAL,
            [cap("openamsm.nsmf.pdusession.create", ["NSMF.CREATE"]), cap("plain", ["PLAIN"])],
        )
        report = check.analyse(doc)
        self.assertEqual(report["synonymCapabilityIds"], ["openamsm.nsmf.pdusession.create"])
        # Reporting the open question must not itself fail the one-to-one rule.
        self.assertTrue(report["oneToOneHolds"])
        self.assertEqual(check.verdict(report)[0], "PASS")

    def test_versioned_standard_style_ids_are_distinguished(self):
        doc = contract(CANONICAL, [cap("ts29502.postSmContexts", ["NSMF.CREATE"])])
        report = check.analyse(doc)
        self.assertEqual(report["synonymCapabilityIds"], [])
        self.assertTrue(report["standardStyleCapabilityIds"])


class FailClosedTests(unittest.TestCase):
    def test_no_contracts_supplied_reports_not_run(self):
        self.assertEqual(check.main([]), 0)
        report = check.check_path("/nonexistent/contracts.yaml")
        self.assertEqual(report["status"], "NOT_RUN")
        self.assertIn("no contract set supplied", report["reason"])

    def test_unknown_view_is_not_run_rather_than_passed(self):
        report = contract("connectionagent.io/something-else/9", [cap("a.one", ["A.ONE"])])
        result = check.analyse(report)
        self.assertEqual(check.verdict(result)[0], "NOT_RUN")

    def test_a_failing_set_exits_one(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "contracts.yaml"
            path.write_text(
                yaml.safe_dump(
                    contract(CANONICAL, [cap("a.one", ["A.ONE", "A.TWO"])]), sort_keys=False
                ),
                encoding="utf-8",
            )
            self.assertEqual(check.main(["--contracts", str(path)]), 1)

    def test_a_clean_set_exits_zero(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "contracts.json"
            path.write_text(
                json.dumps(contract(CANONICAL, [cap("a.one", ["A.ONE"])])), encoding="utf-8"
            )
            self.assertEqual(check.main(["--contracts", str(path)]), 0)

    def test_json_output_is_machine_readable(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "contracts.json"
            path.write_text(
                json.dumps(contract(CANONICAL, [cap("a.one", ["A.ONE"])])), encoding="utf-8"
            )
            report = check.check_path(path)
            self.assertEqual(report["status"], "PASS")
            json.dumps(report)  # must be serialisable

    def test_document_without_capabilities_is_rejected(self):
        with self.assertRaises(ValueError):
            check.analyse({"apiVersion": CANONICAL, "spec": {}})


if __name__ == "__main__":
    unittest.main()
