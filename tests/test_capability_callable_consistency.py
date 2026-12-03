"""Tests for the Capability to Callable one-to-one check.

Every fixture here is synthetic. The real `v1alpha4` contract set and the MAS Owner 1.6.0 publication
are not copied into this repository: the check takes a path, so pointing it at a real set is a local
measurement and never a committed artefact. That matters because R-05 records an exposure incident
over contract bytes reaching this repository through CI artefacts.
"""

from __future__ import annotations

import json
import os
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

    def test_the_same_shape_is_historical_only_when_the_operator_allows_it(self):
        caps = [cap("mas.se.events.emit", ["SE.EMIT_EVENTS", "SE.EMIT_RELEASE_EVENT_C"])]
        report = check.analyse(contract(HISTORICAL, caps))
        # The mapping is measured either way, and reported as not one-to-one...
        self.assertFalse(report["oneToOneHolds"])
        # ...but by default a self-declared historical document is refused, because a document must
        # not be able to exempt itself from the rule.
        self.assertEqual(check.verdict(report)[0], "ERROR")
        # With the operator's explicit permission it is HISTORICAL, and the violation is still named.
        status, reason = check.verdict(report, allow_historical=True)
        self.assertEqual(status, "HISTORICAL")
        self.assertIn("NOT enforced", reason)
        self.assertIn("fan out", reason)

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
        # Absence of the argument is NOT_RUN; naming a path that does not exist is ERROR (see
        # ErrorVersusNotRunTests), so a typo cannot turn the gate green.
        self.assertEqual(check.main([]), 0)

    def test_unknown_view_is_an_error_not_run(self):
        # `apiVersion` must not be an unauthenticated opt-out: a named, readable document whose view
        # cannot be identified is unmeasured, which is an error rather than a quiet green.
        doc = contract("connectionagent.io/something-else/9", [cap("a.one", ["A.ONE"])])
        self.assertEqual(check.verdict(check.analyse(doc))[0], "ERROR")

    def test_absent_apiversion_is_an_error(self):
        doc = {"kind": "CapabilityContracts", "spec": {"capabilities": [cap("a.one", ["A.ONE"])]}}
        self.assertEqual(check.verdict(check.analyse(doc))[0], "ERROR")

    def test_a_list_apiversion_is_an_error(self):
        doc = contract(["connectionagent.io/v1.6.0"], [cap("a.one", ["A.ONE"])])
        self.assertEqual(check.verdict(check.analyse(doc))[0], "ERROR")


class AmbiguityTests(unittest.TestCase):
    """Two capability lists in one document must be refused, not silently resolved."""

    def _doc_with_both(self, spec_caps, root_caps):
        return {
            "apiVersion": CANONICAL,
            "kind": "CapabilityContracts",
            "spec": {"capabilities": spec_caps},
            "capabilities": root_caps,
        }

    def test_both_lists_present_is_malformed(self):
        doc = self._doc_with_both([cap("a.one", ["A.ONE"])], [cap("a.one", ["A.ONE"])])
        with self.assertRaises(check.MalformedContract):
            check.analyse(doc)

    def test_a_clean_spec_cannot_mask_a_violating_root(self):
        # The escape this test pins: spec clean, root fanning out, previously PASS.
        doc = self._doc_with_both([cap("a.one", ["A.ONE"])], [cap("b", ["B.ONE", "B.TWO"])])
        with self.assertRaises(check.MalformedContract):
            check.analyse(doc)

    def test_a_violating_spec_cannot_be_masked_by_a_clean_root(self):
        doc = self._doc_with_both([cap("b", ["B.ONE", "B.TWO"])], [cap("a.one", ["A.ONE"])])
        with self.assertRaises(check.MalformedContract):
            check.analyse(doc)


class IdAliasingTests(unittest.TestCase):
    """Ids that look identical must not smuggle a duplicate past the duplicate check."""

    def test_zero_width_space_in_an_id_is_malformed(self):
        doc = contract(CANONICAL, [{"id": "a\u200bone", "callables": [{"id": "A.ONE"}]}])
        with self.assertRaises(check.MalformedContract):
            check.analyse(doc)

    def test_a_zero_width_only_id_is_malformed(self):
        doc = contract(CANONICAL, [{"id": "\u200b", "callables": [{"id": "A.ONE"}]}])
        with self.assertRaises(check.MalformedContract):
            check.analyse(doc)

    def test_trailing_whitespace_does_not_create_a_second_capability(self):
        # "a" and "a " normalise to the same id, so this is a duplicate, which must fail rather than
        # pass as two capabilities.
        doc = contract(CANONICAL, [cap("a", ["A.ONE"]), cap("a ", ["A.TWO"])])
        report = check.analyse(doc)
        self.assertEqual(check.verdict(report)[0], "FAIL")
        self.assertEqual(report["duplicateCapabilityIds"], ["a"])

    def test_trailing_whitespace_does_not_create_a_second_callable(self):
        doc = contract(CANONICAL, [{"id": "a", "callables": [{"id": "A.ONE"}, {"id": "A.ONE "}]}])
        with self.assertRaises(check.MalformedContract):
            check.analyse(doc)


class UnreadableInputTests(unittest.TestCase):
    def test_unparseable_yaml_is_an_error_status(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "broken.yaml"
            path.write_text("capabilities: [unclosed\n  - : :\n", encoding="utf-8")
            self.assertEqual(check.check_path(path)["status"], "ERROR")

    def test_unparseable_json_is_an_error_status(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "broken.json"
            path.write_text("{not json", encoding="utf-8")
            self.assertEqual(check.check_path(path)["status"], "ERROR")

    def test_a_directory_path_is_an_error_status(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(check.check_path(Path(tmp))["status"], "ERROR")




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
        with self.assertRaises(check.MalformedContract):
            check.analyse({"apiVersion": CANONICAL, "spec": {}})


class StrictParsingTests(unittest.TestCase):
    """Nothing unparseable may reach PASS.

    These cases exist because the previous revision filtered non-dict capability entries and accepted
    empty ids, so a violation could report PASS - the same "gate reports success while checking
    nothing" failure mode the inventory gates were fixed for in #17/#19.
    """

    def test_empty_callable_id_is_malformed(self):
        doc = contract(CANONICAL, [{"id": "a.one", "callables": [{"id": ""}]}])
        with self.assertRaises(check.MalformedContract):
            check.analyse(doc)

    def test_whitespace_only_id_is_malformed(self):
        for value in ("  ", "\t", ""):
            with self.subTest(value=repr(value)):
                doc = contract(CANONICAL, [{"id": value, "callables": [{"id": "A.ONE"}]}])
                with self.assertRaises(check.MalformedContract):
                    check.analyse(doc)

    def test_non_mapping_capability_entry_is_malformed_not_skipped(self):
        doc = contract(CANONICAL, [cap("a.one", ["A.ONE"]), "b.two"])
        with self.assertRaises(check.MalformedContract):
            check.analyse(doc)

    def test_empty_capabilities_is_malformed_not_vacuously_true(self):
        doc = contract(CANONICAL, [])
        with self.assertRaises(check.MalformedContract):
            check.analyse(doc)

    def test_capability_missing_the_callables_key_is_malformed(self):
        doc = contract(CANONICAL, [{"id": "a.one"}])
        with self.assertRaises(check.MalformedContract):
            check.analyse(doc)

    def test_callables_that_are_not_a_list_are_malformed(self):
        doc = contract(CANONICAL, [{"id": "a.one", "callables": {"id": "A.ONE"}}])
        with self.assertRaises(check.MalformedContract):
            check.analyse(doc)

    def test_a_callable_repeated_inside_one_capability_is_malformed(self):
        doc = contract(CANONICAL, [{"id": "a.one", "callables": [{"id": "A.ONE"}, {"id": "A.ONE"}]}])
        with self.assertRaises(check.MalformedContract):
            check.analyse(doc)

    def test_malformed_input_through_the_cli_is_an_error_not_a_pass(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.json"
            path.write_text(json.dumps(contract(CANONICAL, [])), encoding="utf-8")
            self.assertEqual(check.main(["--contracts", str(path)]), 1)
            self.assertEqual(check.check_path(path)["status"], "ERROR")


class ErrorVersusNotRunTests(unittest.TestCase):
    """A named path that cannot be read must be an ERROR; only its absence is NOT_RUN."""

    def test_named_but_missing_path_is_an_error(self):
        report = check.check_path("/definitely/not/here.yaml")
        self.assertEqual(report["status"], "ERROR")

    def test_naming_the_flag_without_a_path_is_an_error(self):
        self.assertEqual(check.main(["--contracts"]), 1)

    def test_no_flag_at_all_is_not_run_and_exits_zero(self):
        self.assertEqual(check.main([]), 0)

    def test_verdict_for_a_callable_less_capability_names_the_cause(self):
        report = check.analyse(contract(CANONICAL, [cap("a.one", [])]))
        status, reason = check.verdict(report)
        self.assertEqual(status, "FAIL")
        self.assertIn("no callable", reason)


class SelfDeclaredExemptionTests(unittest.TestCase):
    """A document must not be able to exempt itself from the one-to-one rule."""

    def test_historical_api_is_refused_by_default(self):
        doc = contract(HISTORICAL, [cap("a.one", ["A.ONE", "A.TWO"])])
        self.assertEqual(check.verdict(check.analyse(doc))[0], "ERROR")

    def test_the_same_namespace_with_a_1_6_0_version_is_not_historical(self):
        # A canonical set version-bumped in the older namespace must not inherit the exemption.
        doc = contract("connectionagent.io/capability-contracts/v1.6.0", [cap("a", ["A", "B"])])
        report = check.analyse(doc)
        self.assertEqual(report["contractView"], "unknown")
        self.assertEqual(check.verdict(report)[0], "ERROR")

    def test_a_trailing_space_in_the_api_version_does_not_change_the_verdict(self):
        doc = contract("  " + HISTORICAL + "  ", [cap("a.one", ["A.ONE"])])
        self.assertEqual(check.verdict(check.analyse(doc), allow_historical=True)[0], "HISTORICAL")

    def test_historical_without_violations_is_still_historical_when_allowed(self):
        doc = contract(HISTORICAL, [cap("a.one", ["A.ONE"])])
        status, reason = check.verdict(check.analyse(doc), allow_historical=True)
        self.assertEqual(status, "HISTORICAL")
        self.assertIn("one-to-one", reason)


class DuplicateKeyTests(unittest.TestCase):
    """Duplicate mapping keys must be refused, not silently resolved to the last occurrence."""

    def _run(self, path):
        return check.check_path(path)

    def test_duplicate_yaml_capabilities_key_is_an_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "dup.yaml"
            path.write_text(
                "apiVersion: connectionagent.io/v1.6.0\n"
                "spec:\n"
                "  capabilities:\n"
                "    - id: bad\n"
                "      callables: [{id: X}, {id: Y}]\n"
                "  capabilities:\n"
                "    - id: ok\n"
                "      callables: [{id: A}]\n",
                encoding="utf-8",
            )
            self.assertEqual(self._run(path)["status"], "ERROR")

    def test_duplicate_json_key_is_an_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "dup.json"
            path.write_text(
                '{"apiVersion":"connectionagent.io/v1.6.0","spec":{"capabilities":'
                '[{"id":"bad","callables":[{"id":"X"},{"id":"Y"}]}]},'
                '"spec":{"capabilities":[{"id":"ok","callables":[{"id":"A"}]}]}}',
                encoding="utf-8",
            )
            self.assertEqual(self._run(path)["status"], "ERROR")


class ValidatorWiringTests(unittest.TestCase):
    """The gate must behave the same when driven through validate_registry.py, not only the module."""

    def _validator(self, *args):
        import subprocess as sp

        env = dict(os.environ)
        env["PYTHONPATH"] = str(ROOT / "scripts")
        return sp.run(
            [sys.executable, str(ROOT / "scripts/validate_registry.py"), *args],
            capture_output=True,
            text=True,
            env=env,
            cwd=str(ROOT),
        )

    def test_no_flag_is_not_run_and_green(self):
        result = self._validator()
        self.assertEqual(result.returncode, 0)
        self.assertIn("CAPABILITY_CALLABLE: NOT_RUN", result.stdout)

    def test_flag_without_a_path_fails(self):
        result = self._validator("--capability-contracts")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("named without a path", result.stdout + result.stderr)

    def test_a_single_dash_typo_is_rejected(self):
        result = self._validator("-capability-contracts", "x.yaml")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("unknown option", result.stdout + result.stderr)

    def test_a_violating_canonical_set_fails_the_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.json"
            path.write_text(
                json.dumps(contract(CANONICAL, [cap("a", ["A.ONE", "A.TWO"])])), encoding="utf-8"
            )
            result = self._validator("--capability-contracts", str(path))
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("CAPABILITY_CALLABLE: FAIL", result.stdout)

    def test_a_historical_set_needs_the_operator_flag(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "hist.json"
            path.write_text(
                json.dumps(contract(HISTORICAL, [cap("a", ["A.ONE"])])), encoding="utf-8"
            )
            refused = self._validator("--capability-contracts", str(path))
            self.assertNotEqual(refused.returncode, 0)
            allowed = self._validator(
                "--capability-contracts", str(path), "--allow-historical-contracts"
            )
            self.assertEqual(allowed.returncode, 0)


class AlternateKeyAmbiguityTests(unittest.TestCase):
    """A capability-like key anywhere else must not mask a violating list.

    Earlier rounds fixed ambiguity only for the exact `spec` vs root paths, which left the same defect
    reachable under any renamed or nested key. The check now locates capability-like keys
    document-wide, so the class is closed rather than one instance.
    """

    def _refused(self, document):
        with self.assertRaises(check.MalformedContract):
            check.analyse(document)

    def test_singular_key_beside_the_plural_is_refused(self):
        self._refused(
            {
                "apiVersion": CANONICAL,
                "spec": {
                    "capabilities": [cap("a", ["A"])],
                    "capability": [cap("b", ["X", "Y"])],
                },
            }
        )

    def test_a_nested_key_is_refused(self):
        self._refused(
            {
                "apiVersion": CANONICAL,
                "spec": {
                    "capabilities": [cap("a", ["A"])],
                    "contracts": {"capabilities": [cap("b", ["X", "Y"])]},
                },
            }
        )

    def test_a_capitalised_root_key_is_refused(self):
        self._refused(
            {
                "apiVersion": CANONICAL,
                "spec": {"capabilities": [cap("a", ["A"])]},
                "Capabilities": [cap("b", ["X", "Y"])],
            }
        )

    def test_a_metadata_key_is_refused(self):
        self._refused(
            {
                "apiVersion": CANONICAL,
                "spec": {"capabilities": [cap("a", ["A"])]},
                "metadata": {"capabilities": [cap("b", ["X", "Y"])]},
            }
        )

    def test_a_deeply_nested_key_is_refused(self):
        self._refused(
            {
                "apiVersion": CANONICAL,
                "spec": {
                    "capabilities": [cap("a", ["A"])],
                    "x": {"y": {"capabilities": [cap("b", ["X", "Y"])]}},
                },
            }
        )

    def test_a_single_location_still_passes(self):
        report = check.analyse(contract(CANONICAL, [cap("a", ["A"])]))
        self.assertEqual(check.verdict(report)[0], "PASS")


if __name__ == "__main__":
    unittest.main()
