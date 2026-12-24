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
PROTO_FILES = [
    "nas_5gsm_common.proto",
    "nas_5gmm_common.proto",
    "nas_common_ies.proto",
    "nas_5gsm_ies.proto",
    "nas_5gmm_ies.proto",
    "nas_rules.proto",
    "nas_5gsm.proto",
    "nas_5gmm.proto",
]
DESCRIPTOR = PKG / "evidence/nas_schema.descriptor.pb"
IDENTITY = PKG / "evidence/nas_schema.descriptor.identity.json"
COVERAGE = PKG / "evidence/rule-coverage-0xc9.json"
RULES = PKG / "conditional-rules.json"
INVENTORY = json.loads((PKG / "ie-inventory.json").read_text(encoding="utf-8"))

if str(GEN) not in sys.path:
    sys.path.insert(0, str(GEN))

import nas_5gsm_ies_pb2 as ies  # noqa: E402
import nas_5gsm_pb2 as message_pb2  # noqa: E402
from nascodec.v1 import nas_options_pb2 as options  # noqa: E402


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
        item for item in descriptor_set.file if item.name == "nas_rules.proto"
    )
    return file_proto, file_proto.options.Extensions[options.nas_file]


def descriptor_message(
    descriptor_set: descriptor_pb2.FileDescriptorSet, full_name: str
) -> descriptor_pb2.DescriptorProto:
    """Return a DescriptorProto from the descriptor set by fully-qualified name."""
    for file_proto in descriptor_set.file:
        prefix = file_proto.package
        stack: list[tuple[str, list[descriptor_pb2.DescriptorProto]]] = [
            (prefix, list(file_proto.message_type))
        ]
        while stack:
            message_prefix, messages = stack.pop()
            for message in messages:
                name = f"{message_prefix}.{message.name}" if message_prefix else message.name
                if name == full_name:
                    return message
                stack.append((name, list(message.nested_type)))
    raise KeyError(full_name)


def rule_by_id(meta, rule_id: str):  # noqa: ANN001, ANN201
    for rule in meta.rules:
        if rule.id == rule_id:
            return rule
    raise KeyError(rule_id)


def layout_rule(descriptor_set: descriptor_pb2.FileDescriptorSet, rule_id: str):  # noqa: ANN201
    _, meta = file_metadata(descriptor_set)
    return rule_by_id(meta, rule_id)


def validate_error(descriptor_set: descriptor_pb2.FileDescriptorSet) -> str:
    """Return the validator error text, failing the test if it accepts the input."""
    try:
        VALIDATOR.validate(descriptor_set)
    except VALIDATOR.ValidationError as exc:
        return str(exc)
    raise AssertionError("validator accepted the mutated descriptor set")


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
        self.assertEqual(schema["schema_version"], "2.4.0")
        self.assertEqual(schema["specification"], "3GPP TS 24.501 V19.6.2")
        self.assertEqual(schema["rules_registry_version"], 8)
        self.assertEqual(
            set(schema["schema_identities"]),
            set(PROTO_FILES),
        )
        for proto_name, digest in identity["schema_file_sha256"].items():
            self.assertEqual(digest, VALIDATOR.sha256_text_file(PKG / proto_name))
        self.assertEqual(identity["generator"]["protoc_version_output"], "libprotoc 37.0")
        self.assertEqual(
            identity["generator"]["script_sha256"],
            VALIDATOR.sha256_text_file(ROOT / "scripts/generate_nas_proto.py"),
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
                        f"--proto_path={ROOT / 'contracts'}",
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
        self.assertEqual(meta.rules_registry_version, 8)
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

    def test_registration_capability_inclusion_is_semantic_only(self):
        descriptor_set = committed_descriptor_set()
        _file, meta = file_metadata(descriptor_set)
        for rule_id, field_name in (
            ("R-REGREQ-FIVE-GMM-CAPABILITY", "five_gmm_capability"),
            ("R-REGREQ-UE-SECURITY-CAPABILITY", "ue_security_capability"),
        ):
            with self.subTest(rule=rule_id):
                rule = next(item for item in meta.rules if item.id == rule_id)
                self.assertEqual(rule.readiness, options.NAS_RULE_READINESS_SEMANTIC_ONLY)
                self.assertEqual(len(rule.condition.bindings), 1)
                binding = rule.condition.bindings[0]
                self.assertEqual(binding.field.field, field_name)
                self.assertEqual(binding.scope, options.NAS_CONDITION_SCOPE_ENCODE)
                self.assertEqual(
                    binding.presence_relation,
                    options.NAS_CONDITION_PRESENCE_RELATION_SUFFICIENT_ONLY,
                )
                self.assertEqual(
                    list(getattr(binding.expression, "not").operand.integer_values),
                    [3],
                )

    def test_ue_security_capability_spare_octets_have_explicit_presence(self):
        message = descriptor_message(
            committed_descriptor_set(), "ca.protocol.nas.v1.UeSecurityCapability"
        )
        for octet in range(5, 9):
            with self.subTest(octet=octet):
                field = next(item for item in message.field
                             if item.name == f"spare_octet_{octet}")
                self.assertTrue(field.proto3_optional)
                meta = field.options.Extensions[options.nas]
                self.assertEqual((meta.bit_octet, meta.bit_msb, meta.bit_width),
                                 (octet, 8, 8))
                self.assertTrue(meta.HasField("value_min"))
                self.assertTrue(meta.HasField("value_max"))
                self.assertEqual((meta.value_min, meta.value_max), (0, 0))
                self.assertEqual(meta.presence, options.NAS_IE_PRESENCE_OPTIONAL)

    def test_validator_accepts_the_committed_descriptor(self):
        registry, coverage = VALIDATOR.validate(committed_descriptor_set())
        self.assertEqual(registry.meta.rules_registry_version, 8)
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
        self.assertEqual(coverage["schema_version"], "2.4.0")
        _registry, computed = VALIDATOR.validate(committed_descriptor_set())
        self.assertEqual(coverage, computed)
        self.assertEqual(coverage["summary"]["rules_referenced_by_0xc9"], 108)
        self.assertGreater(coverage["summary"]["rules_total"], 108)

    def test_inventory_projection_still_matches_descriptor(self):
        self.assertEqual(INVENTORY["schema_version"], "2.4.0")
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
    def test_condition_binding_without_presence_relation_is_rejected(self):
        descriptor_set = committed_descriptor_set()
        _file, meta = file_metadata(descriptor_set)
        rule = next(
            item
            for item in meta.rules
            if options.NasRuleKind.Name(item.kind) == "NAS_RULE_KIND_CONDITIONAL"
        )
        rule.condition.bindings[0].presence_relation = (
            options.NAS_CONDITION_PRESENCE_RELATION_UNSPECIFIED
        )
        with self.assertRaises(VALIDATOR.ValidationError) as context:
            VALIDATOR.validate(descriptor_set)
        self.assertIn("unsupported presence_relation", str(context.exception))

    def test_condition_binding_with_unknown_presence_relation_is_rejected(self):
        descriptor_set = committed_descriptor_set()
        _file, meta = file_metadata(descriptor_set)
        rule = next(
            item
            for item in meta.rules
            if options.NasRuleKind.Name(item.kind) == "NAS_RULE_KIND_CONDITIONAL"
        )
        rule.condition.bindings[0].presence_relation = 99
        with self.assertRaises(VALIDATOR.ValidationError):
            VALIDATOR.validate(descriptor_set)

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


class PresenceRelationTests(unittest.TestCase):
    """Phase 2-F.3: the condition binding carries the explicit relation."""

    def test_every_binding_declares_a_supported_relation(self):
        descriptor_set = committed_descriptor_set()
        _file, meta = file_metadata(descriptor_set)
        seen = 0
        for rule in meta.rules:
            if options.NasRuleKind.Name(rule.kind) != "NAS_RULE_KIND_CONDITIONAL":
                continue
            for binding in rule.condition.bindings:
                seen += 1
                relation = options.NasConditionPresenceRelation.Name(
                    binding.presence_relation
                )
                self.assertIn(relation, VALIDATOR.SUPPORTED_PRESENCE_RELATIONS)
        self.assertEqual(seen, 489)

    def test_projection_carries_presence_relation(self):
        rules = json.loads(RULES.read_text(encoding="utf-8"))
        counts: dict[str, int] = {}
        bindings = 0
        for rule in rules["rules"]:
            if rule["kind"] != "conditional":
                continue
            for binding in rule["condition"]["bindings"]:
                bindings += 1
                relation = binding.get("presence_relation")
                self.assertIn(
                    relation,
                    {"necessary-only", "sufficient-only", "biconditional", "advisory"},
                    rule["id"],
                )
                counts[relation] = counts.get(relation, 0) + 1
        self.assertEqual(bindings, 489)
        self.assertEqual(
            counts,
            {"necessary-only": 76, "sufficient-only": 206, "advisory": 1, "biconditional": 206},
        )

    def test_relation_distribution_matches_the_source_review(self):
        descriptor_set = committed_descriptor_set()
        _file, meta = file_metadata(descriptor_set)
        counts: dict[str, int] = {}
        for rule in meta.rules:
            if options.NasRuleKind.Name(rule.kind) != "NAS_RULE_KIND_CONDITIONAL":
                continue
            relation = options.NasConditionPresenceRelation.Name(
                rule.condition.bindings[0].presence_relation
            )
            counts[relation] = counts.get(relation, 0) + 1
        self.assertEqual(
            counts,
            {
                "NAS_CONDITION_PRESENCE_RELATION_NECESSARY_ONLY": 76,
                "NAS_CONDITION_PRESENCE_RELATION_SUFFICIENT_ONLY": 206,
                "NAS_CONDITION_PRESENCE_RELATION_ADVISORY": 1,
                "NAS_CONDITION_PRESENCE_RELATION_BICONDITIONAL": 97,
            },
        )

    def test_confirmed_phase_2f3_rules_match_the_protocol_review(self):
        descriptor_set = committed_descriptor_set()
        _file, meta = file_metadata(descriptor_set)
        expected = {
            "R-DLNASTRANSPORT-BACK-OFF-TIMER-VALUE": (
                "NAS_CONDITION_PRESENCE_RELATION_NECESSARY_ONLY"
            ),
            "R-ULNASTRANSPORT-NON-3GPP-ACCESS-PATH-SWITCHING-INDICATION": (
                "NAS_CONDITION_PRESENCE_RELATION_NECESSARY_ONLY"
            ),
            "R-PDUSESSMODREJ-RE-ATTEMPT-INDICATOR": (
                "NAS_CONDITION_PRESENCE_RELATION_NECESSARY_ONLY"
            ),
            "R-PDUSESSESTREJ-BACK-OFF-TIMER-VALUE": (
                "NAS_CONDITION_PRESENCE_RELATION_NECESSARY_ONLY"
            ),
            "R-REGACC-T3512-VALUE": (
                "NAS_CONDITION_PRESENCE_RELATION_SUFFICIENT_ONLY"
            ),
            "R-AUTHFAIL-AUTHENTICATION-FAILURE-PARAMETER": (
                "NAS_CONDITION_PRESENCE_RELATION_BICONDITIONAL"
            ),
            "R-ULNASTRANSPORT-PDU-SESSION-ID": (
                "NAS_CONDITION_PRESENCE_RELATION_BICONDITIONAL"
            ),
            "R-TMGI-MCC-MNC-PRESENCE": (
                "NAS_CONDITION_PRESENCE_RELATION_BICONDITIONAL"
            ),
        }
        for rule_id, relation in expected.items():
            rule = rule_by_id(meta, rule_id)
            self.assertEqual(
                options.NasConditionPresenceRelation.Name(
                    rule.condition.bindings[0].presence_relation
                ),
                relation,
                rule_id,
            )

    def test_conditional_block_rules_remain_biconditional(self):
        descriptor_set = committed_descriptor_set()
        _file, meta = file_metadata(descriptor_set)
        rules = {rule.id: rule for rule in meta.rules}

        def walk_steps(steps):
            for step in steps:
                yield step
                yield from walk_steps(step.steps)

        checked = set()
        for rule in meta.rules:
            if options.NasRuleKind.Name(rule.kind) != "NAS_RULE_KIND_ELEMENT_LAYOUT":
                continue
            for step in walk_steps(rule.element_layout.steps):
                if not step.condition_rule_id:
                    continue
                condition = rules[step.condition_rule_id]
                for binding in condition.condition.bindings:
                    self.assertEqual(
                        options.NasConditionPresenceRelation.Name(
                            binding.presence_relation
                        ),
                        "NAS_CONDITION_PRESENCE_RELATION_BICONDITIONAL",
                        step.condition_rule_id,
                    )
                checked.add(step.condition_rule_id)
        self.assertEqual(len(checked), 56)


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
                # five_gsm_cause is genuinely optional in 0xC9: clause 8.3.7.3
                # is a purpose statement, not an independently evaluable
                # inclusion condition, so no condition rule is required.
                if not meta.HasField("condition_rule_id"):
                    continue
                rule = registry.rules[meta.condition_rule_id]
                self.assertEqual(
                    options.NasRuleKind.Name(rule.kind), "NAS_RULE_KIND_CONDITIONAL"
                )
                self.assertIn(
                    options.NasRuleReadiness.Name(rule.readiness),
                    {
                        "NAS_RULE_READINESS_EXECUTABLE",
                        "NAS_RULE_READINESS_EXECUTABLE_WITH_CONTEXT",
                        "NAS_RULE_READINESS_SEMANTIC_ONLY",
                    },
                )

    def test_coverage_counts_and_known_gaps_are_explicit(self):
        coverage = json.loads(COVERAGE.read_text(encoding="utf-8"))
        summary = coverage["summary"]
        descriptor_set = committed_descriptor_set()
        _file, meta = file_metadata(descriptor_set)
        self.assertEqual(summary["rules_total"], len(meta.rules))
        self.assertEqual(summary["rules_referenced_by_0xc9"], 108)
        self.assertGreater(summary["rules_total"], summary["rules_referenced_by_0xc9"])
        # The readiness histogram is the 0xC9-reachable subset (the Phase A rule
        # family); rules_total covers the whole schema rule registry. Both are
        # recomputed from the descriptor on every run, never copied from a report.
        self.assertEqual(
            sum(summary["readiness"].values()), summary["rules_referenced_by_0xc9"]
        )
        self.assertEqual(summary["rules_referenced_by_0xc9"], 108)
        self.assertEqual(
            summary["readiness"],
            {
                "NAS_RULE_READINESS_EXECUTABLE": 74,
                "NAS_RULE_READINESS_SEMANTIC_ONLY": 16,
                "NAS_RULE_READINESS_DELEGATED": 16,
                "NAS_RULE_READINESS_INCOMPLETE": 2,
            },
        )
        self.assertEqual(
            set(summary["known_incomplete_rules"]),
            {"R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT"},
        )
        self.assertIn(
            "R-DELEGATED-UNKNOWN-PACKET-FILTER-COMPONENT",
            summary["forward_compatibility_rules"],
        )
        self.assertFalse(summary["known_wire_metadata_complete"])
        self.assertEqual(len(coverage["ie_coverage"]), 17)
        incomplete_ies = {
            row["field"] for row in coverage["ie_coverage"] if row["status"] == "incomplete"
        }
        self.assertEqual(incomplete_ies, {"non_3gpp_delay_budget"})
        for rule in coverage["known_incomplete_rules"]:
            self.assertTrue(rule["readiness_note"])
            self.assertTrue(rule["referenced_by"])

    def test_full_schema_coverage_projection_matches_descriptor(self):
        coverage_path = PKG / "evidence/coverage-full.json"
        self.assertTrue(coverage_path.is_file(), "evidence/coverage-full.json is missing")
        coverage = json.loads(coverage_path.read_text(encoding="utf-8"))
        counts = coverage["counts"]
        self.assertEqual(counts["messages_total"], 58)
        self.assertEqual(counts["messages_5gmm"], 37)
        self.assertEqual(counts["messages_5gsm"], 20)
        self.assertEqual(counts["security_protected_wrappers"], 1)
        self.assertEqual(counts["message_content_rows_total"], 669)
        self.assertEqual(counts["message_content_rows_header_fields"], 196)
        self.assertEqual(counts["message_content_rows_spare_half_octets"], 46)
        self.assertEqual(counts["message_content_rows_ie_occurrences"], 427)
        self.assertEqual(counts["ie_occurrences_total"], 427)
        self.assertEqual(counts["ie_occurrences_iei_bearing"], 365)
        self.assertEqual(counts["ie_occurrences_mandatory_imperative"], 62)
        self.assertEqual(counts["ie_definitions_total"], 177)
        self.assertEqual(
            counts["ie_definitions_structurally_complete"]
            + counts["ie_definitions_partial"],
            177,
        )
        self.assertEqual(counts["ie_definitions_partial"], 0)
        self.assertGreater(counts["ie_definitions_with_external_delegation"], 0)
        # The projection must be reproducible from the committed descriptor.
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts/nas_coverage_report.py"), "--check"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_tmgi_is_no_longer_an_incomplete_rule_family(self):
        coverage = json.loads(COVERAGE.read_text(encoding="utf-8"))
        self.assertNotIn(
            "R-MBS-TMGI-SESSION-ID-LAYOUT",
            coverage["summary"]["known_incomplete_rules"],
        )
        self.assertNotIn(
            "R-DELEGATED-TMGI",
            coverage["summary"]["known_incomplete_rules"],
        )
        rows = {row["field"]: row for row in coverage["ie_coverage"]}
        self.assertNotEqual(rows["requested_mbs_container"]["status"], "incomplete")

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
            "NAS_RULE_READINESS_SEMANTIC_ONLY",
            "NAS_RULE_READINESS_DELEGATED",
            "NAS_RULE_READINESS_INCOMPLETE",
        }
        for entry in coverage["rules"]:
            self.assertIn(entry["readiness"], valid)
            self.assertTrue(entry["referenced_by"])


class TmgiLengthModelTests(unittest.TestCase):
    """P1-01: the embedded TMGI length model is executable, not INCOMPLETE."""

    TMGI = "ca.protocol.nas.v1.Tmgi"

    def setUp(self):
        self.descriptor_set = committed_descriptor_set()
        _file, self.meta = file_metadata(self.descriptor_set)
        self.message = descriptor_message(self.descriptor_set, self.TMGI)
        wire = self.message.options.Extensions[options.nas_wire]
        self.layout = rule_by_id(self.meta, wire.layout_rule_id)
        self.steps = {step.id: step for step in self.layout.element_layout.steps}
        self.fields = {
            field.name: field.options.Extensions[options.nas]
            for field in self.message.field
        }
        length_step = self.steps["length-of-tmgi-contents"]
        self.derivation = rule_by_id(
            self.meta, length_step.length_derivation_rule_id
        ).length_derivation
        self.condition = rule_by_id(
            self.meta, self.steps["mcc-mnc"].condition_rule_id
        ).condition.bindings[0].expression.operand
        self.length_octets = {
            "NAS_LENGTH_INDICATOR_ONE_OCTET": 1,
            "NAS_LENGTH_INDICATOR_TWO_OCTETS": 2,
        }[options.NasLengthIndicator.Name(length_step.length_width)]
        self.service_octets = self.fields["mbms_service_id"].bit_width // 8
        self.mcc_octets = self.fields["mcc_mnc"].bit_width // 8
        self.mcc_condition_length = int(self.condition.integer_values[0])

    def test_outer_framing_is_executable_and_inner_values_are_delegated(self):
        self.assertEqual(
            options.NasRuleReadiness.Name(self.layout.readiness),
            "NAS_RULE_READINESS_EXECUTABLE",
        )
        kinds = [
            options.NasLayoutStepKind.Name(step.kind)
            for step in self.layout.element_layout.steps
        ]
        self.assertEqual(
            kinds,
            [
                "NAS_LAYOUT_STEP_KIND_LENGTH_FIELD",
                "NAS_LAYOUT_STEP_KIND_FIELD",
                "NAS_LAYOUT_STEP_KIND_CONDITIONAL_BLOCK",
                "NAS_LAYOUT_STEP_KIND_END",
            ],
        )
        self.assertEqual(
            options.NasLengthMeasure.Name(self.derivation.default_measure),
            "NAS_LENGTH_MEASURE_FOLLOWING_OCTETS_IN_ELEMENT",
        )
        for field_name in ("mbms_service_id", "mcc_mnc"):
            rule = rule_by_id(self.meta, self.fields[field_name].delegation_rule_id)
            with self.subTest(field=field_name):
                self.assertEqual(
                    options.NasRuleReadiness.Name(rule.readiness),
                    "NAS_RULE_READINESS_DELEGATED",
                )
                self.assertTrue(rule.delegated.boundary_known)
                self.assertEqual(
                    options.NasDelegationBoundary.Name(rule.delegated.boundary),
                    "NAS_DELEGATION_BOUNDARY_FIXED_OCTETS",
                )
                self.assertEqual(rule.delegated.fixed_octets, 3)

    def test_contents_length_is_three_or_six_octets(self):
        # Derived from the descriptor, not copied from the specification text.
        self.assertEqual(self.service_octets, 3)
        self.assertEqual(self.mcc_octets, 3)
        self.assertEqual(
            self.mcc_condition_length,
            self.service_octets + self.mcc_octets,
        )
        self.assertEqual({self.service_octets, self.mcc_condition_length}, {3, 6})
        length_meta = self.fields["length_of_tmgi_contents"]
        self.assertEqual(length_meta.value_min, 3)
        self.assertEqual(length_meta.value_max, 6)

    def _frame(self, payload: bytes):
        """Frame one embedded TMGI strictly from the descriptor metadata."""
        if len(payload) < self.length_octets:
            return None, "truncated length octet"
        length = int.from_bytes(payload[: self.length_octets], "big")
        legal_lengths = {self.service_octets, self.mcc_condition_length}
        if length not in legal_lengths:
            return None, f"illegal TMGI contents length {length}"
        if len(payload) < self.length_octets + length:
            return None, "truncated TMGI contents"
        has_mcc = length == self.mcc_condition_length
        expected = self.service_octets + (self.mcc_octets if has_mcc else 0)
        if length != expected:
            return None, "length disagrees with the framed content"
        return self.length_octets + length, None

    def test_three_octet_contents_frame(self):
        payload = bytes([self.service_octets]) + b"\x01\x02\x03"
        self.assertEqual(self._frame(payload), (4, None))

    def test_six_octet_contents_frame_and_mcc_mnc_completeness(self):
        payload = (
            bytes([self.mcc_condition_length]) + b"\x01\x02\x03" + b"\x04\x05\x06"
        )
        self.assertEqual(self._frame(payload), (7, None))
        # A 6-octet length with an incomplete MCC/MNC block must fail closed.
        consumed, error = self._frame(payload[:-1])
        self.assertIsNone(consumed)
        self.assertIn("truncated", error)

    def test_illegal_length_values_fail_closed(self):
        for length in (0, 1, 2, 4, 5, 7, 8, 9, 255):
            with self.subTest(length=length):
                payload = bytes([length]) + bytes(max(length, 6))
                consumed, error = self._frame(payload)
                self.assertIsNone(consumed)
                self.assertIn("illegal", error)

    def test_length_field_must_match_the_framed_content(self):
        payload = bytes([6]) + b"\x01\x02\x03"
        consumed, error = self._frame(payload)
        self.assertIsNone(consumed)
        self.assertIn("truncated", error)

    def test_next_multicast_mbs_session_starts_after_the_length_boundary(self):
        first = bytes([self.service_octets]) + b"\x01\x02\x03"
        second = (
            bytes([self.mcc_condition_length]) + b"\x04\x05\x06" + b"\x07\x08\x09"
        )
        next_session_octet = b"\xE0"
        payload = first + second + next_session_octet
        self.assertEqual(self._frame(payload), (4, None))
        self.assertEqual(payload[4:], second + next_session_octet)
        self.assertEqual(self._frame(payload[4:]), (7, None))
        self.assertEqual(payload[4 + 7 :], next_session_octet)


class LayoutRecursionNegativeTests(unittest.TestCase):
    """P1-02: nested and referenced layout steps are validated, fail closed."""

    ENTRY = "R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT"
    WRAPPER = "R-PACKET-FILTER-LIST-LAYOUT"

    def _mutated(self):
        descriptor_set = committed_descriptor_set()
        _file, meta = file_metadata(descriptor_set)
        return descriptor_set, meta

    def _find_step(self, rule, step_id):  # noqa: ANN001, ANN202
        for step in VALIDATOR.iter_layout_steps(rule.element_layout.steps):
            if step.id == step_id:
                return step
        raise KeyError(step_id)

    def test_nested_field_must_exist(self):
        descriptor_set, meta = self._mutated()
        step = self._find_step(rule_by_id(meta, self.ENTRY), "packet-filter-list")
        step.field = "not_a_real_field"
        self.assertIn("not_a_real_field", validate_error(descriptor_set))

    def test_optional_message_cannot_be_declared_as_repeated_element(self):
        descriptor_set, meta = self._mutated()
        step = self._find_step(rule_by_id(meta, self.ENTRY), "packet-filter-list")
        step.kind = options.NAS_LAYOUT_STEP_KIND_REPEATED_ELEMENT
        self.assertIn("is not repeated", validate_error(descriptor_set))

    def test_repeated_element_must_match_the_element_message(self):
        descriptor_set, meta = self._mutated()
        step = self._find_step(rule_by_id(meta, self.WRAPPER), "packet-filters")
        step.element_layout_rule_id = "R-NON-3GPP-DELAY-BUDGET-QFI-ELEMENT"
        message = validate_error(descriptor_set)
        self.assertIn("encodes ca.protocol.nas.v1.QosFlowIdentifierValue", message)

    def test_nested_condition_reference_must_resolve(self):
        descriptor_set, meta = self._mutated()
        step = self._find_step(
            rule_by_id(meta, self.ENTRY), "packet-filter-block"
        )
        step.condition_rule_id = "R-NOT-REGISTERED"
        self.assertIn("R-NOT-REGISTERED", validate_error(descriptor_set))

    def test_nested_layout_reference_must_resolve(self):
        descriptor_set, meta = self._mutated()
        step = self._find_step(rule_by_id(meta, self.ENTRY), "packet-filter-list")
        step.element_layout_rule_id = "R-NOT-REGISTERED"
        self.assertIn("R-NOT-REGISTERED", validate_error(descriptor_set))

    def test_semantic_only_condition_cannot_gate_wire_layout(self):
        descriptor_set, meta = self._mutated()
        step = self._find_step(
            rule_by_id(meta, self.ENTRY), "packet-filter-block"
        )
        semantic_rule = next(
            item
            for item in meta.rules
            if options.NasRuleReadiness.Name(item.readiness)
            == "NAS_RULE_READINESS_SEMANTIC_ONLY"
        )
        step.condition_rule_id = semantic_rule.id
        message = validate_error(descriptor_set)
        self.assertIn("cannot use SEMANTIC_ONLY condition rule", message)

    def test_executable_layout_cannot_depend_on_incomplete_variant(self):
        descriptor_set, meta = self._mutated()
        rule = rule_by_id(meta, "R-MBS-TMGI-SESSION-ID-LAYOUT")
        rule.readiness = options.NAS_RULE_READINESS_INCOMPLETE
        rule.readiness_note = "synthetic regression: an executable parent must fail"
        message = validate_error(descriptor_set)
        self.assertIn("depends on INCOMPLETE rule", message)
        self.assertIn("R-MBS-SESSION-INFORMATION-LAYOUT", message)

    def test_unknown_delegated_boundary_cannot_be_executable(self):
        descriptor_set, meta = self._mutated()
        rule = rule_by_id(meta, "R-DELEGATED-TMGI-MCC-MNC")
        rule.delegated.boundary_known = False
        rule.readiness = options.NAS_RULE_READINESS_EXECUTABLE
        self.assertIn("unknown boundary", validate_error(descriptor_set))

    def test_non_3gpp_entry_layout_stays_incomplete(self):
        descriptor_set = committed_descriptor_set()
        meta = file_metadata(descriptor_set)[1]
        rule = rule_by_id(meta, self.ENTRY)
        self.assertEqual(
            options.NasRuleReadiness.Name(rule.readiness),
            "NAS_RULE_READINESS_INCOMPLETE",
        )
        wrapper_step = self._find_step(rule, "packet-filter-list")
        self.assertEqual(
            options.NasLayoutStepKind.Name(wrapper_step.kind),
            "NAS_LAYOUT_STEP_KIND_FIELD",
        )
        self.assertEqual(wrapper_step.element_layout_rule_id, self.WRAPPER)
        wrapper = rule_by_id(meta, self.WRAPPER)
        self.assertEqual(
            wrapper.element_layout.element_message,
            "ca.protocol.nas.v1.PacketFilterList",
        )
        self.assertEqual(
            options.NasLayoutTermination.Name(
                wrapper.element_layout.steps[0].termination
            ),
            "NAS_LAYOUT_TERMINATION_CONTAINER_END",
        )

    # ---- conditional block vs field condition (P2-03) ------------------
    def test_conditional_block_and_gated_field_share_one_existence_rule(self):
        descriptor_set = committed_descriptor_set()
        meta = file_metadata(descriptor_set)[1]
        tmgi_rule = rule_by_id(meta, "R-MBS-TMGI-SESSION-ID-LAYOUT")
        tmgi_block = self._find_step(tmgi_rule, "mcc-mnc")
        tmgi_message = descriptor_message(descriptor_set, "ca.protocol.nas.v1.Tmgi")
        mcc_mnc = next(
            field for field in tmgi_message.field if field.name == "mcc_mnc"
        )
        self.assertEqual(tmgi_block.condition_rule_id, "R-TMGI-MCC-MNC-PRESENCE")
        self.assertEqual(
            mcc_mnc.options.Extensions[options.nas].condition_rule_id,
            tmgi_block.condition_rule_id,
        )
        entry_rule = rule_by_id(meta, self.ENTRY)
        entry_message = descriptor_message(
            descriptor_set, "ca.protocol.nas.v1.Non3gppDelayBudgetEntry"
        )
        for block_id, field_name in (
            ("qfi-block", "number_of_qfis"),
            ("qfi-block", "qfis"),
            ("packet-filter-block", "packet_filters"),
        ):
            block = self._find_step(entry_rule, block_id)
            field = next(
                item for item in entry_message.field if item.name == field_name
            )
            self.assertEqual(
                field.options.Extensions[options.nas].condition_rule_id,
                block.condition_rule_id,
            )
        # The normal TMGI and Non-3GPP layouts remain valid.
        VALIDATOR.validate(descriptor_set)

    def test_block_condition_disagreeing_with_gated_field_condition_is_rejected(self):
        descriptor_set = committed_descriptor_set()
        tmgi_message = descriptor_message(descriptor_set, "ca.protocol.nas.v1.Tmgi")
        mcc_mnc = next(
            field for field in tmgi_message.field if field.name == "mcc_mnc"
        )
        mcc_mnc.options.Extensions[options.nas].condition_rule_id = (
            "R-NON-3GPP-DELAY-BUDGET-QFI-LIST"
        )
        self.assertIn(
            "the same existence constraint must use one rule",
            validate_error(descriptor_set),
        )

    def test_independent_field_condition_inside_a_block_is_allowed(self):
        # A field may carry its own separate condition inside a conditional
        # block; the block rule does not bind that field, so this is not the
        # same existence constraint and must not be rejected.
        descriptor_set = committed_descriptor_set()
        registry, _coverage = VALIDATOR.validate(descriptor_set)
        block = options.NasLayoutStep()
        block.id = "synthetic-block"
        block.kind = options.NAS_LAYOUT_STEP_KIND_CONDITIONAL_BLOCK
        block.condition_rule_id = "R-NON-3GPP-DELAY-BUDGET-QFI-LIST"
        gated = block.steps.add()
        gated.id = "qfi-count"
        gated.kind = options.NAS_LAYOUT_STEP_KIND_FIELD
        gated.field = "number_of_qfis"
        independent = block.steps.add()
        independent.id = "packet-filters"
        independent.kind = options.NAS_LAYOUT_STEP_KIND_FIELD
        independent.field = "packet_filters"
        errors = VALIDATOR.Errors()
        VALIDATOR.check_layout_steps(
            registry,
            "R-SYNTHETIC-CONDITIONAL-BLOCK",
            "ca.protocol.nas.v1.Non3gppDelayBudgetEntry",
            [block],
            "NAS_RULE_READINESS_EXECUTABLE",
            errors,
        )
        self.assertEqual(errors.items, [])

    def test_nested_field_must_match_an_enclosing_block_that_binds_it(self):
        # A field nested in a conditional block is still gated by any enclosing
        # block whose condition rule binds it; it must name that enclosing rule.
        descriptor_set = committed_descriptor_set()
        message = descriptor_message(
            descriptor_set, "ca.protocol.nas.v1.Non3gppDelayBudgetEntry"
        )
        qfis = next(field for field in message.field if field.name == "qfis")
        qfis.options.Extensions[options.nas].condition_rule_id = (
            "R-NON-3GPP-DELAY-BUDGET-PACKET-FILTERS"
        )
        file_proto = next(
            item for item in descriptor_set.file if item.name == "nas_rules.proto"
        )
        registry = VALIDATOR.Registry(
            file_proto.options.Extensions[options.nas_file],
            VALIDATOR.SchemaIndex(descriptor_set),
        )
        outer = options.NasLayoutStep()
        outer.id = "outer-block"
        outer.kind = options.NAS_LAYOUT_STEP_KIND_CONDITIONAL_BLOCK
        outer.condition_rule_id = "R-NON-3GPP-DELAY-BUDGET-QFI-LIST"
        inner = outer.steps.add()
        inner.id = "inner-block"
        inner.kind = options.NAS_LAYOUT_STEP_KIND_CONDITIONAL_BLOCK
        inner.condition_rule_id = "R-NON-3GPP-DELAY-BUDGET-PACKET-FILTERS"
        nested_field = inner.steps.add()
        nested_field.id = "qfis"
        nested_field.kind = options.NAS_LAYOUT_STEP_KIND_FIELD
        nested_field.field = "qfis"
        errors = VALIDATOR.Errors()
        VALIDATOR.check_layout_steps(
            registry,
            "R-SYNTHETIC-NESTED-CONDITIONAL-BLOCK",
            "ca.protocol.nas.v1.Non3gppDelayBudgetEntry",
            [outer],
            "NAS_RULE_READINESS_EXECUTABLE",
            errors,
        )
        self.assertTrue(
            any(
                "the same existence constraint must use one rule" in item
                for item in errors.items
            ),
            errors.items,
        )


class SpecConflictSemanticTests(unittest.TestCase):
    """P2-01: recorded spec conflicts have validated semantics, not just fields."""

    PF_CONFLICT = "C-NON-3GPP-DELAY-BUDGET-PF-LIST-BOUNDARY"

    def _mutated(self):
        descriptor_set = committed_descriptor_set()
        message = descriptor_message(
            descriptor_set, "ca.protocol.nas.v1.Non3gppDelayBudget"
        )
        conflicts = message.options.Extensions[options.nas_ie].spec_conflicts
        return descriptor_set, conflicts

    def _conflict(self, conflicts, conflict_id):  # noqa: ANN001, ANN202
        return next(item for item in conflicts if item.id == conflict_id)

    def test_conflict_ids_are_unique(self):
        descriptor_set, conflicts = self._mutated()
        requested = descriptor_message(
            descriptor_set, "ca.protocol.nas.v1.RequestedMbsContainer"
        )
        duplicate = requested.options.Extensions[options.nas_ie].spec_conflicts.add()
        duplicate.CopyFrom(self._conflict(conflicts, self.PF_CONFLICT))
        self.assertIn("duplicate spec conflict id", validate_error(descriptor_set))

    def test_conflict_rule_references_must_resolve(self):
        descriptor_set, conflicts = self._mutated()
        self._conflict(conflicts, self.PF_CONFLICT).rule_ids.append("R-NOT-REGISTERED")
        self.assertIn("R-NOT-REGISTERED", validate_error(descriptor_set))

    def test_conflict_rule_must_be_used_by_the_information_element(self):
        descriptor_set, conflicts = self._mutated()
        self._conflict(conflicts, self.PF_CONFLICT).rule_ids.append(
            "R-EPCO-PROTOCOL-OPTION-LENGTH-WIDTH"
        )
        self.assertIn("is not used by", validate_error(descriptor_set))

    def test_incomplete_rule_must_use_fail_closed_treatment(self):
        descriptor_set, conflicts = self._mutated()
        self._conflict(
            conflicts, self.PF_CONFLICT
        ).validator_treatment = options.NAS_SPEC_CONFLICT_TREATMENT_ENFORCE
        self.assertIn("fail-closed treatment", validate_error(descriptor_set))

    def test_unspecified_treatment_is_rejected(self):
        descriptor_set, conflicts = self._mutated()
        self._conflict(
            conflicts, self.PF_CONFLICT
        ).validator_treatment = options.NAS_SPEC_CONFLICT_TREATMENT_UNSPECIFIED
        self.assertIn("unspecified", validate_error(descriptor_set))

    def test_conflict_requires_all_semantic_fields(self):
        descriptor_set, conflicts = self._mutated()
        self._conflict(conflicts, self.PF_CONFLICT).ClearField("clause_assertion")
        self.assertIn("empty clause_assertion", validate_error(descriptor_set))

    def test_incomplete_rule_must_be_named_by_a_conflict(self):
        descriptor_set, conflicts = self._mutated()
        conflict = self._conflict(conflicts, self.PF_CONFLICT)
        remaining = [
            rule_id
            for rule_id in conflict.rule_ids
            if rule_id != "R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT"
        ]
        del conflict.rule_ids[:]
        conflict.rule_ids.extend(remaining)
        self.assertIn(
            "not named by any recorded spec conflict", validate_error(descriptor_set)
        )


class FixedBitRegionTests(unittest.TestCase):
    """P2-02: fixed bit regions are validated, not just stored."""

    ENTRY = "ca.protocol.nas.v1.Non3gppDelayBudgetEntry"

    def _regions(self):
        descriptor_set = committed_descriptor_set()
        message = descriptor_message(descriptor_set, self.ENTRY)
        regions = message.options.Extensions[options.nas_wire].fixed_bit_regions
        return descriptor_set, regions

    def test_octet_and_bit_ranges_are_validated(self):
        descriptor_set, regions = self._regions()
        regions[0].bit_octet = 0
        self.assertIn("1-based", validate_error(descriptor_set))
        descriptor_set, regions = self._regions()
        regions[0].bit_msb = 9
        self.assertIn("outside 1..8", validate_error(descriptor_set))
        descriptor_set, regions = self._regions()
        regions[0].bit_width = 9
        self.assertIn("exceeds one octet", validate_error(descriptor_set))
        descriptor_set, regions = self._regions()
        regions[0].bit_msb = 2
        regions[0].bit_width = 4
        self.assertIn("extends below bit 1", validate_error(descriptor_set))

    def test_region_value_must_fit_the_declared_width(self):
        descriptor_set, regions = self._regions()
        regions[0].bit_width = 6
        regions[0].value = 64
        self.assertIn("cannot be expressed", validate_error(descriptor_set))

    def test_overlapping_regions_are_rejected(self):
        descriptor_set, regions = self._regions()
        duplicate = regions.add()
        duplicate.CopyFrom(regions[0])
        self.assertIn("overlapping fixed bit regions", validate_error(descriptor_set))

    def test_fixed_region_cannot_overlap_a_modelled_field(self):
        descriptor_set, regions = self._regions()
        overlapping = regions.add()
        overlapping.bit_octet = 1
        overlapping.bit_msb = 8
        overlapping.bit_width = 1
        overlapping.value = 0
        self.assertIn(
            "modelled bit overlaps a fixed region", validate_error(descriptor_set)
        )

    # ---- multi-octet bit fields (P2-01) --------------------------------
    FLOW_LABEL = "ca.protocol.nas.v1.FlowLabelComponent"
    VLAN_IDENTIFIER = "ca.protocol.nas.v1.VlanIdentifierComponent"
    MAX_PACKET_FILTERS = "ca.protocol.nas.v1.MaxNumberOfSupportedPacketFilters"
    MAPPED_EPS = "ca.protocol.nas.v1.MappedEpsBearerContext"

    def _message(self, name):
        descriptor_set = committed_descriptor_set()
        return descriptor_set, descriptor_message(descriptor_set, name)

    def _field_meta(self, message, name):
        field = next(item for item in message.field if item.name == name)
        return field.options.Extensions[options.nas]

    def test_multi_octet_bit_fields_occupy_every_octet(self):
        # A multi-octet field is legal; the validator must accept it and map it
        # over all of its octets instead of only its starting octet.
        expected = {
            (self.FLOW_LABEL, "flow_label"): (1, 20, [1, 2, 3]),
            (self.VLAN_IDENTIFIER, "vid"): (1, 12, [1, 2]),
            (self.MAX_PACKET_FILTERS, "maximum_number_of_supported_packet_filters"): (
                1,
                11,
                [1, 2],
            ),
            (self.MAPPED_EPS, "length"): (2, 16, [2, 3]),
            ("ca.protocol.nas.v1.Non3gppDelayBudgetEntry", "non_3gpp_delay_budget_value"): (
                1,
                16,
                [1, 2],
            ),
        }
        descriptor_set = committed_descriptor_set()
        for (message_name, field_name), (octet, width, octets) in expected.items():
            message = descriptor_message(descriptor_set, message_name)
            meta = self._field_meta(message, field_name)
            with self.subTest(message=message_name, field=field_name):
                self.assertEqual(meta.bit_octet, octet)
                self.assertEqual(meta.bit_width, width)
                positions = VALIDATOR.bit_positions(
                    meta.bit_octet, meta.bit_msb, meta.bit_width
                )
                self.assertEqual(len(positions), width)
                self.assertEqual(sorted({item[0] for item in positions}), octets)
        # Nothing in that list may be rejected: bit_width > 8 is not an error.
        VALIDATOR.validate(descriptor_set)

    def test_fixed_region_in_a_later_octet_of_a_multi_octet_field_is_rejected(self):
        # The 20-bit flow label starts in octet 1 bits 4..1 and continues in
        # octets 2 and 3; a spare region in octet 2 overlaps it.
        descriptor_set, message = self._message(self.FLOW_LABEL)
        regions = message.options.Extensions[options.nas_wire].fixed_bit_regions
        overlap = regions.add()
        overlap.bit_octet = 2
        overlap.bit_msb = 8
        overlap.bit_width = 1
        overlap.value = 0
        self.assertIn(
            "modelled bit overlaps a fixed region at octet 2 bit 8",
            validate_error(descriptor_set),
        )

    def test_fixed_region_in_the_second_octet_of_a_length_field_is_rejected(self):
        descriptor_set, message = self._message(self.MAPPED_EPS)
        regions = message.options.Extensions[options.nas_wire].fixed_bit_regions
        overlap = regions.add()
        overlap.bit_octet = 3
        overlap.bit_msb = 8
        overlap.bit_width = 1
        overlap.value = 0
        self.assertIn(
            "modelled bit overlaps a fixed region at octet 3 bit 8",
            validate_error(descriptor_set),
        )

    def test_field_with_bit_octet_but_no_width_is_rejected(self):
        # Silently skipping partial coordinates would hide the field from every
        # overlap check.
        descriptor_set, message = self._message(self.FLOW_LABEL)
        meta = self._field_meta(message, "flow_label")
        meta.ClearField("bit_width")
        self.assertIn(
            "bit_octet without a positive bit_width", validate_error(descriptor_set)
        )

    def test_field_bit_msb_outside_the_octet_is_rejected(self):
        descriptor_set, message = self._message(self.FLOW_LABEL)
        meta = self._field_meta(message, "flow_label")
        meta.bit_msb = 9
        self.assertIn("bit_msb 9 is outside 1..8", validate_error(descriptor_set))


class IeiEncodingOrderTests(unittest.TestCase):
    """P2-03: IEI and encoding-order completeness inside the message scope."""

    ROOT = VALIDATOR.MESSAGE_NAME

    def _root(self):
        descriptor_set = committed_descriptor_set()
        return descriptor_set, descriptor_message(descriptor_set, self.ROOT)

    def _field(self, message, name):  # noqa: ANN001, ANN202
        return next(field for field in message.field if field.name == name)

    def _meta(self, message, name):  # noqa: ANN001, ANN202
        return self._field(message, name).options.Extensions[options.nas]

    def test_iei_values_are_unique_within_a_message(self):
        descriptor_set, message = self._root()
        capability = self._meta(message, "five_gsm_capability")
        capability.iei = self._meta(message, "five_gsm_cause").iei
        self.assertIn("duplicates", validate_error(descriptor_set))

    def test_iei_value_must_fit_its_declared_width(self):
        descriptor_set, message = self._root()
        meta = self._meta(message, "always_on_pdu_session_requested")
        self.assertEqual(meta.iei_width_bits, 4)
        meta.iei = 0x1B
        self.assertIn("does not fit 4 bits", validate_error(descriptor_set))

    def test_type_1_half_octet_iei_is_tv_and_category_type_1(self):
        # TS 24.007 11.2.1.1.3/11.2.1.1.4: a half-octet IEI has format TV and
        # belongs to type 1. The committed schema must satisfy this.
        descriptor_set, message = self._root()
        meta = self._meta(message, "always_on_pdu_session_requested")
        self.assertEqual(meta.iei_width_bits, 4)
        self.assertEqual(meta.format, options.NAS_IE_FORMAT_TV)
        self.assertEqual(meta.category, options.NAS_IE_CATEGORY_TYPE_1)
        VALIDATOR.validate(descriptor_set)

    def test_type_1_half_octet_iei_cannot_declare_a_non_type_1_category(self):
        descriptor_set, message = self._root()
        self._meta(message, "always_on_pdu_session_requested").category = (
            options.NAS_IE_CATEGORY_TYPE_3
        )
        self.assertIn(
            "width 4 is a type 1 half-octet IEI, so the category must be TYPE_1",
            validate_error(descriptor_set),
        )

    def test_type_1_half_octet_iei_cannot_declare_a_non_tv_format(self):
        descriptor_set, message = self._root()
        self._meta(message, "always_on_pdu_session_requested").format = (
            options.NAS_IE_FORMAT_TLV
        )
        self.assertIn(
            "width 4 is a type 1 half-octet IEI, so the format must be TV",
            validate_error(descriptor_set),
        )

    def test_non_type_1_ie_cannot_declare_a_4_bit_iei(self):
        descriptor_set, message = self._root()
        self._meta(message, "five_gsm_capability").iei_width_bits = 4
        self.assertIn(
            "width 4 is a type 1 half-octet IEI, so the category must be TYPE_1",
            validate_error(descriptor_set),
        )

    def test_type_1_ie_must_use_the_half_octet_iei(self):
        descriptor_set, message = self._root()
        self._meta(message, "five_gsm_capability").category = (
            options.NAS_IE_CATEGORY_TYPE_1
        )
        self.assertIn(
            "is TYPE_1 but its width is 8 bits", validate_error(descriptor_set)
        )

    def test_alternate_iei_width_must_match_the_occurrence_category(self):
        descriptor_set, message = self._root()
        mapped = self._meta(message, "mapped_eps_bearer_contexts")
        mapped.alternate_iei[0].iei_width_bits = 4
        self.assertIn(
            "alternate IEI width 4 is a type 1 half-octet IEI but the category "
            "is not TYPE_1",
            validate_error(descriptor_set),
        )

    def test_encoding_order_is_unique_within_a_message(self):
        descriptor_set, message = self._root()
        capability = self._meta(message, "five_gsm_capability")
        capability.encoding_order = self._meta(
            message, "five_gsm_cause"
        ).encoding_order
        self.assertIn("duplicates", validate_error(descriptor_set))

    def test_optional_ie_metadata_does_not_require_condition_rule(self):
        """An OPTIONAL occurrence may be genuinely optional.

        Only a CONDITIONAL occurrence must carry a condition rule; an OPTIONAL
        occurrence may still carry one, but its absence is not an error.
        """
        descriptor_set, message = self._root()
        self._meta(message, "five_gsm_capability").ClearField("condition_rule_id")
        self.assertNotIn(
            "optional IE without condition rule", validate_error(descriptor_set)
        )
        # CONDITIONAL presence still requires a rule (the gate is not gone).
        self._meta(message, "five_gsm_capability").presence = (
            options.NAS_IE_PRESENCE_CONDITIONAL
        )
        self.assertIn(
            "conditional presence without condition_rule_id",
            validate_error(descriptor_set),
        )

    def test_iei_uniqueness_is_per_message_not_global(self):
        descriptor_set = committed_descriptor_set()
        file_proto = next(
            item for item in descriptor_set.file if item.name == "nas_rules.proto"
        )
        for name in ("SyntheticIeiMessageA", "SyntheticIeiMessageB"):
            synthetic = file_proto.message_type.add()
            synthetic.name = name
            field = synthetic.field.add()
            field.name = "synthetic_ie"
            field.number = 1
            field.label = descriptor_pb2.FieldDescriptorProto.LABEL_OPTIONAL
            field.type = descriptor_pb2.FieldDescriptorProto.TYPE_UINT32
            meta = field.options.Extensions[options.nas]
            meta.iei = 0x0B
            meta.iei_width_bits = 8
            meta.format = options.NAS_IE_FORMAT_TV
            meta.category = options.NAS_IE_CATEGORY_TYPE_3
            meta.presence = options.NAS_IE_PRESENCE_MANDATORY
            meta.encoding_order = 1
            meta.value_min_octets = 1
            meta.value_max_octets = 1
        # The same IEI in two different messages is legal NAS practice.
        VALIDATOR.validate(descriptor_set)
        # The same IEI twice inside one message is not.
        synthetic = file_proto.message_type[-1]
        duplicate = synthetic.field.add()
        duplicate.CopyFrom(synthetic.field[0])
        duplicate.name = "synthetic_ie_duplicate"
        duplicate.number = 2
        self.assertIn("duplicates", validate_error(descriptor_set))


class OneofEncodingOrderTests(unittest.TestCase):
    """P2-04: a mutually exclusive oneof occupies one encoding position."""

    def _field_meta(self, message, name):  # noqa: ANN001, ANN202
        field = next(item for item in message.field if item.name == name)
        return field.options.Extensions[options.nas]

    def test_committed_oneofs_declare_one_shared_encoding_position(self):
        descriptor_set = committed_descriptor_set()
        index = VALIDATOR.SchemaIndex(descriptor_set)
        checked = 0
        for message_name, message in index.messages.items():
            for oneof in message.oneof_decl:
                if oneof.name.startswith("_"):
                    continue
                members = index.oneof_members(message_name, oneof.name)
                if not members or not members[0].options.HasExtension(options.nas):
                    # A metadata-only message (the option vocabulary itself) is
                    # not a NAS wire structure and carries no encoding order.
                    continue
                orders = set()
                for member in members:
                    meta = member.options.Extensions[options.nas]
                    with self.subTest(
                        message=message_name, oneof=oneof.name, member=member.name
                    ):
                        self.assertTrue(meta.HasField("encoding_order"))
                    orders.add(meta.encoding_order)
                with self.subTest(message=message_name, oneof=oneof.name):
                    self.assertEqual(
                        len(orders), 1, f"{message_name}.{oneof.name} {sorted(orders)}"
                    )
                checked += 1
        self.assertGreaterEqual(checked, 10)
        VALIDATOR.validate(descriptor_set)

    def test_oneof_member_without_encoding_order_is_rejected(self):
        descriptor_set = committed_descriptor_set()
        message = descriptor_message(
            descriptor_set, "ca.protocol.nas.v1.MulticastMbsSessionInformation"
        )
        self._field_meta(message, "tmgi").ClearField("encoding_order")
        self.assertIn(
            "member of oneof multicast_mbs_session_id without encoding_order",
            validate_error(descriptor_set),
        )

    def test_mutually_exclusive_members_must_share_one_position(self):
        descriptor_set = committed_descriptor_set()
        message = descriptor_message(
            descriptor_set, "ca.protocol.nas.v1.Ipv6ConnectionInformation"
        )
        self._field_meta(message, "ipv6_prefix").encoding_order = 4
        self.assertIn("must share one encoding position", validate_error(descriptor_set))

    def test_oneof_position_cannot_collide_with_a_normal_field(self):
        descriptor_set = committed_descriptor_set()
        message = descriptor_message(
            descriptor_set, "ca.protocol.nas.v1.Ipv4v6ConnectionInformation"
        )
        self._field_meta(message, "ipv4_address").encoding_order = 8
        self.assertIn(
            "oneof ipv6_address_or_prefix encoding_order 8 collides with field "
            "ipv4_address",
            validate_error(descriptor_set),
        )

    def test_different_oneofs_keep_their_own_positions(self):
        # Per-message scope: different oneofs in different messages legitimately
        # use different encoding positions and must not be conflated.
        descriptor_set = committed_descriptor_set()
        index = VALIDATOR.SchemaIndex(descriptor_set)
        packet_components = index.oneof_members(
            "ca.protocol.nas.v1.PacketFilterComponent", "component"
        )
        qos_rule_members = index.oneof_members(
            "ca.protocol.nas.v1.QosRule", "packet_filter_list"
        )
        self.assertEqual(
            {
                member.options.Extensions[options.nas].encoding_order
                for member in packet_components
            },
            {1},
        )
        self.assertEqual(
            {
                member.options.Extensions[options.nas].encoding_order
                for member in qos_rule_members
            },
            {6},
        )
        VALIDATOR.validate(descriptor_set)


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
