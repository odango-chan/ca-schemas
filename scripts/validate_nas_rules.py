#!/usr/bin/env python3
"""Validate the executable NAS rule metadata carried by the FileDescriptorSet.

This is the Phase A rule validator. It loads only the committed
FileDescriptorSet (plus the generated options module for extension access) and
checks that the schema is self-contained and executable:

  1. registry version / schema version / identity are supported and recorded;
  2. every rule carries the payload required by its kind, and every payload
     reference (field, message, enum value, discriminator, list, count, length,
     layout step, delegated boundary) resolves;
  3. every rule id referenced from a field or message option resolves to a rule
     of the matching kind, and conditional bindings cover their target fields;
  4. the 0xC9 message graph has complete occurrence metadata and no silent
     fallback: conditional presence, derived lengths/counts, repeated element
     framing, oneof discriminator sources and fixed/spare bit regions are
     explicit;
  5. the reachable-rule coverage of 0xC9 is written as a deterministic review
     artifact, including every rule that is not executable and the fields it
     affects.

Usage:
    python scripts/validate_nas_rules.py [--check-coverage | --write-coverage]

Exit code 0 means the descriptor set passed every structural rule gate. The
coverage artifact records whether the 0xC9 wire rules are complete; INCOMPLETE
rules are reported explicitly and are never treated as executable.

This script does not implement NAS Decode/Encode. It proves that the metadata a
generic engine would consume is present, typed and internally consistent.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

from google.protobuf import descriptor_pb2

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "packages/ca/protocol/nas/v1"
GENERATED = PACKAGE / "generated/python"
DESCRIPTOR = PACKAGE / "evidence/nas_schema.descriptor.pb"
IDENTITY = PACKAGE / "evidence/nas_schema.descriptor.identity.json"
COVERAGE = PACKAGE / "evidence/rule-coverage-0xc9.json"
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
CONTRACT_PROTO = "nascodec/v1/nas_options.proto"
RULE_REGISTRY_PROTO = "nas_rules.proto"

MESSAGE_NAME = "ca.protocol.nas.v1.PduSessionModificationRequest"
SUPPORTED_SCHEMA_VERSIONS = {"2.4.0"}
SUPPORTED_REGISTRY_VERSIONS = {8}
SUPPORTED_PRESENCE_RELATIONS = {
    "NAS_CONDITION_PRESENCE_RELATION_NECESSARY_ONLY",
    "NAS_CONDITION_PRESENCE_RELATION_SUFFICIENT_ONLY",
    "NAS_CONDITION_PRESENCE_RELATION_BICONDITIONAL",
    "NAS_CONDITION_PRESENCE_RELATION_ADVISORY",
}
SUPPORTED_RULE_KINDS = {
    "NAS_RULE_KIND_CONDITIONAL": "condition",
    "NAS_RULE_KIND_ELEMENT_LAYOUT": "element_layout",
    "NAS_RULE_KIND_PLACEMENT": "placement",
    "NAS_RULE_KIND_LENGTH_WIDTH": "length_width",
    "NAS_RULE_KIND_ALTERNATE_IEI": "alternate_iei",
    "NAS_RULE_KIND_COUNT": "count",
    "NAS_RULE_KIND_LENGTH_DERIVATION": "length_derivation",
    "NAS_RULE_KIND_CONSISTENCY": "consistency",
    "NAS_RULE_KIND_DELEGATED_STRUCTURE": "delegated",
}
SUPPORTED_READINESS = {
    "NAS_RULE_READINESS_EXECUTABLE",
    "NAS_RULE_READINESS_EXECUTABLE_WITH_CONTEXT",
    "NAS_RULE_READINESS_SEMANTIC_ONLY",
    "NAS_RULE_READINESS_DELEGATED",
    "NAS_RULE_READINESS_INCOMPLETE",
}
EXECUTABLE_READINESS = {
    "NAS_RULE_READINESS_EXECUTABLE",
    "NAS_RULE_READINESS_EXECUTABLE_WITH_CONTEXT",
}
NON_EXECUTABLE_DEPENDENCY_READINESS = {
    "NAS_RULE_READINESS_INCOMPLETE",
    "NAS_RULE_READINESS_SEMANTIC_ONLY",
}
SUPPORTED_CONFLICT_TREATMENTS = {
    "NAS_SPEC_CONFLICT_TREATMENT_ENFORCE",
    "NAS_SPEC_CONFLICT_TREATMENT_DO_NOT_ENFORCE_PENDING_REVIEW",
    "NAS_SPEC_CONFLICT_TREATMENT_SCHEMA_FOLLOWS_TABLE",
}
FAIL_CLOSED_CONFLICT_TREATMENT = "NAS_SPEC_CONFLICT_TREATMENT_DO_NOT_ENFORCE_PENDING_REVIEW"
FIELD_RULE_OPTIONS = [
    ("condition_rule_id", "NAS_RULE_KIND_CONDITIONAL"),
    ("element_layout_rule_id", "NAS_RULE_KIND_ELEMENT_LAYOUT"),
    ("placement_rule_id", "NAS_RULE_KIND_PLACEMENT"),
    ("length_width_rule_id", "NAS_RULE_KIND_LENGTH_WIDTH"),
    ("count_rule_id", "NAS_RULE_KIND_COUNT"),
    ("length_derivation_rule_id", "NAS_RULE_KIND_LENGTH_DERIVATION"),
    ("delegation_rule_id", "NAS_RULE_KIND_DELEGATED_STRUCTURE"),
    ("consistency_rule_id", "NAS_RULE_KIND_CONSISTENCY"),
]
SCALAR_TYPES = {
    descriptor_pb2.FieldDescriptorProto.TYPE_DOUBLE,
    descriptor_pb2.FieldDescriptorProto.TYPE_FLOAT,
    descriptor_pb2.FieldDescriptorProto.TYPE_INT64,
    descriptor_pb2.FieldDescriptorProto.TYPE_UINT64,
    descriptor_pb2.FieldDescriptorProto.TYPE_INT32,
    descriptor_pb2.FieldDescriptorProto.TYPE_FIXED64,
    descriptor_pb2.FieldDescriptorProto.TYPE_FIXED32,
    descriptor_pb2.FieldDescriptorProto.TYPE_BOOL,
    descriptor_pb2.FieldDescriptorProto.TYPE_STRING,
    descriptor_pb2.FieldDescriptorProto.TYPE_BYTES,
    descriptor_pb2.FieldDescriptorProto.TYPE_UINT32,
    descriptor_pb2.FieldDescriptorProto.TYPE_SFIXED32,
    descriptor_pb2.FieldDescriptorProto.TYPE_SFIXED64,
    descriptor_pb2.FieldDescriptorProto.TYPE_SINT32,
    descriptor_pb2.FieldDescriptorProto.TYPE_SINT64,
    descriptor_pb2.FieldDescriptorProto.TYPE_ENUM,
}

sys.dont_write_bytecode = True
if str(GENERATED) not in sys.path:
    sys.path.insert(0, str(GENERATED))
from nascodec.v1 import nas_options_pb2 as options  # noqa: E402


class ValidationError(Exception):
    """A structural rule-metadata violation."""


class Errors:
    def __init__(self) -> None:
        self.items: list[str] = []

    def add(self, message: str) -> None:
        self.items.append(message)

    def raise_if_any(self) -> None:
        if self.items:
            raise ValidationError(
                "rule metadata validation failed:\n  - " + "\n  - ".join(self.items)
            )


def fail(errors: Errors, message: str) -> None:
    errors.add(message)


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sha256_text_file(path: Path) -> str:
    """Hash a text source with CRLF normalized to LF (see generate_nas_proto.py)."""
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def load_descriptor_set() -> descriptor_pb2.FileDescriptorSet:
    descriptor_set = descriptor_pb2.FileDescriptorSet()
    descriptor_set.ParseFromString(DESCRIPTOR.read_bytes())
    return descriptor_set


def field_option(field: descriptor_pb2.FieldDescriptorProto):  # noqa: ANN201
    opts = field.options
    if opts.HasExtension(options.nas):
        return opts.Extensions[options.nas]
    return None


def ie_option(message: descriptor_pb2.DescriptorProto):  # noqa: ANN201
    opts = message.options
    if opts.HasExtension(options.nas_ie):
        return opts.Extensions[options.nas_ie]
    return None


def message_option(message: descriptor_pb2.DescriptorProto):  # noqa: ANN201
    opts = message.options
    if opts.HasExtension(options.nas_message):
        return opts.Extensions[options.nas_message]
    return None


def wire_option(message: descriptor_pb2.DescriptorProto):  # noqa: ANN201
    opts = message.options
    if opts.HasExtension(options.nas_wire):
        return opts.Extensions[options.nas_wire]
    return None


class SchemaIndex:
    """Index the FileDescriptorSet protos by fully-qualified name."""

    def __init__(self, descriptor_set: descriptor_pb2.FileDescriptorSet) -> None:
        self.messages: dict[str, descriptor_pb2.DescriptorProto] = {}
        self.enums: dict[str, descriptor_pb2.EnumDescriptorProto] = {}
        self.message_file: dict[str, str] = {}
        self.fields: dict[tuple[str, str], descriptor_pb2.FieldDescriptorProto] = {}
        for file_proto in descriptor_set.file:
            prefix = file_proto.package
            self._add_messages(file_proto.message_type, prefix, file_proto.name)
            for enum_proto in file_proto.enum_type:
                self._add_enum(enum_proto, prefix)

    def _add_messages(
        self,
        messages: list[descriptor_pb2.DescriptorProto],
        prefix: str,
        file_name: str,
    ) -> None:
        for message in messages:
            name = f"{prefix}.{message.name}" if prefix else message.name
            self.messages[name] = message
            self.message_file[name] = file_name
            for field in message.field:
                self.fields[(name, field.name)] = field
            for enum_proto in message.enum_type:
                self._add_enum(enum_proto, name)
            self._add_messages(message.nested_type, name, file_name)

    def _add_enum(self, enum_proto: descriptor_pb2.EnumDescriptorProto, prefix: str) -> None:
        name = f"{prefix}.{enum_proto.name}" if prefix else enum_proto.name
        self.enums[name] = enum_proto

    def field(self, message: str, field: str) -> descriptor_pb2.FieldDescriptorProto | None:
        return self.fields.get((message, field))

    def resolve_field_ref(self, ref, context_message: str):  # noqa: ANN001, ANN201
        message = ref.message or context_message
        field = self.field(message, ref.field)
        if field is None:
            return None, message
        return field, message

    def message_of_field(self, field: descriptor_pb2.FieldDescriptorProto) -> str | None:
        if field.type == descriptor_pb2.FieldDescriptorProto.TYPE_MESSAGE:
            return field.type_name.lstrip(".")
        return None

    def enum_of_field(self, field: descriptor_pb2.FieldDescriptorProto) -> str | None:
        if field.type == descriptor_pb2.FieldDescriptorProto.TYPE_ENUM:
            return field.type_name.lstrip(".")
        return None

    def enum_numbers(self, enum_name: str) -> set[int]:
        enum_proto = self.enums.get(enum_name)
        if enum_proto is None:
            return set()
        return {value.number for value in enum_proto.value}

    def enum_names(self, enum_name: str) -> set[str]:
        enum_proto = self.enums.get(enum_name)
        if enum_proto is None:
            return set()
        return {value.name for value in enum_proto.value}

    def oneof(self, message: str, name: str) -> descriptor_pb2.OneofDescriptorProto | None:
        message_proto = self.messages.get(message)
        if message_proto is None:
            return None
        for oneof in message_proto.oneof_decl:
            if oneof.name == name:
                return oneof
        return None

    def oneof_members(self, message: str, name: str) -> list[descriptor_pb2.FieldDescriptorProto]:
        return [
            field
            for field in self.messages[message].field
            if field.HasField("oneof_index")
            and self.messages[message].oneof_decl[field.oneof_index].name == name
        ]


class Registry:
    def __init__(self, meta, index: SchemaIndex) -> None:  # noqa: ANN001
        self.meta = meta
        self.index = index
        self.rules = {rule.id: rule for rule in meta.rules}
        if len(self.rules) != len(meta.rules):
            raise ValidationError(f"duplicate rule id in registry ({len(meta.rules)} entries)")

    def get(self, rule_id: str):  # noqa: ANN201
        return self.rules.get(rule_id)


def check_rule_payloads(registry: Registry, errors: Errors) -> None:
    for rule in registry.rules.values():
        kind = options.NasRuleKind.Name(rule.kind)
        readiness = options.NasRuleReadiness.Name(rule.readiness)
        if kind not in SUPPORTED_RULE_KINDS:
            fail(errors, f"{rule.id}: unsupported rule kind {kind}")
            continue
        if readiness not in SUPPORTED_READINESS:
            fail(errors, f"{rule.id}: unsupported readiness {readiness}")
            continue
        expected_payload = SUPPORTED_RULE_KINDS[kind]
        if not rule.HasField(expected_payload):
            fail(errors, f"{rule.id}: kind {kind} is missing payload {expected_payload}")
        for name in set(SUPPORTED_RULE_KINDS.values()) - {expected_payload}:
            if rule.HasField(name):
                fail(errors, f"{rule.id}: kind {kind} must not carry payload {name}")
        if not rule.spec_ref:
            fail(errors, f"{rule.id}: empty spec_ref")
        if not rule.summary:
            fail(errors, f"{rule.id}: empty summary")
        if readiness == "NAS_RULE_READINESS_INCOMPLETE" and not rule.readiness_note:
            fail(errors, f"{rule.id}: INCOMPLETE rule must carry a readiness_note")


def check_condition_expression(
    registry: Registry,
    expression,
    context_message: str,
    rule_id: str,
    errors: Errors,
) -> None:
    node = expression.WhichOneof("node")
    if node == "operand":
        operand = expression.operand
        kind = options.NasConditionOperandKind.Name(operand.kind)
        operator = options.NasConditionOperator.Name(operand.operator)
        if kind == "NAS_CONDITION_OPERAND_KIND_UNSPECIFIED":
            fail(errors, f"{rule_id}: unspecified condition operand kind")
        if operator == "NAS_CONDITION_OPERATOR_UNSPECIFIED":
            fail(errors, f"{rule_id}: unspecified condition operator")
        if kind == "NAS_CONDITION_OPERAND_KIND_CONTEXT_FLAG":
            if not operand.context_key:
                fail(errors, f"{rule_id}: CONTEXT_FLAG operand without context_key")
            if operator not in {
                "NAS_CONDITION_OPERATOR_IS_TRUE",
                "NAS_CONDITION_OPERATOR_IS_FALSE",
            }:
                fail(errors, f"{rule_id}: CONTEXT_FLAG operand needs IS_TRUE/IS_FALSE")
        elif kind == "NAS_CONDITION_OPERAND_KIND_FIELD_PRESENCE":
            field, _ = registry.index.resolve_field_ref(operand.field, context_message)
            if field is None:
                fail(
                    errors,
                    f"{rule_id}: FIELD_PRESENCE references unknown field "
                    f"{operand.field.message or context_message}.{operand.field.field}",
                )
            if operator not in {
                "NAS_CONDITION_OPERATOR_PRESENT",
                "NAS_CONDITION_OPERATOR_ABSENT",
            }:
                fail(errors, f"{rule_id}: FIELD_PRESENCE operand needs PRESENT/ABSENT")
        elif kind == "NAS_CONDITION_OPERAND_KIND_FIELD_VALUE":
            field, _ = registry.index.resolve_field_ref(operand.field, context_message)
            if field is None:
                fail(
                    errors,
                    f"{rule_id}: FIELD_VALUE references unknown field "
                    f"{operand.field.message or context_message}.{operand.field.field}",
                )
                return
            enum_name = registry.index.enum_of_field(field)
            if enum_name:
                known = registry.index.enum_names(enum_name)
                known_numbers = registry.index.enum_numbers(enum_name)
                for name in operand.enum_values:
                    if name not in known:
                        fail(errors, f"{rule_id}: unknown enum value {name} for {enum_name}")
                for number in operand.integer_values:
                    if number not in known_numbers:
                        fail(
                            errors,
                            f"{rule_id}: enum value {number} is not a member of {enum_name}",
                        )
                if not operand.enum_values and not operand.integer_values:
                    fail(errors, f"{rule_id}: enum FIELD_VALUE without compared values")
            else:
                if not operand.integer_values:
                    fail(errors, f"{rule_id}: numeric FIELD_VALUE without integer_values")
            if operator not in {
                "NAS_CONDITION_OPERATOR_EQUALS",
                "NAS_CONDITION_OPERATOR_NOT_EQUALS",
                "NAS_CONDITION_OPERATOR_IN",
                "NAS_CONDITION_OPERATOR_NOT_IN",
            }:
                fail(errors, f"{rule_id}: FIELD_VALUE operand needs a comparison operator")
        elif kind == "NAS_CONDITION_OPERAND_KIND_MESSAGE_DIRECTION":
            if not operand.directions:
                fail(errors, f"{rule_id}: MESSAGE_DIRECTION operand without directions")
            if operator not in {
                "NAS_CONDITION_OPERATOR_EQUALS",
                "NAS_CONDITION_OPERATOR_NOT_EQUALS",
                "NAS_CONDITION_OPERATOR_IN",
                "NAS_CONDITION_OPERATOR_NOT_IN",
            }:
                fail(errors, f"{rule_id}: MESSAGE_DIRECTION operand needs a comparison operator")
        elif kind in {
            "NAS_CONDITION_OPERAND_KIND_SEQUENCE_PREDECESSOR",
            "NAS_CONDITION_OPERAND_KIND_SEQUENCE_SUCCESSOR",
        }:
            field, _ = registry.index.resolve_field_ref(operand.field, context_message)
            if field is None or field.label != descriptor_pb2.FieldDescriptorProto.LABEL_REPEATED:
                fail(errors, f"{rule_id}: sequence operand needs a repeated list field")
            if not operand.integer_values and not operand.enum_values:
                fail(errors, f"{rule_id}: sequence operand without compared values")
    elif node in {"all_of", "any_of"}:
        junction = getattr(expression, node)
        if not junction.operands:
            fail(errors, f"{rule_id}: empty {node} junction")
        for child in junction.operands:
            check_condition_expression(registry, child, context_message, rule_id, errors)
    elif node == "not":
        check_condition_expression(
            registry, getattr(expression, "not"), context_message, rule_id, errors
        )
    else:
        fail(errors, f"{rule_id}: empty condition expression")


def check_condition_rules(registry: Registry, errors: Errors) -> None:
    for rule in registry.rules.values():
        if not rule.HasField("condition"):
            continue
        payload = rule.condition
        if not payload.bindings:
            fail(errors, f"{rule.id}: conditional rule without bindings")
        seen_targets: dict[tuple[str, str], int] = {}
        for binding in payload.bindings:
            field, message = registry.index.resolve_field_ref(
                binding.field, binding.field.message
            )
            if field is None:
                fail(
                    errors,
                    f"{rule.id}: binding target {binding.field.message}.{binding.field.field} "
                    "does not exist",
                )
                continue
            target = (message, field.name)
            scope_mask = {
                options.NAS_CONDITION_SCOPE_ENCODE: 1,
                options.NAS_CONDITION_SCOPE_DECODE: 2,
                options.NAS_CONDITION_SCOPE_BOTH: 3,
            }.get(binding.scope, 0)
            if seen_targets.get(target, 0) & scope_mask:
                fail(
                    errors,
                    f"{rule.id}: duplicate binding target {message}.{field.name} "
                    "with overlapping scope",
                )
            seen_targets[target] = seen_targets.get(target, 0) | scope_mask
            if binding.scope == options.NAS_CONDITION_SCOPE_UNSPECIFIED:
                fail(errors, f"{rule.id}: binding {message}.{field.name} without scope")
            relation = options.NasConditionPresenceRelation.Name(
                binding.presence_relation
            )
            if relation not in SUPPORTED_PRESENCE_RELATIONS:
                fail(
                    errors,
                    f"{rule.id}: binding {message}.{field.name} has "
                    f"unsupported presence_relation {relation}",
                )
            check_condition_expression(
                registry, binding.expression, message, rule.id, errors
            )


def check_available_enum_case(
    index: SchemaIndex,
    rule_id: str,
    discriminator: descriptor_pb2.FieldDescriptorProto,
    when_values,
    when_enum_values,
    errors: Errors,
) -> None:
    enum_name = index.enum_of_field(discriminator)
    if enum_name:
        if when_values:
            fail(errors, f"{rule_id}: enum discriminator must use when_enum_value")
        known = index.enum_names(enum_name)
        for name in when_enum_values:
            if name not in known:
                fail(errors, f"{rule_id}: unknown enum case value {name} for {enum_name}")
        if not when_enum_values and when_values:
            fail(errors, f"{rule_id}: enum discriminator without enum case value")
    else:
        if when_enum_values:
            fail(errors, f"{rule_id}: non-enum discriminator must use when_value")


def iter_layout_steps(steps):  # noqa: ANN001, ANN202
    """Yield every layout step depth-first, including nested conditional blocks."""
    for step in steps:
        yield step
        if step.steps:
            yield from iter_layout_steps(step.steps)


def check_nested_layout_reference(
    registry: Registry,
    rule_id: str,
    step,  # noqa: ANN001
    expected_message: str | None,
    errors: Errors,
) -> None:
    """Resolve a nested element-layout reference and check the encoded message."""
    rule_ref = step.element_layout_rule_id
    if not rule_ref:
        return
    nested = registry.get(rule_ref)
    if nested is None:
        fail(errors, f"{rule_id}: step {step.id} element_layout_rule_id {rule_ref} is not registered")
        return
    if not nested.HasField("element_layout"):
        fail(
            errors,
            f"{rule_id}: step {step.id} element_layout_rule_id {rule_ref} is not an "
            "element-layout rule",
        )
        return
    if expected_message is None:
        fail(
            errors,
            f"{rule_id}: step {step.id} element_layout_rule_id {rule_ref} is used on a "
            "field that is not a message",
        )
        return
    if nested.element_layout.element_message != expected_message:
        fail(
            errors,
            f"{rule_id}: step {step.id} layout {rule_ref} encodes "
            f"{nested.element_layout.element_message}, not {expected_message}",
        )


def check_conditional_block_field_conditions(
    registry: Registry,
    rule_id: str,
    step,  # noqa: ANN001
    element_message: str,
    block_bindings: set[tuple[str, str]],
    errors: Errors,
) -> None:
    """Check a conditional block against the conditions of the fields it gates.

    ``NasLayoutStep.condition_rule_id`` and the field's own
    ``(nas).condition_rule_id`` are allowed to differ when they are independent
    constraints: a block may contain a field whose presence has its own,
    separate rule. They describe the *same existence constraint* when the
    block's condition rule directly binds the field that a child step encodes;
    in that case the field must name exactly the block rule.

    The descriptor model cannot prove that two different condition rules are
    semantically equivalent, so no such equivalence is inferred here and no
    global "one rule per field" requirement is introduced. Only the structural
    overlap is enforced. The traversal covers the block's whole subtree,
    including nested conditional blocks: a field nested inside another block is
    still checked against every enclosing block condition that binds it, while
    each nested block is also checked by its own recursion.
    """
    for child in iter_layout_steps(step.steps):
        if not child.field:
            continue
        field = registry.index.field(element_message, child.field)
        if field is None:
            continue
        meta = field_option(field)
        if meta is None or not meta.condition_rule_id:
            continue
        if (element_message, child.field) not in block_bindings:
            continue
        if meta.condition_rule_id != step.condition_rule_id:
            fail(
                errors,
                f"{rule_id}: conditional block {step.id} condition "
                f"{step.condition_rule_id} gates field {child.field}, whose "
                f"condition_rule_id is {meta.condition_rule_id}; the same existence "
                "constraint must use one rule",
            )


def check_layout_steps(
    registry: Registry,
    rule_id: str,
    element_message: str,
    steps,  # noqa: ANN001
    layout_readiness: str,
    errors: Errors,
) -> None:
    """Validate one ordered layout step list in the context of its message.

    Nested ``CONDITIONAL_BLOCK`` steps inherit the element message of the layout
    they belong to: a nested field reference is resolved against that message,
    never against the top-level message or a guessed one.
    """
    index = registry.index
    step_ids: set[str] = set()
    for position, step in enumerate(steps):
        if not step.id:
            fail(errors, f"{rule_id}: layout step without id")
        elif step.id in step_ids:
            fail(errors, f"{rule_id}: duplicate layout step id {step.id}")
        step_ids.add(step.id)
        kind = options.NasLayoutStepKind.Name(step.kind)
        if kind == "NAS_LAYOUT_STEP_KIND_END":
            if position != len(steps) - 1:
                fail(errors, f"{rule_id}: END step {step.id} is not last in its block")
            continue
        if kind == "NAS_LAYOUT_STEP_KIND_FIXED_OCTETS":
            if step.octets == 0:
                fail(errors, f"{rule_id}: fixed-octets step {step.id} without octets")
            continue
        if kind in {
            "NAS_LAYOUT_STEP_KIND_FIELD",
            "NAS_LAYOUT_STEP_KIND_LENGTH_FIELD",
        }:
            field = index.field(element_message, step.field)
            if field is None:
                fail(
                    errors,
                    f"{rule_id}: step {step.id} references unknown field "
                    f"{element_message}.{step.field}",
                )
                continue
            if step.length_from_field:
                source = index.field(element_message, step.length_from_field)
                if source is None:
                    fail(
                        errors,
                        f"{rule_id}: step {step.id} length_from_field "
                        f"{step.length_from_field} does not exist",
                    )
            if kind == "NAS_LAYOUT_STEP_KIND_LENGTH_FIELD":
                if field.type not in SCALAR_TYPES:
                    fail(errors, f"{rule_id}: length field {step.field} is not scalar")
                if step.length_derivation_rule_id:
                    derivation = registry.get(step.length_derivation_rule_id)
                    if derivation is None:
                        fail(
                            errors,
                            f"{rule_id}: step {step.id} references unknown "
                            f"length derivation {step.length_derivation_rule_id}",
                        )
                    elif not derivation.HasField("length_derivation"):
                        fail(
                            errors,
                            f"{rule_id}: {step.length_derivation_rule_id} is not a "
                            "length-derivation rule",
                        )
                    else:
                        ref = derivation.length_derivation.length_field
                        if ref.field != step.field or (
                            ref.message and ref.message != element_message
                        ):
                            fail(
                                errors,
                                f"{rule_id}: step {step.id} derivation "
                                f"{step.length_derivation_rule_id} targets "
                                f"{ref.message}.{ref.field}",
                            )
                elif not step.length_width:
                    fail(
                        errors,
                        f"{rule_id}: length step {step.id} without width or derivation",
                    )
            if step.element_layout_rule_id:
                check_nested_layout_reference(
                    registry,
                    rule_id,
                    step,
                    index.message_of_field(field),
                    errors,
                )
            continue
        if kind == "NAS_LAYOUT_STEP_KIND_DISCRIMINATOR_OCTET":
            if index.oneof(element_message, step.field) is None:
                fail(
                    errors,
                    f"{rule_id}: discriminator step {step.id} field {step.field} "
                    "is not a oneof",
                )
            continue
        if kind == "NAS_LAYOUT_STEP_KIND_ONE_OF_VARIANT":
            if index.oneof(element_message, step.field) is None:
                fail(
                    errors,
                    f"{rule_id}: one-of step {step.id} field {step.field} is not a oneof",
                )
                continue
            if step.element_layout_rule_id:
                members = {
                    index.message_of_field(member)
                    for member in index.oneof_members(element_message, step.field)
                }
                members.discard(None)
                nested = registry.get(step.element_layout_rule_id)
                if nested is None:
                    fail(
                        errors,
                        f"{rule_id}: one-of step {step.id} element_layout_rule_id "
                        f"{step.element_layout_rule_id} is not registered",
                    )
                elif not nested.HasField("element_layout"):
                    fail(
                        errors,
                        f"{rule_id}: one-of step {step.id} element_layout_rule_id "
                        f"{step.element_layout_rule_id} is not an element-layout rule",
                    )
                elif nested.element_layout.element_message not in members:
                    fail(
                        errors,
                        f"{rule_id}: one-of step {step.id} layout "
                        f"{step.element_layout_rule_id} encodes "
                        f"{nested.element_layout.element_message}, which is not a member "
                        f"of oneof {step.field}",
                    )
            continue
        if kind == "NAS_LAYOUT_STEP_KIND_REPEATED_ELEMENT":
            field = index.field(element_message, step.field)
            if field is None:
                fail(
                    errors,
                    f"{rule_id}: repeated step {step.id} field {step.field} "
                    f"does not exist in {element_message}",
                )
                continue
            if field.label != descriptor_pb2.FieldDescriptorProto.LABEL_REPEATED:
                fail(
                    errors,
                    f"{rule_id}: repeated step {step.id} field {step.field} "
                    f"in {element_message} is not repeated",
                )
            element_field_message = index.message_of_field(field)
            if element_field_message is None:
                fail(
                    errors,
                    f"{rule_id}: repeated step {step.id} field {step.field} is not a "
                    "message list",
                )
            if not step.element_layout_rule_id:
                fail(
                    errors,
                    f"{rule_id}: repeated step {step.id} without element_layout_rule_id",
                )
            else:
                check_nested_layout_reference(
                    registry,
                    rule_id,
                    step,
                    element_field_message,
                    errors,
                )
            termination = options.NasLayoutTermination.Name(step.termination)
            if termination == "NAS_LAYOUT_TERMINATION_UNSPECIFIED":
                fail(errors, f"{rule_id}: repeated step {step.id} without termination")
            if termination == "NAS_LAYOUT_TERMINATION_ELEMENT_COUNT":
                count_rule = registry.get(step.count_rule_id)
                if count_rule is None:
                    fail(
                        errors,
                        f"{rule_id}: step {step.id} references unknown count rule "
                        f"{step.count_rule_id}",
                    )
                elif not count_rule.HasField("count"):
                    fail(
                        errors,
                        f"{rule_id}: step {step.id} count_rule_id {step.count_rule_id} "
                        "is not a count rule",
                    )
                else:
                    binding = count_rule.count
                    if binding.list_field.field != step.field:
                        fail(
                            errors,
                            f"{rule_id}: count rule {step.count_rule_id} counts "
                            f"{binding.list_field.field}, not {step.field}",
                        )
                    if (
                        binding.list_field.message
                        and binding.list_field.message != element_message
                    ):
                        fail(
                            errors,
                            f"{rule_id}: count rule {step.count_rule_id} counts a list "
                            f"in {binding.list_field.message}, not {element_message}",
                        )
            if termination == "NAS_LAYOUT_TERMINATION_NEXT_MARKER":
                if not step.terminator_values or not step.terminator_width_octets:
                    fail(
                        errors,
                        f"{rule_id}: next-marker step {step.id} needs values and width",
                    )
            continue
        if kind == "NAS_LAYOUT_STEP_KIND_CONDITIONAL_BLOCK":
            condition = registry.get(step.condition_rule_id)
            if condition is None or not condition.HasField("condition"):
                fail(
                    errors,
                    f"{rule_id}: conditional block {step.id} references "
                    f"{step.condition_rule_id!r} which is not a conditional rule",
                )
            else:
                readiness = options.NasRuleReadiness.Name(condition.readiness)
                if readiness == "NAS_RULE_READINESS_SEMANTIC_ONLY":
                    fail(
                        errors,
                        f"{rule_id}: conditional block {step.id} cannot use "
                        f"SEMANTIC_ONLY condition rule {step.condition_rule_id}",
                    )
                bindings = {
                    (binding.field.message or element_message, binding.field.field)
                    for binding in condition.condition.bindings
                }
                if not any(message == element_message for message, _field in bindings):
                    fail(
                        errors,
                        f"{rule_id}: conditional block {step.id} condition rule "
                        f"{step.condition_rule_id} has no binding in {element_message}",
                    )
                else:
                    check_conditional_block_field_conditions(
                        registry,
                        rule_id,
                        step,
                        element_message,
                        bindings,
                        errors,
                    )
            if not step.steps:
                fail(errors, f"{rule_id}: conditional block {step.id} without steps")
            else:
                check_layout_steps(
                    registry,
                    rule_id,
                    element_message,
                    step.steps,
                    layout_readiness,
                    errors,
                )
            continue
        if kind == "NAS_LAYOUT_STEP_KIND_DELEGATED_PAYLOAD":
            delegated = registry.get(step.delegation_rule_id)
            if delegated is None or not delegated.HasField("delegated"):
                fail(
                    errors,
                    f"{rule_id}: delegated payload {step.id} references "
                    f"{step.delegation_rule_id!r} which is not a delegated rule",
                )
            elif (
                not delegated.delegated.boundary_known
                and layout_readiness != "NAS_RULE_READINESS_INCOMPLETE"
            ):
                fail(
                    errors,
                    f"{rule_id}: delegated payload {step.id} delegates an unknown "
                    f"boundary ({step.delegation_rule_id}) but the layout is classified "
                    f"{layout_readiness}",
                )
            continue
        fail(errors, f"{rule_id}: unsupported layout step kind {kind}")


def check_layout_rules(registry: Registry, errors: Errors) -> None:
    index = registry.index
    for rule in registry.rules.values():
        if not rule.HasField("element_layout"):
            continue
        layout = rule.element_layout
        if layout.element_message not in index.messages:
            fail(errors, f"{rule.id}: unknown element_message {layout.element_message}")
            continue
        if not layout.steps:
            fail(errors, f"{rule.id}: empty layout")
            continue
        check_layout_steps(
            registry,
            rule.id,
            layout.element_message,
            layout.steps,
            options.NasRuleReadiness.Name(rule.readiness),
            errors,
        )


def check_count_rules(registry: Registry, errors: Errors) -> None:
    index = registry.index
    for rule in registry.rules.values():
        if not rule.HasField("count"):
            continue
        payload = rule.count
        count_field, count_message = index.resolve_field_ref(
            payload.count_field, payload.count_field.message
        )
        list_field, _ = index.resolve_field_ref(payload.list_field, payload.list_field.message)
        if count_field is None:
            fail(errors, f"{rule.id}: unknown count field")
            continue
        if list_field is None:
            fail(errors, f"{rule.id}: unknown list field")
        elif list_field.label != descriptor_pb2.FieldDescriptorProto.LABEL_REPEATED:
            fail(errors, f"{rule.id}: list field {payload.list_field.field} is not repeated")
        if count_field.options.Extensions[options.nas].count_rule_id != rule.id:
            fail(errors, f"{rule.id}: count field does not reference this rule")
        if payload.HasField("discriminator_field"):
            discriminator, discriminator_message = index.resolve_field_ref(
                payload.discriminator_field, count_message
            )
            if discriminator is None:
                fail(errors, f"{rule.id}: unknown discriminator field")
            else:
                for case in payload.cases:
                    check_available_enum_case(
                        index,
                        rule.id,
                        discriminator,
                        case.when_value,
                        case.when_enum_value,
                        errors,
                    )
                    if case.HasField("list_field"):
                        case_list, _ = index.resolve_field_ref(
                            case.list_field, case.list_field.message
                        )
                        if case_list is None:
                            fail(errors, f"{rule.id}: case list field does not exist")
                        elif case_list.label != descriptor_pb2.FieldDescriptorProto.LABEL_REPEATED:
                            fail(errors, f"{rule.id}: case list field is not repeated")
        elif payload.cases:
            fail(errors, f"{rule.id}: cases without a discriminator field")
        if payload.max_count and payload.min_count > payload.max_count:
            fail(errors, f"{rule.id}: min_count greater than max_count")


def check_length_derivation_rules(registry: Registry, errors: Errors) -> None:
    index = registry.index
    for rule in registry.rules.values():
        if not rule.HasField("length_derivation"):
            continue
        payload = rule.length_derivation
        length_field, message = index.resolve_field_ref(
            payload.length_field, payload.length_field.message
        )
        if length_field is None:
            fail(errors, f"{rule.id}: unknown length field")
            continue
        if length_field.type not in SCALAR_TYPES:
            fail(errors, f"{rule.id}: length field is not scalar")
        if payload.HasField("measured_field"):
            measured, _ = index.resolve_field_ref(payload.measured_field, message)
            if measured is None:
                fail(errors, f"{rule.id}: unknown measured field")
        if payload.HasField("discriminator_field"):
            discriminator, _ = index.resolve_field_ref(
                payload.discriminator_field, message
            )
            if discriminator is None:
                fail(errors, f"{rule.id}: unknown discriminator field")
            else:
                for case in payload.cases:
                    check_available_enum_case(
                        index,
                        rule.id,
                        discriminator,
                        case.when_value,
                        case.when_enum_value,
                        errors,
                    )
        elif payload.cases:
            fail(errors, f"{rule.id}: cases without a discriminator field")
        if payload.length_width_rule_id:
            width_rule = registry.get(payload.length_width_rule_id)
            if width_rule is None or not width_rule.HasField("length_width"):
                fail(
                    errors,
                    f"{rule.id}: unknown length-width rule {payload.length_width_rule_id}",
                )
        field_meta = field_option(length_field)
        if field_meta is not None and field_meta.length_derivation_rule_id != rule.id:
            fail(errors, f"{rule.id}: length field does not reference this rule")


def check_placement_rules(registry: Registry, errors: Errors) -> None:
    index = registry.index
    for rule in registry.rules.values():
        if not rule.HasField("placement"):
            continue
        payload = rule.placement
        segment_numbers = [segment.segment for segment in payload.segments]
        if segment_numbers != list(range(1, len(segment_numbers) + 1)):
            fail(errors, f"{rule.id}: placement segments must be numbered 1..n in order")
        messages = set()
        for segment in payload.segments:
            if not segment.fields:
                fail(errors, f"{rule.id}: placement segment {segment.segment} has no field")
            for field_ref in segment.fields:
                field, message = index.resolve_field_ref(field_ref, field_ref.message)
                if field is None:
                    fail(
                        errors,
                        f"{rule.id}: placement field {field_ref.message}.{field_ref.field} "
                        "does not exist",
                    )
                    continue
                messages.add(message)
                meta = field_option(field)
                if meta is None or meta.placement_rule_id != rule.id:
                    fail(
                        errors,
                        f"{rule.id}: placement field {message}.{field.name} does not "
                        "reference this rule",
                    )
        if len(messages) > 1:
            fail(errors, f"{rule.id}: placement fields span several messages {sorted(messages)}")
        for message in messages:
            if payload.after_block and index.oneof(message, payload.after_block) is None:
                field = index.field(message, payload.after_block)
                if field is None:
                    fail(
                        errors,
                        f"{rule.id}: after_block {payload.after_block} is neither a field "
                        f"nor a oneof of {message}",
                    )


def check_consistency_rules(registry: Registry, errors: Errors) -> None:
    index = registry.index
    for rule in registry.rules.values():
        if not rule.HasField("consistency"):
            continue
        payload = rule.consistency
        if not payload.fields:
            fail(errors, f"{rule.id}: consistency rule without bound fields")
        for field_ref in payload.fields:
            field, _ = index.resolve_field_ref(field_ref, field_ref.message)
            if field is None:
                fail(
                    errors,
                    f"{rule.id}: consistency field {field_ref.message}.{field_ref.field} "
                    "does not exist",
                )
        if payload.kind == options.NAS_CONSISTENCY_KIND_SEQUENCE_PAIRING:
            if not payload.HasField("sequence_pairing"):
                fail(errors, f"{rule.id}: sequence pairing without payload")
                continue
            pairing = payload.sequence_pairing
            list_field, message = index.resolve_field_ref(
                pairing.list_field, pairing.list_field.message
            )
            if list_field is None or list_field.label != descriptor_pb2.FieldDescriptorProto.LABEL_REPEATED:
                fail(errors, f"{rule.id}: sequence pairing list field is not repeated")
                continue
            discriminator = index.field(message, pairing.discriminator_field)
            element_message = index.message_of_field(list_field)
            element_discriminator = (
                index.field(element_message, pairing.discriminator_field)
                if element_message
                else None
            )
            if discriminator is None and element_discriminator is None:
                fail(errors, f"{rule.id}: sequence pair discriminator does not exist")
            elif (
                not pairing.first_values
                or not pairing.second_values
                or len(pairing.first_values) != len(pairing.second_values)
            ):
                fail(errors, f"{rule.id}: sequence pair value sets are empty or unbalanced")


def check_delegated_rules(registry: Registry, errors: Errors) -> None:
    for rule in registry.rules.values():
        if not rule.HasField("delegated"):
            continue
        payload = rule.delegated
        readiness = options.NasRuleReadiness.Name(rule.readiness)
        boundary = options.NasDelegationBoundary.Name(payload.boundary)
        if not payload.specification or not payload.clause:
            fail(errors, f"{rule.id}: delegated rule without specification/clause")
        if boundary == "NAS_DELEGATION_BOUNDARY_UNSPECIFIED" and payload.boundary_known:
            fail(errors, f"{rule.id}: delegated rule without boundary kind")
        if boundary == "NAS_DELEGATION_BOUNDARY_FIXED_OCTETS" and payload.fixed_octets == 0:
            fail(errors, f"{rule.id}: fixed-octets delegation without fixed_octets")
        if boundary == "NAS_DELEGATION_BOUNDARY_VARIANT_OCTETS" and not payload.variant_octets:
            fail(errors, f"{rule.id}: variant-octets delegation without variant_octets")
        if payload.boundary_known and readiness != "NAS_RULE_READINESS_DELEGATED":
            fail(errors, f"{rule.id}: known boundary must be classified DELEGATED")
        if not payload.boundary_known and readiness != "NAS_RULE_READINESS_INCOMPLETE":
            fail(errors, f"{rule.id}: unknown boundary must be classified INCOMPLETE")
        if payload.value_domain_delegated and not payload.boundary_spec_ref:
            fail(errors, f"{rule.id}: delegated value domain without boundary_spec_ref")


def check_spec_conflicts(
    registry: Registry, index: SchemaIndex, errors: Errors
) -> None:
    """Validate the semantic payload of every recorded spec conflict.

    A conflict is evidence, not prose: its id must be unique, its treatment must
    be a declared value, the rules it names must exist and be used in the
    information element that records it, and an INCOMPLETE rule may only be
    paired with a fail-closed treatment.
    """
    seen_ids: dict[str, str] = {}
    all_conflict_rule_ids: set[str] = set()
    for message_name, message in index.messages.items():
        ie_meta = ie_option(message)
        if ie_meta is None or not ie_meta.spec_conflicts:
            continue
        reachable_rules: set[str] = set()
        for reachable_message in walk_reachable_messages(index, message_name):
            for rule_id, _option_name, _field_path in collect_message_rule_references(
                index, reachable_message
            ):
                reachable_rules.add(rule_id)
        reachable_rules = expand_rule_closure(registry, reachable_rules)
        for conflict in ie_meta.spec_conflicts:
            if not conflict.id:
                fail(errors, f"{message_name}: spec conflict without id")
                continue
            if conflict.id in seen_ids:
                fail(
                    errors,
                    f"{conflict.id}: duplicate spec conflict id "
                    f"(also recorded on {seen_ids[conflict.id]})",
                )
            else:
                seen_ids[conflict.id] = message_name
            for attribute in (
                "clause",
                "clause_assertion",
                "table",
                "table_assertion",
                "schema_resolution",
            ):
                if not getattr(conflict, attribute):
                    fail(errors, f"{conflict.id}: empty {attribute}")
            if conflict.validator_treatment not in set(
                options.NasSpecConflictTreatment.values()
            ):
                fail(
                    errors,
                    f"{conflict.id}: undefined validator_treatment "
                    f"{conflict.validator_treatment}",
                )
                continue
            treatment = options.NasSpecConflictTreatment.Name(
                conflict.validator_treatment
            )
            if treatment == "NAS_SPEC_CONFLICT_TREATMENT_UNSPECIFIED":
                fail(errors, f"{conflict.id}: validator_treatment is unspecified")
                continue
            for rule_id in conflict.rule_ids:
                all_conflict_rule_ids.add(rule_id)
                rule = registry.get(rule_id)
                if rule is None:
                    fail(errors, f"{conflict.id}: rule_ids names unregistered rule {rule_id}")
                    continue
                if rule_id not in reachable_rules:
                    fail(
                        errors,
                        f"{conflict.id}: rule {rule_id} is not used by "
                        f"{message_name} or a message reachable from it",
                    )
                readiness = options.NasRuleReadiness.Name(rule.readiness)
                if (
                    readiness == "NAS_RULE_READINESS_INCOMPLETE"
                    and treatment != FAIL_CLOSED_CONFLICT_TREATMENT
                ):
                    fail(
                        errors,
                        f"{conflict.id}: INCOMPLETE rule {rule_id} must be paired "
                        "with a fail-closed treatment "
                        f"({FAIL_CLOSED_CONFLICT_TREATMENT}), not {treatment}",
                    )
                if (
                    treatment == "NAS_SPEC_CONFLICT_TREATMENT_ENFORCE"
                    and readiness == "NAS_RULE_READINESS_INCOMPLETE"
                ):
                    fail(
                        errors,
                        f"{conflict.id}: ENFORCE treatment cannot apply to "
                        f"INCOMPLETE rule {rule_id}",
                    )
    # Every known (non-forward-compatibility) INCOMPLETE rule must be traceable
    # to a recorded conflict instead of being hidden in the registry.
    forward_compatibility = forward_compatibility_rule_ids(registry, index)
    for rule in registry.rules.values():
        readiness = options.NasRuleReadiness.Name(rule.readiness)
        if readiness != "NAS_RULE_READINESS_INCOMPLETE":
            continue
        if rule.id in forward_compatibility:
            continue
        if rule.id not in all_conflict_rule_ids:
            fail(
                errors,
                f"{rule.id}: known INCOMPLETE rule is not named by any recorded "
                "spec conflict",
            )


def check_iei_width_matches_category(
    message_name: str,
    field_name: str,
    meta,  # noqa: ANN001
    label: str,
    errors: Errors,
) -> None:
    """Check a declared IEI width against the IE format/category pair.

    TS 24.007 clause 11.2.1.1.3: an IE whose IEI is a half octet has format TV
    and a half-octet value part. Clause 11.2.1.1.4 assigns those IEs to type 1.
    Therefore a 4-bit IEI is only valid together with format TV and category
    TYPE_1, and a type 1 IE must declare the half-octet (4-bit) IEI. Other IE
    categories cannot carry a 4-bit IEI.

    The declared width is the *occurrence's* IEI width; the field's format and
    category are the normative metadata for that occurrence (and for an
    alternate IEI, the alternate codepoint shares the occurrence's format).
    """
    width = meta.iei_width_bits
    category = meta.category
    if width == 4:
        if category != options.NAS_IE_CATEGORY_TYPE_1:
            fail(
                errors,
                f"{message_name}.{field_name}: {label} width 4 is a type 1 "
                "half-octet IEI, so the category must be TYPE_1 "
                "(TS 24.007 11.2.1.1.3/11.2.1.1.4)",
            )
        if meta.format != options.NAS_IE_FORMAT_TV:
            fail(
                errors,
                f"{message_name}.{field_name}: {label} width 4 is a type 1 "
                "half-octet IEI, so the format must be TV "
                "(TS 24.007 11.2.1.1.3)",
            )
    elif category == options.NAS_IE_CATEGORY_TYPE_1:
        fail(
            errors,
            f"{message_name}.{field_name}: {label} is TYPE_1 but its width is "
            f"{width} bits; type 1 IEs use a 4-bit half-octet IEI "
            "(TS 24.007 11.2.1.1.4)",
        )


def check_iei_and_encoding_order(registry: Registry, errors: Errors) -> None:
    """Validate IEI and encoding-order metadata inside each message scope.

    Uniqueness is per message: the same IEI in a different message is normal
    NAS practice and must not be reported as a schema-wide duplicate.
    """
    index = registry.index
    for message_name, message in index.messages.items():
        codepoints: dict[tuple[int, int], str] = {}

        def add_codepoint(width: int, value: int, label: str, field_name: str) -> None:
            if width not in {4, 8}:
                fail(
                    errors,
                    f"{message_name}.{field_name}: {label} width {width} is not 4 or 8 bits",
                )
                return
            if value >= (1 << width):
                fail(
                    errors,
                    f"{message_name}.{field_name}: {label} value 0x{value:X} does not "
                    f"fit {width} bits",
                )
            key = (width, value)
            if key in codepoints:
                fail(
                    errors,
                    f"{message_name}.{field_name}: {label} 0x{value:X}/{width}bit "
                    f"duplicates {codepoints[key]} in the same message",
                )
                return
            codepoints[key] = f"{field_name} ({label})"

        for field in message.field:
            meta = field_option(field)
            if meta is None or meta.decoder_only:
                continue
            if meta.HasField("iei"):
                add_codepoint(meta.iei_width_bits, meta.iei, "IEI", field.name)
                if meta.format == options.NAS_IE_FORMAT_UNSPECIFIED:
                    fail(errors, f"{message_name}.{field.name}: IEI without format")
                if meta.category == options.NAS_IE_CATEGORY_UNSPECIFIED:
                    fail(errors, f"{message_name}.{field.name}: IEI without category")
                check_iei_width_matches_category(
                    message_name, field.name, meta, "IEI", errors
                )
                if meta.presence == options.NAS_IE_PRESENCE_UNSPECIFIED:
                    fail(errors, f"{message_name}.{field.name}: IEI without presence")
                # An OPTIONAL occurrence is not automatically a hidden
                # conditional IE: it may be genuinely optional. A condition
                # rule is required only for CONDITIONAL presence (checked
                # below); an OPTIONAL occurrence that does carry one is still
                # validated against the registry.
                if not (
                    (meta.HasField("value_min_octets") and meta.HasField("value_max_octets"))
                    or meta.value_bits
                ):
                    fail(errors, f"{message_name}.{field.name}: IE without value bounds")
                for alternate in meta.alternate_iei:
                    if not alternate.condition_rule_id:
                        fail(
                            errors,
                            f"{message_name}.{field.name}: alternate IEI without "
                            "condition rule",
                        )
                    add_codepoint(
                        alternate.iei_width_bits,
                        alternate.iei,
                        "alternate IEI",
                        field.name,
                    )
                    # The alternate codepoint replaces the IEI of this same
                    # occurrence, so it must be encodable with that occurrence's
                    # format/category: a half-octet (4-bit) alternate is only a
                    # type 1 TV IEI, and a type 1 occurrence always uses one.
                    if alternate.iei_width_bits == 4:
                        if meta.category != options.NAS_IE_CATEGORY_TYPE_1:
                            fail(
                                errors,
                                f"{message_name}.{field.name}: alternate IEI width 4 "
                                "is a type 1 half-octet IEI but the category is not "
                                "TYPE_1 (TS 24.007 11.2.1.1.3/11.2.1.1.4)",
                            )
                        if meta.format != options.NAS_IE_FORMAT_TV:
                            fail(
                                errors,
                                f"{message_name}.{field.name}: alternate IEI width 4 "
                                "is a type 1 half-octet IEI but the format is not TV "
                                "(TS 24.007 11.2.1.1.3)",
                            )
                    elif meta.category == options.NAS_IE_CATEGORY_TYPE_1:
                        fail(
                            errors,
                            f"{message_name}.{field.name}: TYPE_1 alternate IEI width "
                            f"{alternate.iei_width_bits} is not a 4-bit half octet "
                            "(TS 24.007 11.2.1.1.4)",
                        )
                    rule = registry.get(alternate.condition_rule_id)
                    if rule is not None and rule.HasField("alternate_iei"):
                        if rule.alternate_iei.iei_width_bits != alternate.iei_width_bits:
                            fail(
                                errors,
                                f"{message_name}.{field.name}: alternate IEI width "
                                "disagrees with the alternate-IEI rule",
                            )
        # A non-synthetic oneof is a single wire-level position whose members are
        # mutually exclusive alternatives: exactly one of them is encoded, so all
        # members must declare that position and must agree on it. Synthetic
        # oneofs (the proto3 `optional` representation) are ordinary fields and
        # take part in the per-message slot map below like any other field.
        oneof_orders: dict[str, int] = {}
        oneof_owner: dict[str, str] = {}
        for field in message.field:
            meta = field_option(field)
            if meta is None or meta.decoder_only:
                continue
            if not field.HasField("oneof_index"):
                continue
            oneof_name = message.oneof_decl[field.oneof_index].name
            if oneof_name.startswith("_"):
                continue
            oneof_owner.setdefault(oneof_name, field.name)
            if not meta.HasField("encoding_order"):
                fail(
                    errors,
                    f"{message_name}.{field.name}: member of oneof {oneof_name} "
                    "without encoding_order",
                )
                continue
            if meta.encoding_order < 1:
                fail(
                    errors,
                    f"{message_name}.{field.name}: encoding_order must be 1-based",
                )
                continue
            if oneof_name in oneof_orders:
                if oneof_orders[oneof_name] != meta.encoding_order:
                    fail(
                        errors,
                        f"{message_name}: mutually exclusive members of oneof "
                        f"{oneof_name} must share one encoding position; "
                        f"{field.name} declares {meta.encoding_order} but "
                        f"{oneof_owner[oneof_name]} declares "
                        f"{oneof_orders[oneof_name]}",
                    )
                continue
            oneof_orders[oneof_name] = meta.encoding_order

        non_oneof_orders: dict[int, str] = {}
        for field in message.field:
            meta = field_option(field)
            if meta is None or meta.decoder_only:
                continue
            if not meta.HasField("encoding_order"):
                continue
            if field.HasField("oneof_index"):
                if not message.oneof_decl[field.oneof_index].name.startswith("_"):
                    continue
            if meta.encoding_order < 1:
                fail(
                    errors,
                    f"{message_name}.{field.name}: encoding_order must be 1-based",
                )
            elif meta.encoding_order in non_oneof_orders:
                fail(
                    errors,
                    f"{message_name}.{field.name}: encoding_order "
                    f"{meta.encoding_order} duplicates "
                    f"{non_oneof_orders[meta.encoding_order]}",
                )
            else:
                non_oneof_orders[meta.encoding_order] = field.name
        slot_owner = {
            order: f"field {name}" for order, name in non_oneof_orders.items()
        }
        for oneof_name, order in oneof_orders.items():
            if order in slot_owner:
                fail(
                    errors,
                    f"{message_name}: oneof {oneof_name} encoding_order {order} "
                    f"collides with {slot_owner[order]}",
                )
                continue
            slot_owner[order] = f"oneof {oneof_name}"




def check_rule_references(registry: Registry, index: SchemaIndex, errors: Errors) -> None:
    for message_name, message in index.messages.items():
        ie_meta = ie_option(message)
        if ie_meta is not None and ie_meta.value_layout_rule_id:
            rule = registry.get(ie_meta.value_layout_rule_id)
            if rule is None or not rule.HasField("element_layout"):
                fail(
                    errors,
                    f"{message_name}: value_layout_rule_id {ie_meta.value_layout_rule_id} "
                    "is not an element-layout rule",
                )
        wire_meta = wire_option(message)
        if wire_meta is not None and wire_meta.layout_rule_id:
            rule = registry.get(wire_meta.layout_rule_id)
            if rule is None or not rule.HasField("element_layout"):
                fail(
                    errors,
                    f"{message_name}: layout_rule_id {wire_meta.layout_rule_id} "
                    "is not an element-layout rule",
                )
            elif rule.element_layout.element_message != message_name:
                fail(
                    errors,
                    f"{message_name}: layout_rule_id {wire_meta.layout_rule_id} encodes "
                    f"{rule.element_layout.element_message}",
                )
        for field in message.field:
            meta = field_option(field)
            if meta is None:
                continue
            if meta.decoder_only:
                continue
            for option_name, kind in FIELD_RULE_OPTIONS:
                rule_id = getattr(meta, option_name)
                if not rule_id:
                    continue
                rule = registry.get(rule_id)
                if rule is None:
                    fail(
                        errors,
                        f"{message_name}.{field.name}: {option_name} {rule_id} is not registered",
                    )
                    continue
                if options.NasRuleKind.Name(rule.kind) != kind:
                    fail(
                        errors,
                        f"{message_name}.{field.name}: {option_name} {rule_id} is "
                        f"{options.NasRuleKind.Name(rule.kind)}, expected {kind}",
                    )
                if kind == "NAS_RULE_KIND_CONDITIONAL":
                    bindings = {
                        (binding.field.message or message_name, binding.field.field)
                        for binding in rule.condition.bindings
                    }
                    if (message_name, field.name) not in bindings:
                        fail(
                            errors,
                            f"{message_name}.{field.name}: condition rule {rule_id} has no "
                            "binding for this field",
                        )
                if kind == "NAS_RULE_KIND_LENGTH_WIDTH" and field.type in SCALAR_TYPES:
                    for case in rule.length_width.cases:
                        if case.discriminator_field and index.field(
                            message_name, case.discriminator_field
                        ) is None:
                            fail(
                                errors,
                                f"{message_name}.{field.name}: length-width rule {rule_id} "
                                f"case discriminator {case.discriminator_field} is not a "
                                f"field of {message_name}",
                            )
                if kind == "NAS_RULE_KIND_DELEGATED_STRUCTURE":
                    if meta.value_source not in {"wire", "delegated"}:
                        fail(
                            errors,
                            f"{message_name}.{field.name}: delegation rule {rule_id} used "
                            f"with value_source {meta.value_source!r}",
                        )
            for alternate in meta.alternate_iei:
                rule = registry.get(alternate.condition_rule_id)
                if rule is None:
                    fail(
                        errors,
                        f"{message_name}.{field.name}: alternate IEI rule "
                        f"{alternate.condition_rule_id!r} is not registered",
                    )
                elif options.NasRuleKind.Name(rule.kind) != "NAS_RULE_KIND_ALTERNATE_IEI":
                    fail(
                        errors,
                        f"{message_name}.{field.name}: alternate IEI "
                        f"{alternate.condition_rule_id!r} kind mismatch",
                    )
                elif rule.alternate_iei.primary_iei != meta.iei:
                    fail(
                        errors,
                        f"{message_name}.{field.name}: alternate IEI rule primary IEI "
                        "does not match the field IEI",
                    )
            if meta.value_source == "delegated" and not meta.delegation_rule_id:
                fail(
                    errors,
                    f"{message_name}.{field.name}: delegated value without delegation_rule_id",
                )
            if meta.value_source == "delegated" and not meta.HasField("delegation_rule_id"):
                fail(
                    errors,
                    f"{message_name}.{field.name}: delegated value without delegation_rule_id",
                )
            if meta.variable_position and not meta.placement_rule_id:
                fail(
                    errors,
                    f"{message_name}.{field.name}: variable_position without placement_rule_id",
                )
            if meta.length_indicator and meta.length_width_rule_id:
                width_rule = registry.get(meta.length_width_rule_id)
                if width_rule is not None and width_rule.HasField("length_width"):
                    if width_rule.length_width.default_width != meta.length_indicator:
                        fail(
                            errors,
                            f"{message_name}.{field.name}: length_indicator disagrees with "
                            f"length_width_rule_id {meta.length_width_rule_id} default",
                        )
            if meta.count_source_field:
                count_field = index.field(message_name, meta.count_source_field)
                if count_field is None:
                    fail(
                        errors,
                        f"{message_name}.{field.name}: count_source_field "
                        f"{meta.count_source_field} does not exist",
                    )
                elif field.label != descriptor_pb2.FieldDescriptorProto.LABEL_REPEATED:
                    fail(
                        errors,
                        f"{message_name}.{field.name}: count_source_field on a non-repeated field",
                    )
            if (
                field.label == descriptor_pb2.FieldDescriptorProto.LABEL_REPEATED
                and field.type == descriptor_pb2.FieldDescriptorProto.TYPE_MESSAGE
                and not meta.element_layout_rule_id
            ):
                fail(
                    errors,
                    f"{message_name}.{field.name}: repeated message field without "
                    "element_layout_rule_id",
                )


def check_condition_bindings_are_targeted(registry: Registry, errors: Errors) -> None:
    """Every conditional binding should be referenced by its target field."""
    for rule in registry.rules.values():
        if not rule.HasField("condition"):
            continue
        for binding in rule.condition.bindings:
            field, message = registry.index.resolve_field_ref(
                binding.field, binding.field.message
            )
            if field is None:
                continue
            meta = field_option(field)
            if meta is None or meta.condition_rule_id != rule.id:
                fail(
                    errors,
                    f"{rule.id}: binding target {message}.{field.name} does not reference "
                    "this condition rule",
                )


def walk_reachable_messages(
    index: SchemaIndex, root: str
) -> dict[str, set[str]]:
    """Return message -> set of fields that lead to another message."""
    reachable: dict[str, set[str]] = {}
    queue = [root]
    while queue:
        message_name = queue.pop()
        if message_name in reachable or message_name not in index.messages:
            continue
        reachable[message_name] = set()
        message = index.messages[message_name]
        for field in message.field:
            meta = field_option(field)
            if meta is not None and meta.decoder_only:
                continue
            target = index.message_of_field(field)
            if target is None:
                continue
            reachable[message_name].add(field.name)
            queue.append(target)
        for nested in message.nested_type:
            queue.append(f"{message_name}.{nested.name}")
    return reachable


def bit_positions(bit_octet: int, bit_msb: int, bit_width: int) -> list[tuple[int, int]]:
    """Return every ``(octet, bit)`` coordinate a bit range occupies.

    Coordinate semantics (the TS 24.007 field mapping that every existing field
    and fixed region in this schema already uses):

    * ``bit_octet`` is the 1-based octet in which the range starts;
    * ``bit_msb`` is the 1-based bit number of the range's most significant bit
      inside that first octet (1 = least significant bit of the octet, 8 = most
      significant bit); an absent ``bit_msb`` means bit 8;
    * ``bit_width`` bits are consumed from that most significant bit towards bit
      1 of the first octet and, when the range is wider than the bits left in
      the first octet, from bit 8 towards bit 1 of every following octet.

    This is the mapping the existing 20-bit IPv6 flow label, 12-bit VLAN VID,
    11-bit packet filter count, 16-bit length/value and 24/32/48/128-bit
    address fields rely on. Using it for both modelled fields and fixed bit
    regions is what makes a multi-octet field overlap a fixed region in its
    second or later octet detectable; mapping a field to a single octet would
    silently miss that.
    """
    msb = bit_msb or 8
    start = (bit_octet - 1) * 8 + (8 - msb)
    return [
        ((index // 8) + 1, 8 - (index % 8))
        for index in range(start, start + bit_width)
    ]


def fixed_region_errors(
    index: SchemaIndex, message_name: str, message: descriptor_pb2.DescriptorProto, errors: Errors
) -> None:
    """Validate the message-level fixed bit regions and their overlap rules.

    Two distinct structural errors are enforced:

    * two fixed regions may not claim the same bit;
    * a modelled field may not claim a bit that a fixed region declares as
      spare/reserved/extension bits.

    Both checks use :func:`bit_positions`, so a multi-octet field is compared
    over every octet it actually occupies rather than only its starting octet.
    """
    wire_meta = wire_option(message)
    if wire_meta is None:
        return
    occupied: dict[tuple[int, int], str] = {}
    for ordinal, region in enumerate(wire_meta.fixed_bit_regions):
        label = f"{message_name}: fixed bit region #{ordinal + 1}"
        valid = True
        if region.bit_octet < 1:
            fail(errors, f"{label}: bit_octet must be 1-based and positive")
            valid = False
        if region.bit_width == 0:
            fail(errors, f"{label}: region has zero width")
            valid = False
        if region.bit_width > 8:
            fail(errors, f"{label}: bit_width {region.bit_width} exceeds one octet")
            valid = False
        if not 1 <= region.bit_msb <= 8:
            fail(errors, f"{label}: bit_msb {region.bit_msb} is outside 1..8")
            valid = False
        if region.bit_width and region.bit_msb and region.bit_width > region.bit_msb:
            fail(
                errors,
                f"{label}: bit_width {region.bit_width} from bit_msb {region.bit_msb} "
                "extends below bit 1 of the octet",
            )
            valid = False
        if region.bit_width and region.value >= (1 << region.bit_width):
            fail(
                errors,
                f"{label}: value {region.value} cannot be expressed in "
                f"{region.bit_width} bits",
            )
            valid = False
        if (
            wire_meta.HasField("value_octets")
            and region.bit_octet > wire_meta.value_octets
        ):
            fail(
                errors,
                f"{label}: bit_octet {region.bit_octet} is outside the declared "
                f"value_octets {wire_meta.value_octets}",
            )
            valid = False
        if not valid:
            continue
        for key in bit_positions(region.bit_octet, region.bit_msb, region.bit_width):
            if key in occupied:
                fail(
                    errors,
                    f"{message_name}: overlapping fixed bit regions at octet "
                    f"{key[0]} bit {key[1]}",
                )
            occupied.setdefault(key, label)
    for field in message.field:
        meta = field_option(field)
        if meta is None or not meta.HasField("bit_octet"):
            # A field may declare bit_width without bit_octet when its position
            # is given by encoding_order/placement rather than octet/bit
            # coordinates (for example the RTP MMII entry fields). Only partial
            # coordinates (bit_octet without a width) are inconsistent.
            continue
        if not meta.HasField("bit_width") or meta.bit_width == 0:
            fail(
                errors,
                f"{message_name}.{field.name}: bit_octet without a positive bit_width",
            )
            continue
        valid = True
        if meta.bit_octet < 1:
            fail(
                errors,
                f"{message_name}.{field.name}: bit_octet must be 1-based and positive",
            )
            valid = False
        if meta.HasField("bit_msb") and not 1 <= meta.bit_msb <= 8:
            fail(
                errors,
                f"{message_name}.{field.name}: bit_msb {meta.bit_msb} is outside 1..8",
            )
            valid = False
        if not valid:
            continue
        if meta.variable_position:
            # bit_octet is relative to the start of this field's own trailer
            # segment, not to the message value part, so it cannot be compared
            # with the message-level fixed bit regions.
            continue
        for key in bit_positions(meta.bit_octet, meta.bit_msb, meta.bit_width):
            if key in occupied:
                fail(
                    errors,
                    f"{message_name}.{field.name}: modelled bit overlaps a fixed region "
                    f"at octet {key[0]} bit {key[1]}",
                )
                break


def check_message_graph(registry: Registry, index: SchemaIndex, errors: Errors) -> None:
    for message_name, message in index.messages.items():
        fixed_region_errors(index, message_name, message, errors)
        message_meta = message_option(message)
        if message_meta is not None and message_meta.schema_version != registry.meta.schema_version:
            fail(
                errors,
                f"{message_name}: schema_version {message_meta.schema_version!r} "
                f"differs from the schema file version {registry.meta.schema_version!r}",
            )
        for field in message.field:
            meta = field_option(field)
            if meta is None:
                continue
            presence = options.NasIePresence.Name(meta.presence)
            if presence == "NAS_IE_PRESENCE_CONDITIONAL" and not meta.condition_rule_id:
                fail(
                    errors,
                    f"{message_name}.{field.name}: conditional presence without condition_rule_id",
                )
            if meta.value_source == "derived":
                if not (
                    meta.count_rule_id
                    or meta.length_derivation_rule_id
                    or meta.length_width_rule_id
                ):
                    fail(
                        errors,
                        f"{message_name}.{field.name}: derived value without a derivation rule",
                    )
            if field.HasField("oneof_index"):
                oneof_name = message.oneof_decl[field.oneof_index].name
                if oneof_name.startswith("_"):
                    continue
                if meta.discriminator_source_kind == options.NAS_DISCRIMINATOR_SOURCE_KIND_UNSPECIFIED:
                    fail(
                        errors,
                        f"{message_name}.{field.name}: oneof member without discriminator source",
                    )
                if meta.discriminator_source_kind in {
                    options.NAS_DISCRIMINATOR_SOURCE_KIND_SIBLING_FIELD,
                    options.NAS_DISCRIMINATOR_SOURCE_KIND_EMBEDDED_IEI,
                }:
                    if not meta.discriminator_source_field:
                        fail(errors, f"{message_name}.{field.name}: missing source field")
                    elif index.field(message_name, meta.discriminator_source_field) is None:
                        fail(
                            errors,
                            f"{message_name}.{field.name}: source field "
                            f"{meta.discriminator_source_field} does not exist",
                        )
                if meta.discriminator_source_kind == options.NAS_DISCRIMINATOR_SOURCE_KIND_ANCESTOR_FIELD:
                    if not (meta.discriminator_source_field and meta.discriminator_source_message):
                        fail(errors, f"{message_name}.{field.name}: incomplete ancestor source")
                    elif index.field(
                        meta.discriminator_source_message, meta.discriminator_source_field
                    ) is None:
                        fail(errors, f"{message_name}.{field.name}: ancestor source does not exist")


def ie_occurrence_errors(index: SchemaIndex, message_name: str, errors: Errors) -> None:
    message = index.messages[message_name]
    message_meta = message_option(message)
    if message_meta is None:
        fail(errors, f"{message_name}: NAS message without (nas_message) metadata")
        return
    if message_meta.message_type_code == 0:
        fail(errors, f"{message_name}: message_type_code is unset")
    if message_meta.extended_protocol_discriminator == 0:
        fail(errors, f"{message_name}: extended_protocol_discriminator is unset")
    if not message_meta.direction:
        fail(errors, f"{message_name}: direction is unset")
    ie_count = 0
    header_count = 0
    for field in message.field:
        meta = field_option(field)
        if meta is None:
            continue
        if meta.decoder_only:
            if meta.format == options.NAS_IE_FORMAT_UNSPECIFIED and field.label == (
                descriptor_pb2.FieldDescriptorProto.LABEL_OPTIONAL
            ):
                pass
            continue
        if meta.HasField("iei"):
            ie_count += 1
            if not meta.iei_width_bits:
                fail(errors, f"{message_name}.{field.name}: IEI without iei_width_bits")
            if meta.format == options.NAS_IE_FORMAT_UNSPECIFIED:
                fail(errors, f"{message_name}.{field.name}: IEI without format")
            if meta.category == options.NAS_IE_CATEGORY_UNSPECIFIED:
                fail(errors, f"{message_name}.{field.name}: IEI without category")
            if meta.presence == options.NAS_IE_PRESENCE_UNSPECIFIED:
                fail(errors, f"{message_name}.{field.name}: IEI without presence")
            if not meta.encoding_order:
                fail(errors, f"{message_name}.{field.name}: IEI without encoding_order")
            if meta.format in {
                options.NAS_IE_FORMAT_LV,
                options.NAS_IE_FORMAT_TLV,
                options.NAS_IE_FORMAT_LV_E,
                options.NAS_IE_FORMAT_TLV_E,
            } and meta.length_indicator == options.NAS_LENGTH_INDICATOR_NONE:
                fail(errors, f"{message_name}.{field.name}: length format without length_indicator")
            if not (
                (meta.HasField("value_min_octets") and meta.HasField("value_max_octets"))
                or meta.value_bits
            ):
                fail(errors, f"{message_name}.{field.name}: IE without value bounds")
        else:
            if not meta.encoding_order or meta.encoding_order > 4:
                continue
            header_count += 1
            if meta.format != options.NAS_IE_FORMAT_V:
                fail(errors, f"{message_name}.{field.name}: header field format must be V")
            if meta.presence != options.NAS_IE_PRESENCE_MANDATORY:
                fail(errors, f"{message_name}.{field.name}: header field must be mandatory")
            if not meta.encoding_order:
                fail(errors, f"{message_name}.{field.name}: header field without encoding_order")
    expected = message_meta.mandatory_ie_count + message_meta.optional_ie_count
    if ie_count + header_count != expected:
        fail(
            errors,
            f"{message_name}: {header_count} header fields and {ie_count} IEI fields but "
            f"metadata counts {expected}",
        )


def collect_message_rule_references(
    index: SchemaIndex, message_name: str
) -> list[tuple[str, str, str]]:
    """Return (rule_id, option_name, field_path) for every rule reference."""
    references: list[tuple[str, str, str]] = []
    message = index.messages[message_name]
    ie_meta = ie_option(message)
    if ie_meta is not None and ie_meta.value_layout_rule_id:
        references.append((ie_meta.value_layout_rule_id, "value_layout_rule_id", message_name))
    wire_meta = wire_option(message)
    if wire_meta is not None and wire_meta.layout_rule_id:
        references.append((wire_meta.layout_rule_id, "layout_rule_id", message_name))
    for field in message.field:
        meta = field_option(field)
        if meta is None or meta.decoder_only:
            continue
        for option_name, _kind in FIELD_RULE_OPTIONS:
            rule_id = getattr(meta, option_name)
            if rule_id:
                references.append(
                    (rule_id, option_name, f"{message_name}.{field.name}")
                )
        for alternate in meta.alternate_iei:
            if alternate.condition_rule_id:
                references.append(
                    (
                        alternate.condition_rule_id,
                        "alternate_iei.condition_rule_id",
                        f"{message_name}.{field.name}",
                    )
                )
    return references


def rule_dependencies(rule) -> set[str]:  # noqa: ANN001
    """Rule ids referenced from another rule's structured payload."""
    dependencies: set[str] = set()

    def add(rule_id: str) -> None:
        if rule_id:
            dependencies.add(rule_id)

    if rule.HasField("element_layout"):
        def walk_steps(steps) -> None:  # noqa: ANN001
            for step in steps:
                add(step.length_derivation_rule_id)
                add(step.element_layout_rule_id)
                add(step.count_rule_id)
                add(step.condition_rule_id)
                add(step.delegation_rule_id)
                walk_steps(step.steps)

        walk_steps(rule.element_layout.steps)
    if rule.HasField("length_derivation"):
        add(rule.length_derivation.length_width_rule_id)
    return dependencies


def expand_rule_closure(registry: Registry, rule_ids: set[str]) -> set[str]:
    expanded = set(rule_ids)
    queue = list(rule_ids)
    while queue:
        rule_id = queue.pop()
        rule = registry.get(rule_id)
        if rule is None:
            continue
        for dependency in rule_dependencies(rule):
            if dependency not in expanded:
                expanded.add(dependency)
                queue.append(dependency)
    return expanded


def forward_compatibility_rule_ids(registry: Registry, index: SchemaIndex) -> set[str]:
    """Rules reachable only through Unknown* forward-compatibility structures."""
    reachable = walk_reachable_messages(index, MESSAGE_NAME)
    referenced: dict[str, set[str]] = {}
    for message_name in sorted(reachable):
        for rule_id, _option_name, field_path in collect_message_rule_references(
            index, message_name
        ):
            referenced.setdefault(rule_id, set()).add(field_path)
    unknown_messages = {
        name for name in reachable if name.rsplit(".", 1)[-1].startswith("Unknown")
    }
    forward_compatibility: set[str] = set()
    for message_name in unknown_messages:
        for rule_id, _option_name, _field_path in collect_message_rule_references(
            index, message_name
        ):
            forward_compatibility.add(rule_id)
    for rule_id in list(forward_compatibility):
        paths = referenced.get(rule_id, set())
        if any(
            not any(path.startswith(name + ".") or path == name for name in unknown_messages)
            for path in paths
        ):
            forward_compatibility.discard(rule_id)
    return forward_compatibility


def readiness_dependencies(registry: Registry, rule) -> set[str]:  # noqa: ANN001
    """Rule ids a rule needs in order to be executable.

    This is the declared payload references plus the element-layout rules of
    ``ONE_OF_VARIANT`` oneof members: a layout that can emit an executable
    variant must know every variant's framing rule.
    """
    dependencies = rule_dependencies(rule)
    if not rule.HasField("element_layout"):
        return dependencies
    element_message = rule.element_layout.element_message
    for step in iter_layout_steps(rule.element_layout.steps):
        if options.NasLayoutStepKind.Name(step.kind) != "NAS_LAYOUT_STEP_KIND_ONE_OF_VARIANT":
            continue
        if step.element_layout_rule_id:
            dependencies.add(step.element_layout_rule_id)
        if registry.index.oneof(element_message, step.field) is None:
            continue
        for member in registry.index.oneof_members(element_message, step.field):
            member_message = registry.index.message_of_field(member)
            if not member_message:
                continue
            member_proto = registry.index.messages.get(member_message)
            if member_proto is None:
                continue
            member_wire = wire_option(member_proto)
            if member_wire is not None and member_wire.layout_rule_id:
                dependencies.add(member_wire.layout_rule_id)
    return dependencies


def check_readiness_consistency(registry: Registry, index: SchemaIndex, errors: Errors) -> None:
    """Enforce the readiness contract across rule dependencies.

    An executable rule may not silently depend on an INCOMPLETE rule. The only
    exception is the explicit forward-compatibility collection, whose Unknown*
    members are already fail-closed by their own readiness.
    """
    forward_compatibility = forward_compatibility_rule_ids(registry, index)
    for rule in registry.rules.values():
        readiness = options.NasRuleReadiness.Name(rule.readiness)
        if readiness not in EXECUTABLE_READINESS:
            continue
        for dependency_id in sorted(readiness_dependencies(registry, rule)):
            dependency = registry.get(dependency_id)
            if dependency is None:
                continue
            dependency_readiness = options.NasRuleReadiness.Name(
                dependency.readiness
            )
            if dependency_readiness not in NON_EXECUTABLE_DEPENDENCY_READINESS:
                continue
            if dependency_id in forward_compatibility:
                continue
            dependency_label = dependency_readiness.removeprefix("NAS_RULE_READINESS_")
            fail(
                errors,
                f"{rule.id}: {readiness} rule depends on {dependency_label} rule "
                f"{dependency_id}",
            )


def build_coverage(registry: Registry, index: SchemaIndex) -> dict:
    reachable = walk_reachable_messages(index, MESSAGE_NAME)
    referenced: dict[str, dict] = {}
    for message_name in sorted(reachable):
        for rule_id, option_name, field_path in collect_message_rule_references(
            index, message_name
        ):
            entry = referenced.setdefault(
                rule_id, {"id": rule_id, "referenced_by": []}
            )
            entry["referenced_by"].append({"field": field_path, "option": option_name})
    direct_rule_ids = set(referenced)
    for rule_id in sorted(expand_rule_closure(registry, direct_rule_ids) - direct_rule_ids):
        entry = referenced.setdefault(
            rule_id,
            {
                "id": rule_id,
                "referenced_by": [
                    {"rule": parent}
                    for parent in sorted(direct_rule_ids)
                    if rule_id in rule_dependencies(registry.rules[parent])
                ],
            },
        )
    forward_compatibility = forward_compatibility_rule_ids(registry, index)

    schema_version = registry.meta.schema_version
    known_incomplete = []
    for rule_id, entry in sorted(referenced.items()):
        rule = registry.rules[rule_id]
        readiness = options.NasRuleReadiness.Name(rule.readiness)
        entry["kind"] = options.NasRuleKind.Name(rule.kind)
        entry["readiness"] = readiness
        entry["forward_compatibility"] = rule_id in forward_compatibility
        if readiness == "NAS_RULE_READINESS_INCOMPLETE" and rule_id not in forward_compatibility:
            known_incomplete.append(
                {
                    "id": rule_id,
                    "kind": entry["kind"],
                    "readiness_note": rule.readiness_note,
                    "referenced_by": entry["referenced_by"],
                }
            )

    complete = not known_incomplete
    readiness_counts: dict[str, int] = {}
    for entry in referenced.values():
        readiness_counts[entry["readiness"]] = (
            readiness_counts.get(entry["readiness"], 0) + 1
        )

    root_message = index.messages[MESSAGE_NAME]
    message_meta = message_option(root_message)
    ie_rows = []
    for field in root_message.field:
        meta = field_option(field)
        if meta is None or not meta.HasField("iei"):
            continue
        message_type = index.message_of_field(field)
        rules: set[str] = set()
        if message_type:
            for reachable_message in walk_reachable_messages(index, message_type):
                for rule_id, _option_name, _path in collect_message_rule_references(
                    index, reachable_message
                ):
                    rules.add(rule_id)
        rules = expand_rule_closure(registry, rules)
        non_forward_rules = rules - forward_compatibility
        ie_readiness = sorted(
            {
                options.NasRuleReadiness.Name(registry.rules[rule_id].readiness)
                for rule_id in non_forward_rules
            }
        )
        if "NAS_RULE_READINESS_INCOMPLETE" in ie_readiness:
            status = "incomplete"
        elif "NAS_RULE_READINESS_EXECUTABLE_WITH_CONTEXT" in ie_readiness:
            status = "executable-with-context"
        elif "NAS_RULE_READINESS_DELEGATED" in ie_readiness:
            status = "executable-framing-delegated-payload"
        else:
            status = "executable"
        ie_rows.append(
            {
                "encoding_order": meta.encoding_order,
                "field": field.name,
                "iei": meta.iei,
                "format": options.NasIeFormat.Name(meta.format),
                "condition_rule_id": meta.condition_rule_id or None,
                "rules": sorted(rules),
                "status": status,
            }
        )

    coverage = {
        "coverage_version": 1,
        "schema_version": schema_version,
        "descriptor_sha256": sha256_file(DESCRIPTOR),
        "message": message_meta.name,
        "message_type_code": message_meta.message_type_code,
        "direction": message_meta.direction,
        "rules_registry_version": registry.meta.rules_registry_version,
        "summary": {
            "rules_total": len(registry.rules),
            "rules_referenced_by_0xc9": len(referenced),
            "readiness": readiness_counts,
            "known_wire_metadata_complete": complete,
            "known_incomplete_rules": [item["id"] for item in known_incomplete],
            "forward_compatibility_rules": sorted(forward_compatibility),
        },
        "known_incomplete_rules": known_incomplete,
        "ie_coverage": ie_rows,
        "rules": [referenced[rule_id] for rule_id in sorted(referenced)],
    }
    return coverage


def coverage_bytes(coverage: dict) -> str:
    return json.dumps(coverage, ensure_ascii=False, indent=2, sort_keys=True) + "\n"


def check_rule_dependency_references(registry: Registry, errors: Errors) -> None:
    expected_kind = {
        "length_derivation_rule_id": "NAS_RULE_KIND_LENGTH_DERIVATION",
        "element_layout_rule_id": "NAS_RULE_KIND_ELEMENT_LAYOUT",
        "count_rule_id": "NAS_RULE_KIND_COUNT",
        "condition_rule_id": "NAS_RULE_KIND_CONDITIONAL",
        "delegation_rule_id": "NAS_RULE_KIND_DELEGATED_STRUCTURE",
    }

    def check_step(rule_id: str, step) -> None:  # noqa: ANN001
        for attribute, kind in expected_kind.items():
            dependency_id = getattr(step, attribute)
            if not dependency_id:
                continue
            dependency = registry.get(dependency_id)
            if dependency is None:
                fail(errors, f"{rule_id}: {attribute} {dependency_id} is not registered")
            elif options.NasRuleKind.Name(dependency.kind) != kind:
                fail(
                    errors,
                    f"{rule_id}: {attribute} {dependency_id} has kind "
                    f"{options.NasRuleKind.Name(dependency.kind)}, expected {kind}",
                )
        for nested in step.steps:
            check_step(rule_id, nested)

    for rule in registry.rules.values():
        if rule.HasField("element_layout"):
            for step in rule.element_layout.steps:
                check_step(rule.id, step)
        if rule.HasField("length_derivation"):
            width_rule_id = rule.length_derivation.length_width_rule_id
            if width_rule_id:
                width_rule = registry.get(width_rule_id)
                if width_rule is None:
                    fail(
                        errors,
                        f"{rule.id}: length_width_rule_id {width_rule_id} is not registered",
                    )
                elif options.NasRuleKind.Name(width_rule.kind) != "NAS_RULE_KIND_LENGTH_WIDTH":
                    fail(errors, f"{rule.id}: length_width_rule_id {width_rule_id} kind mismatch")


def check_identity(registry: Registry, errors: Errors) -> None:
    if not IDENTITY.is_file():
        fail(errors, f"missing descriptor identity file {IDENTITY}")
        return
    identity = json.loads(IDENTITY.read_text(encoding="utf-8"))
    if identity.get("descriptor_sha256") != sha256_file(DESCRIPTOR):
        fail(errors, "descriptor identity sha256 does not match the descriptor set")
    if identity.get("descriptor_bytes") != DESCRIPTOR.stat().st_size:
        fail(errors, "descriptor identity byte count does not match the descriptor set")
    schema = identity.get("schema", {})
    if schema.get("schema_version") not in SUPPORTED_SCHEMA_VERSIONS:
        fail(errors, "descriptor identity schema_version is not supported")
    if schema.get("rules_registry_version") != registry.meta.rules_registry_version:
        fail(errors, "descriptor identity registry version disagrees with the registry")
    if schema.get("rule_count") != len(registry.rules):
        fail(errors, "descriptor identity rule count disagrees with the registry")
    for proto_name, digest in identity.get("schema_file_sha256", {}).items():
        if sha256_text_file(PACKAGE / proto_name) != digest:
            fail(errors, f"descriptor identity sha256 for {proto_name} is stale")


def validate(descriptor_set: descriptor_pb2.FileDescriptorSet) -> tuple[Registry, dict]:
    index = SchemaIndex(descriptor_set)
    file_proto = next(
        (item for item in descriptor_set.file if item.name == RULE_REGISTRY_PROTO), None
    )
    if file_proto is None:
        raise ValidationError(f"{RULE_REGISTRY_PROTO} is missing from the descriptor set")
    meta = file_proto.options.Extensions[options.nas_file]
    if meta.schema_version not in SUPPORTED_SCHEMA_VERSIONS:
        raise ValidationError(
            f"unsupported schema version {meta.schema_version!r}; supported: "
            f"{sorted(SUPPORTED_SCHEMA_VERSIONS)}"
        )
    if meta.rules_registry_version not in SUPPORTED_REGISTRY_VERSIONS:
        raise ValidationError(
            f"unsupported rules registry version {meta.rules_registry_version!r}; "
            f"supported: {sorted(SUPPORTED_REGISTRY_VERSIONS)}"
        )
    registry = Registry(meta, index)
    errors = Errors()
    try:
        check_identity(registry, errors)
        check_rule_payloads(registry, errors)
        check_condition_rules(registry, errors)
        check_layout_rules(registry, errors)
        check_count_rules(registry, errors)
        check_length_derivation_rules(registry, errors)
        check_placement_rules(registry, errors)
        check_consistency_rules(registry, errors)
        check_delegated_rules(registry, errors)
        check_rule_references(registry, index, errors)
        check_rule_dependency_references(registry, errors)
        check_condition_bindings_are_targeted(registry, errors)
        check_readiness_consistency(registry, index, errors)
        check_spec_conflicts(registry, index, errors)
        check_iei_and_encoding_order(registry, errors)
        check_message_graph(registry, index, errors)
        ie_occurrence_errors(index, MESSAGE_NAME, errors)
    except ValueError as exc:
        raise ValidationError(f"unsupported enum value in rule metadata: {exc}") from exc
    errors.raise_if_any()
    coverage = build_coverage(registry, index)
    return registry, coverage


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument(
        "--check-coverage",
        action="store_true",
        help="verify that evidence/rule-coverage-0xc9.json is up to date",
    )
    group.add_argument(
        "--write-coverage",
        action="store_true",
        help="write evidence/rule-coverage-0xc9.json",
    )
    args = parser.parse_args(argv)

    descriptor_set = load_descriptor_set()
    try:
        _registry, coverage = validate(descriptor_set)
    except ValidationError as exc:
        print(str(exc))
        return 1

    rendered = coverage_bytes(coverage)
    if args.write_coverage:
        COVERAGE.write_text(rendered, encoding="utf-8", newline="\n")
        print(f"wrote {COVERAGE.relative_to(ROOT)}")
        return 0
    if args.check_coverage:
        if not COVERAGE.is_file() or COVERAGE.read_text(encoding="utf-8") != rendered:
            print(
                f"DRIFT: {COVERAGE.relative_to(ROOT)} does not match the descriptor "
                "registry. Run scripts/validate_nas_rules.py --write-coverage."
            )
            return 1

    summary = coverage["summary"]
    print(
        "OK: rule metadata is internally consistent; "
        f"{summary['rules_referenced_by_0xc9']}/{summary['rules_total']} rules are "
        "reachable from 0xC9."
    )
    if summary["known_incomplete_rules"]:
        print(
            "KNOWN INCOMPLETE RULES: "
            + ", ".join(summary["known_incomplete_rules"])
        )
    print(
        "0xC9 known wire metadata complete: "
        + ("YES" if summary["known_wire_metadata_complete"] else "NO")
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
