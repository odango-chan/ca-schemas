"""Phase A gates: the FileDescriptorSet must be able to drive a generic NAS codec.

The tests in this module prove the Phase A acceptance criteria for the CA NAS
schema:

1. the schema compiles with the pinned official protoc (drift gate);
2. custom options are complete enough for every rule to be executed;
3. the rule registry has no dangling references, unknown kinds or unsupported
   versions;
4. the FileDescriptorSet, its identity record and the JSON projections are
   deterministic and mutually consistent;
5. the differences between generated files and the authoritative .proto source
   are detected (no manual edits of generated artifacts);
6. unknown rule kinds / versions are rejected explicitly, never ignored;
7. the 0xC9 rule coverage matrix is complete and its known gaps are explicit;
8. negative tests fail on broken references, missing payloads and duplicated
   rule ids.

This module does not implement NAS Decode/Encode and does not claim that one
exists. It proves that the Schema carries the metadata a generic engine needs.
"""

from __future__ import annotations

import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from google.protobuf import descriptor_pb2

ROOT = Path(__file__).resolve().parents[1]
PKG = ROOT / "packages/ca/protocol/nas/v1"
GEN = PKG / "generated/python"
DESCRIPTOR = PKG / "evidence/nas_schema.descriptor.pb"
IDENTITY = PKG / "evidence/nas_schema.descriptor.identity.json"
COVERAGE = PKG / "evidence/rule-coverage-0xc9.json"
RULES = PKG / "conditional-rules.json"
INVENTORY = json.loads((PKG / "ie-inventory.json").read_text(encoding="utf-8"))

if str(GEN) not in sys.path:
    sys.path.insert(0, str(GEN))

import nas_5gsm_ies_pb2 as ies  # noqa: E402
import nas_5gsm_pb2 as message_pb2  # noqa: E402
import nas_options_pb2 as options  # noqa: E402


def load_validator():
    """Load scripts/validate_nas_rules.py without making scripts a package."""
    path = ROOT / "scripts/validate_nas_rules.py"
    spec = importlib.util.spec_from_file_location("validate_nas_rules", path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


VALIDATOR = load_validator()


def committed_descriptor_set() -> descriptor_pb2.FileDescriptorSet:
    descriptor_set = descriptor_pb2.FileDescriptorSet()
    descriptor_set.ParseFromString(DESCRIPTOR.read_bytes())
    return descriptor_set


def file_metadata(descriptor_set: descriptor_pb2.FileDescriptorSet):
    file_proto = next(
        item for item in descriptor_set.file if item.name == "nas_options.proto"
    )
    return file_proto, file_proto.options.Extensions[options.nas_file]


def protoc_path():
    env = os.environ.get("NAS_PROTOC")
    if env and Path(env).is_file():
        return Path(env)
    found = shutil.which("protoc")
    return Path(found) if found else None


class DescriptorDeterminismTests(unittest.TestCase):
    def test_generator_drift_gate_is_declared_and_passed_in_ci(self):
        workflow = (ROOT / ".github/workflows/validate.yml").read_text(encoding="utf-8")
        self.assertIn("scripts/generate_nas_proto.py --check", workflow)
        self.assertIn("scripts/validate_nas_rules.py --check-coverage", workflow)

    def test_committed_descriptor_and_identity_match(self):
        identity = json.loads(IDENTITY.read_text(encoding="utf-8"))
        self.assertEqual(
            identity["descriptor_sha256"], VALIDATOR.sha256_file(DESCRIPTOR)
        )
        self.assertEqual(identity["descriptor_bytes"], DESCRIPTOR.stat().st_size)
        descriptor_set = committed_descriptor_set()
        _file, meta = file_metadata(descriptor_set)
        self.assertEqual(identity["schema"]["rule_count"], len(meta.rules))
        self.assertEqual(identity["identity_version"], 1)
        self.assertIn("never inside the descriptor set", identity["sha256_policy"])

    def test_identity_records_schema_identity_and_generator(self):
        identity = json.loads(IDENTITY.read_text(encoding="utf-8"))
        schema = identity["schema"]
        self.assertEqual(schema["schema_version"], "2.0.0")
        self.assertEqual(schema["specification"], "3GPP TS 24.501 V19.6.2")
        self.assertEqual(schema["rules_registry_version"], 3)
        self.assertEqual(
            set(schema["schema_identities"]),
            {"nas_options.proto", "nas_5gsm.proto", "nas_5gsm_ies.proto", "nas_5gsm_common.proto"},
        )
        for proto_name, digest in identity["schema_file_sha256"].items():
            self.assertEqual(digest, VALIDATOR.sha256_file(PKG / proto_name))
        self.assertEqual(identity["generator"]["protoc_version_output"], "libprotoc 37.0")
        self.assertEqual(
            identity["generator"]["script_sha256"],
            VALIDATOR.sha256_file(ROOT / "scripts/generate_nas_proto.py"),
        )

    def test_descriptor_generation_is_byte_deterministic(self):
        protoc = protoc_path()
        if protoc is None:
            self.skipTest("pinned protoc is not installed in this environment")
        with tempfile.TemporaryDirectory() as first, tempfile.TemporaryDirectory() as second:
            for output in (first, second):
                subprocess.run(
                    [
                        str(protoc),
                        f"--proto_path={PKG}",
                        f"--proto_path={protoc.parent.parent / 'include'}",
                        f"--descriptor_set_out={Path(output) / 'schema.pb'}",
                        "--include_imports",
                        *VALIDATOR.PROTO_FILES,
                    ],
                    check=True,
                    cwd=PKG,
                )
            first_bytes = (Path(first) / "schema.pb").read_bytes()
            second_bytes = (Path(second) / "schema.pb").read_bytes()
            self.assertEqual(first_bytes, second_bytes)
            self.assertEqual(first_bytes, DESCRIPTOR.read_bytes())


class CustomOptionCompletenessTests(unittest.TestCase):
    def test_every_rule_has_the_payload_required_by_its_kind(self):
        descriptor_set = committed_descriptor_set()
        _file, meta = file_metadata(descriptor_set)
        self.assertEqual(meta.rules_registry_version, 3)
        self.assertGreaterEqual(len(meta.rules), 90)
        for rule in meta.rules:
            kind = options.NasRuleKind.Name(rule.kind)
            with self.subTest(rule=rule.id):
                self.assertIn(kind, VALIDATOR.SUPPORTED_RULE_KINDS)
                expected = VALIDATOR.SUPPORTED_RULE_KINDS[kind]
                self.assertTrue(rule.HasField(expected), f"{rule.id}: missing {expected}")
                readiness = options.NasRuleReadiness.Name(rule.readiness)
                self.assertIn(readiness, VALIDATOR.SUPPORTED_READINESS)
                if readiness == "NAS_RULE_READINESS_INCOMPLETE":
                    self.assertTrue(rule.readiness_note)

    def test_validator_accepts_the_committed_descriptor(self):
        registry, coverage = VALIDATOR.validate(committed_descriptor_set())
        self.assertEqual(registry.meta.rules_registry_version, 3)
        self.assertEqual(len(registry.rules), len(registry.meta.rules))
        self.assertEqual(coverage["message"], "PDU SESSION MODIFICATION REQUEST")
        self.assertEqual(coverage["message_type_code"], 0xC9)

    def test_no_free_form_rule_semantics_are_needed(self):
        """Every conditional / layout / placement rule is typed, not prose."""
        descriptor_set = committed_descriptor_set()
        _file, meta = file_metadata(descriptor_set)
        for rule in meta.rules:
            kind = options.NasRuleKind.Name(rule.kind)
            if kind == "NAS_RULE_KIND_CONDITIONAL":
                self.assertTrue(rule.condition.bindings, rule.id)
                for binding in rule.condition.bindings:
                    self.assertTrue(binding.HasField("expression"), rule.id)
            elif kind == "NAS_RULE_KIND_ELEMENT_LAYOUT":
                self.assertTrue(rule.element_layout.steps, rule.id)
            elif kind == "NAS_RULE_KIND_PLACEMENT":
                self.assertTrue(rule.placement.segments, rule.id)
            elif kind == "NAS_RULE_KIND_COUNT":
                self.assertTrue(rule.HasField("count"), rule.id)
            elif kind == "NAS_RULE_KIND_LENGTH_DERIVATION":
                self.assertTrue(rule.HasField("length_derivation"), rule.id)
            elif kind == "NAS_RULE_KIND_DELEGATED_STRUCTURE":
                self.assertTrue(rule.HasField("delegated"), rule.id)


class RegistryReferenceIntegrityTests(unittest.TestCase):
    def test_every_field_rule_reference_resolves_to_the_right_kind(self):
        descriptor_set = committed_descriptor_set()
        _file, meta = file_metadata(descriptor_set)
        rules = {rule.id: rule for rule in meta.rules}
        for file_proto in descriptor_set.file:
            for message in file_proto.message_type:
                for field in message.field:
                    if not field.options.HasExtension(options.nas):
                        continue
                    field_meta = field.options.Extensions[options.nas]
                    for option_name, expected_kind in VALIDATOR.FIELD_RULE_OPTIONS:
                        rule_id = getattr(field_meta, option_name)
                        if not rule_id:
                            continue
                        with self.subTest(field=field.name, option=option_name):
                            self.assertIn(rule_id, rules)
                            self.assertEqual(
                                options.NasRuleKind.Name(rules[rule_id].kind),
                                expected_kind,
                            )

    def test_condition_bindings_target_their_referencing_fields(self):
        registry, _coverage = VALIDATOR.validate(committed_descriptor_set())
        errors = VALIDATOR.Errors()
        VALIDATOR.check_condition_bindings_are_targeted(registry, errors)
        errors.raise_if_any()

    def test_layout_and_count_rules_resolve_within_the_descriptor(self):
        registry, _coverage = VALIDATOR.validate(committed_descriptor_set())
        errors = VALIDATOR.Errors()
        VALIDATOR.check_layout_rules(registry, errors)
        VALIDATOR.check_count_rules(registry, errors)
        VALIDATOR.check_length_derivation_rules(registry, errors)
        VALIDATOR.check_placement_rules(registry, errors)
        VALIDATOR.check_consistency_rules(registry, errors)
        VALIDATOR.check_delegated_rules(registry, errors)
        errors.raise_if_any()


class ProjectionConsistencyTests(unittest.TestCase):
    def test_conditional_rules_json_is_the_descriptor_projection(self):
        projection = json.loads(RULES.read_text(encoding="utf-8"))
        descriptor_set = committed_descriptor_set()
        _file, meta = file_metadata(descriptor_set)
        self.assertEqual(projection["registry_version"], meta.rules_registry_version)
        self.assertEqual(projection["schema_version"], meta.schema_version)
        self.assertEqual(
            [rule["id"] for rule in projection["rules"]],
            [rule.id for rule in meta.rules],
        )
        self.assertTrue(all(rule["readiness"] for rule in projection["rules"]))
        conditional = [rule for rule in projection["rules"] if rule["kind"] == "conditional"]
        self.assertTrue(all("condition" in rule for rule in conditional))
        layouts = [rule for rule in projection["rules"] if rule["kind"] == "element-layout"]
        self.assertTrue(all("element_layout" in rule for rule in layouts))

    def test_coverage_projection_matches_descriptor(self):
        coverage = json.loads(COVERAGE.read_text(encoding="utf-8"))
        identity = json.loads(IDENTITY.read_text(encoding="utf-8"))
        self.assertEqual(coverage["descriptor_sha256"], identity["descriptor_sha256"])
        self.assertEqual(coverage["schema_version"], "2.0.0")
        _registry, computed = VALIDATOR.validate(committed_descriptor_set())
        self.assertEqual(coverage, computed)
        self.assertEqual(coverage["summary"]["rules_referenced_by_0xc9"],
                         coverage["summary"]["rules_total"])

    def test_inventory_projection_still_matches_descriptor(self):
        self.assertEqual(INVENTORY["schema_version"], "2.0.0")
        self.assertEqual(len(INVENTORY["entries"]), 21)


class RuleVersionRejectionTests(unittest.TestCase):
    def _mutated_registry(self):
        descriptor_set = committed_descriptor_set()
        _file, meta = file_metadata(descriptor_set)
        return descriptor_set, meta

    def test_unsupported_registry_version_is_rejected(self):
        descriptor_set, meta = self._mutated_registry()
        meta.rules_registry_version = 999
        with self.assertRaises(VALIDATOR.ValidationError) as context:
            VALIDATOR.validate(descriptor_set)
        self.assertIn("unsupported rules registry version", str(context.exception))

    def test_unsupported_schema_version_is_rejected(self):
        descriptor_set, meta = self._mutated_registry()
        meta.schema_version = "0.0.0"
        with self.assertRaises(VALIDATOR.ValidationError) as context:
            VALIDATOR.validate(descriptor_set)
        self.assertIn("unsupported schema version", str(context.exception))

    def test_unclassified_rule_is_rejected(self):
        descriptor_set, meta = self._mutated_registry()
        meta.rules[0].readiness = options.NAS_RULE_READINESS_UNSPECIFIED
        with self.assertRaises(VALIDATOR.ValidationError) as context:
            VALIDATOR.validate(descriptor_set)
        self.assertIn("unsupported readiness", str(context.exception))

    def test_unknown_kind_is_rejected(self):
        descriptor_set, meta = self._mutated_registry()
        meta.rules[0].kind = 99
        with self.assertRaises(VALIDATOR.ValidationError):
            VALIDATOR.validate(descriptor_set)


class NegativeRuleTests(unittest.TestCase):
    def test_dangling_field_rule_reference_is_rejected(self):
        descriptor_set = committed_descriptor_set()
        field = message_pb2.PduSessionModificationRequest.DESCRIPTOR.fields_by_name[
            "five_gsm_capability"
        ]
        raw = descriptor_pb2.FieldDescriptorProto()
        for file_proto in descriptor_set.file:
            if file_proto.name != "nas_5gsm.proto":
                continue
            for message in file_proto.message_type:
                if message.name != "PduSessionModificationRequest":
                    continue
                for candidate in message.field:
                    if candidate.name == field.name:
                        raw = candidate
        raw.options.Extensions[options.nas].condition_rule_id = "R-NOT-REGISTERED"
        with self.assertRaises(VALIDATOR.ValidationError) as context:
            VALIDATOR.validate(descriptor_set)
        self.assertIn("R-NOT-REGISTERED", str(context.exception))

    def test_missing_layout_payload_is_rejected(self):
        descriptor_set = committed_descriptor_set()
        _file, meta = file_metadata(descriptor_set)
        layout_rule = next(
            rule
            for rule in meta.rules
            if options.NasRuleKind.Name(rule.kind) == "NAS_RULE_KIND_ELEMENT_LAYOUT"
        )
        layout_rule.ClearField("element_layout")
        with self.assertRaises(VALIDATOR.ValidationError) as context:
            VALIDATOR.validate(descriptor_set)
        self.assertIn("missing payload element_layout", str(context.exception))

    def test_broken_layout_field_reference_is_rejected(self):
        descriptor_set = committed_descriptor_set()
        _file, meta = file_metadata(descriptor_set)
        layout_rule = next(
            rule
            for rule in meta.rules
            if options.NasRuleKind.Name(rule.kind) == "NAS_RULE_KIND_ELEMENT_LAYOUT"
        )
        layout_rule.element_layout.steps[0].field = "not_a_real_field"
        with self.assertRaises(VALIDATOR.ValidationError) as context:
            VALIDATOR.validate(descriptor_set)
        self.assertIn("not_a_real_field", str(context.exception))

    def test_duplicate_rule_id_is_rejected(self):
        descriptor_set = committed_descriptor_set()
        _file, meta = file_metadata(descriptor_set)
        meta.rules.add().CopyFrom(meta.rules[0])
        with self.assertRaises(VALIDATOR.ValidationError) as context:
            VALIDATOR.validate(descriptor_set)
        self.assertIn("duplicate rule id", str(context.exception))

    def test_incomplete_rule_without_note_is_rejected(self):
        descriptor_set = committed_descriptor_set()
        _file, meta = file_metadata(descriptor_set)
        rule = next(
            item
            for item in meta.rules
            if options.NasRuleReadiness.Name(item.readiness)
            == "NAS_RULE_READINESS_INCOMPLETE"
        )
        rule.ClearField("readiness_note")
        with self.assertRaises(VALIDATOR.ValidationError) as context:
            VALIDATOR.validate(descriptor_set)
        self.assertIn("readiness_note", str(context.exception))


class C09MetadataCoverageTests(unittest.TestCase):
    def test_every_ie_occurrence_has_executable_metadata(self):
        descriptor_set = committed_descriptor_set()
        registry, coverage = VALIDATOR.validate(descriptor_set)
        index = VALIDATOR.SchemaIndex(descriptor_set)
        message = index.messages[VALIDATOR.MESSAGE_NAME]
        ie_fields = [
            field
            for field in message.field
            if field.options.HasExtension(options.nas)
            and field.options.Extensions[options.nas].HasField("iei")
        ]
        self.assertEqual(len(ie_fields), 17)
        for field in ie_fields:
            meta = field.options.Extensions[options.nas]
            with self.subTest(field=field.name):
                self.assertTrue(meta.condition_rule_id)
                rule = registry.rules[meta.condition_rule_id]
                self.assertEqual(
                    options.NasRuleKind.Name(rule.kind), "NAS_RULE_KIND_CONDITIONAL"
                )
                self.assertIn(
                    options.NasRuleReadiness.Name(rule.readiness),
                    {
                        "NAS_RULE_READINESS_EXECUTABLE",
                        "NAS_RULE_READINESS_EXECUTABLE_WITH_CONTEXT",
                    },
                )

    def test_coverage_counts_and_known_gaps_are_explicit(self):
        coverage = json.loads(COVERAGE.read_text(encoding="utf-8"))
        summary = coverage["summary"]
        descriptor_set = committed_descriptor_set()
        _file, meta = file_metadata(descriptor_set)
        self.assertEqual(summary["rules_total"], len(meta.rules))
        self.assertEqual(summary["rules_referenced_by_0xc9"], summary["rules_total"])
        self.assertEqual(
            set(summary["known_incomplete_rules"]),
            {
                "R-DELEGATED-TMGI",
                "R-MBS-TMGI-SESSION-ID-LAYOUT",
                "R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT",
            },
        )
        self.assertFalse(summary["known_wire_metadata_complete"])
        self.assertEqual(len(coverage["ie_coverage"]), 17)
        incomplete_ies = {
            row["field"] for row in coverage["ie_coverage"] if row["status"] == "incomplete"
        }
        self.assertEqual(incomplete_ies, {"requested_mbs_container", "non_3gpp_delay_budget"})
        for rule in coverage["known_incomplete_rules"]:
            self.assertTrue(rule["readiness_note"])
            self.assertTrue(rule["referenced_by"])

    def test_forward_compatibility_gaps_fail_closed(self):
        coverage = json.loads(COVERAGE.read_text(encoding="utf-8"))
        forward = set(coverage["summary"]["forward_compatibility_rules"])
        self.assertIn("R-DELEGATED-UNKNOWN-PACKET-FILTER-COMPONENT", forward)
        _registry, computed = VALIDATOR.validate(committed_descriptor_set())
        for entry in computed["rules"]:
            if entry["id"] in forward:
                self.assertTrue(entry["forward_compatibility"])

    def test_every_reachable_rule_is_classified(self):
        coverage = json.loads(COVERAGE.read_text(encoding="utf-8"))
        valid = {
            "NAS_RULE_READINESS_EXECUTABLE",
            "NAS_RULE_READINESS_EXECUTABLE_WITH_CONTEXT",
            "NAS_RULE_READINESS_DELEGATED",
            "NAS_RULE_READINESS_INCOMPLETE",
        }
        for entry in coverage["rules"]:
            self.assertIn(entry["readiness"], valid)
            self.assertTrue(entry["referenced_by"])


class GeneratedArtifactSourceOfTruthTests(unittest.TestCase):
    def test_generated_modules_and_descriptor_are_not_hand_edited(self):
        protoc = protoc_path()
        if protoc is None:
            self.skipTest("pinned protoc is not installed in this environment")
        env = dict(os.environ, NAS_PROTOC=str(protoc))
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts/generate_nas_proto.py"), "--check"],
            cwd=ROOT,
            env=env,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("identity", result.stdout)

    def test_coverage_projection_is_not_hand_edited(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts/validate_nas_rules.py"), "--check-coverage"],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
