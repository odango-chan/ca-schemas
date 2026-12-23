#!/usr/bin/env python3
"""Regenerate (or verify) the CA NAS ProtoBuf artifacts and rule registry.

Uses the official protoc compiler. The pinned toolchain for this schema
validation is recorded in evidence/toolchain.json:

  * protoc 37.0 (official release binary)
  * Python protobuf runtime 7.37.0

Usage:
    python scripts/generate_nas_proto.py [--protoc PATH] [--check]

--protoc may also be supplied through the NAS_PROTOC environment variable. The
script never silently downloads or installs a compiler; a missing compiler or a
compiler whose version differs from the pin is a hard error so that generated
artifacts cannot drift from the declared toolchain.

The script writes (or with --check verifies) four kinds of artifact:

  * generated/python/*_pb2.py and *_pb2.pyi;
  * evidence/nas_schema.descriptor.pb (FileDescriptorSet with imports);
  * conditional-rules.json, the deterministic projection of the rule registry
    embedded in the (nascodec.v1.nas_file).rules option of nas_rules.proto (the public
    options contract nascodec/v1/nas_options.proto is vendored at repo-root
    contracts/ and imported, not duplicated). The registry
    is authoritative and is carried inside the descriptor set; the JSON file is
    a reviewed, byte-checked mirror for humans and tooling, not an independent
    source;
  * evidence/nas_schema.descriptor.identity.json, the descriptor identity
    record: schema version, specification, schema identities, rule registry
    version, generator identity and the SHA-256 of the canonical descriptor
    artifact. The digest lives in the side-car file, never inside the
    descriptor, so there is no self-referential digest.

--check regenerates into a temporary directory and byte-compares every
generated file, the descriptor set, conditional-rules.json and the identity
record with the committed artifacts; it exits non-zero on drift instead of
writing. Repository CI installs the pinned protoc and runs this check, so the
drift gate is not a maintainer-local convention.
"""

from __future__ import annotations

import argparse
import filecmp
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from google.protobuf import descriptor_pb2

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "packages/ca/protocol/nas/v1"
TOOLCHAIN = PACKAGE / "evidence/toolchain.json"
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
# Public custom-options contract, vendored byte-for-byte from the pinned
# nas-codec commit (see evidence/toolchain.json public_contracts). It is
# compiled with the schema so that the descriptor set is self-contained and the
# generated Python for the options module is reproducible.
CONTRACT_ROOT = ROOT / "contracts"
CONTRACT_PROTO = "nascodec/v1/nas_options.proto"
GENERATED_FILES = [
    *(f"{proto.removesuffix('.proto')}_pb2.py" for proto in PROTO_FILES),
    *(f"{proto.removesuffix('.proto')}_pb2.pyi" for proto in PROTO_FILES),
    "nascodec/v1/nas_options_pb2.py",
    "nascodec/v1/nas_options_pb2.pyi",
]
DESCRIPTOR = "nas_schema.descriptor.pb"
IDENTITY = "nas_schema.descriptor.identity.json"
RULE_REGISTRY_JSON = "conditional-rules.json"
RULE_REGISTRY_PROTO = "nas_rules.proto"

KIND_TO_JSON = {
    "NAS_RULE_KIND_CONDITIONAL": "conditional",
    "NAS_RULE_KIND_ELEMENT_LAYOUT": "element-layout",
    "NAS_RULE_KIND_PLACEMENT": "placement",
    "NAS_RULE_KIND_LENGTH_WIDTH": "length-width",
    "NAS_RULE_KIND_ALTERNATE_IEI": "alternate-iei",
    "NAS_RULE_KIND_COUNT": "count",
    "NAS_RULE_KIND_LENGTH_DERIVATION": "length-derivation",
    "NAS_RULE_KIND_CONSISTENCY": "consistency",
    "NAS_RULE_KIND_DELEGATED_STRUCTURE": "delegated-structure",
}
READINESS_TO_JSON = {
    "NAS_RULE_READINESS_UNSPECIFIED": "unspecified",
    "NAS_RULE_READINESS_EXECUTABLE": "executable",
    "NAS_RULE_READINESS_EXECUTABLE_WITH_CONTEXT": "executable-with-context",
    "NAS_RULE_READINESS_SEMANTIC_ONLY": "semantic-only",
    "NAS_RULE_READINESS_DELEGATED": "delegated",
    "NAS_RULE_READINESS_INCOMPLETE": "incomplete",
}
WIDTH_TO_JSON = {
    "NAS_LENGTH_INDICATOR_NONE": "none",
    "NAS_LENGTH_INDICATOR_ONE_OCTET": "one-octet",
    "NAS_LENGTH_INDICATOR_TWO_OCTETS": "two-octets",
}
DIRECTION_TO_JSON = {
    "NAS_MESSAGE_DIRECTION_UNSPECIFIED": "unspecified",
    "NAS_MESSAGE_DIRECTION_MS_TO_NETWORK": "ms-to-network",
    "NAS_MESSAGE_DIRECTION_NETWORK_TO_MS": "network-to-ms",
}
CONDITION_SCOPE_TO_JSON = {
    "NAS_CONDITION_SCOPE_UNSPECIFIED": "unspecified",
    "NAS_CONDITION_SCOPE_ENCODE": "encode",
    "NAS_CONDITION_SCOPE_DECODE": "decode",
    "NAS_CONDITION_SCOPE_BOTH": "both",
}
CONDITION_PRESENCE_RELATION_TO_JSON = {
    "NAS_CONDITION_PRESENCE_RELATION_UNSPECIFIED": "unspecified",
    "NAS_CONDITION_PRESENCE_RELATION_NECESSARY_ONLY": "necessary-only",
    "NAS_CONDITION_PRESENCE_RELATION_SUFFICIENT_ONLY": "sufficient-only",
    "NAS_CONDITION_PRESENCE_RELATION_BICONDITIONAL": "biconditional",
    "NAS_CONDITION_PRESENCE_RELATION_ADVISORY": "advisory",
}
OPERAND_KIND_TO_JSON = {
    "NAS_CONDITION_OPERAND_KIND_UNSPECIFIED": "unspecified",
    "NAS_CONDITION_OPERAND_KIND_CONTEXT_FLAG": "context-flag",
    "NAS_CONDITION_OPERAND_KIND_FIELD_VALUE": "field-value",
    "NAS_CONDITION_OPERAND_KIND_FIELD_PRESENCE": "field-presence",
    "NAS_CONDITION_OPERAND_KIND_MESSAGE_DIRECTION": "message-direction",
    "NAS_CONDITION_OPERAND_KIND_SEQUENCE_PREDECESSOR": "sequence-predecessor",
    "NAS_CONDITION_OPERAND_KIND_SEQUENCE_SUCCESSOR": "sequence-successor",
}
OPERATOR_TO_JSON = {
    "NAS_CONDITION_OPERATOR_UNSPECIFIED": "unspecified",
    "NAS_CONDITION_OPERATOR_IS_TRUE": "is-true",
    "NAS_CONDITION_OPERATOR_IS_FALSE": "is-false",
    "NAS_CONDITION_OPERATOR_EQUALS": "equals",
    "NAS_CONDITION_OPERATOR_NOT_EQUALS": "not-equals",
    "NAS_CONDITION_OPERATOR_IN": "in",
    "NAS_CONDITION_OPERATOR_NOT_IN": "not-in",
    "NAS_CONDITION_OPERATOR_PRESENT": "present",
    "NAS_CONDITION_OPERATOR_ABSENT": "absent",
}
LAYOUT_STEP_KIND_TO_JSON = {
    "NAS_LAYOUT_STEP_KIND_UNSPECIFIED": "unspecified",
    "NAS_LAYOUT_STEP_KIND_FIXED_OCTETS": "fixed-octets",
    "NAS_LAYOUT_STEP_KIND_FIELD": "field",
    "NAS_LAYOUT_STEP_KIND_LENGTH_FIELD": "length-field",
    "NAS_LAYOUT_STEP_KIND_DISCRIMINATOR_OCTET": "discriminator-octet",
    "NAS_LAYOUT_STEP_KIND_ONE_OF_VARIANT": "one-of-variant",
    "NAS_LAYOUT_STEP_KIND_REPEATED_ELEMENT": "repeated-element",
    "NAS_LAYOUT_STEP_KIND_CONDITIONAL_BLOCK": "conditional-block",
    "NAS_LAYOUT_STEP_KIND_END": "end",
    "NAS_LAYOUT_STEP_KIND_DELEGATED_PAYLOAD": "delegated-payload",
}
TERMINATION_TO_JSON = {
    "NAS_LAYOUT_TERMINATION_UNSPECIFIED": "unspecified",
    "NAS_LAYOUT_TERMINATION_CONTAINER_END": "container-end",
    "NAS_LAYOUT_TERMINATION_ELEMENT_COUNT": "element-count",
    "NAS_LAYOUT_TERMINATION_NEXT_MARKER": "next-marker",
}
PLACEMENT_KIND_TO_JSON = {
    "NAS_PLACEMENT_KIND_UNSPECIFIED": "unspecified",
    "NAS_PLACEMENT_KIND_TRAILER_AFTER_BLOCK": "trailer-after-block",
    "NAS_PLACEMENT_KIND_ABSOLUTE_OFFSET": "absolute-offset",
}
COUNT_SOURCE_TO_JSON = {
    "NAS_COUNT_SOURCE_UNSPECIFIED": "unspecified",
    "NAS_COUNT_SOURCE_CONSTANT": "constant",
    "NAS_COUNT_SOURCE_ENCODED_ELEMENT_COUNT": "encoded-element-count",
}
LENGTH_MEASURE_TO_JSON = {
    "NAS_LENGTH_MEASURE_UNSPECIFIED": "unspecified",
    "NAS_LENGTH_MEASURE_FOLLOWING_OCTETS_IN_ELEMENT": "following-octets-in-element",
    "NAS_LENGTH_MEASURE_NAMED_FIELD_OCTETS": "named-field-octets",
    "NAS_LENGTH_MEASURE_CONSTANT_OCTETS": "constant-octets",
}
CONSISTENCY_KIND_TO_JSON = {
    "NAS_CONSISTENCY_KIND_UNSPECIFIED": "unspecified",
    "NAS_CONSISTENCY_KIND_SEQUENCE_PAIRING": "sequence-pairing",
    "NAS_CONSISTENCY_KIND_PRESENCE_PAIRING": "presence-pairing",
    "NAS_CONSISTENCY_KIND_MUTUAL_EXCLUSION": "mutual-exclusion",
}
DELEGATION_BOUNDARY_TO_JSON = {
    "NAS_DELEGATION_BOUNDARY_UNSPECIFIED": "unspecified",
    "NAS_DELEGATION_BOUNDARY_LENGTH_DELIMITED": "length-delimited",
    "NAS_DELEGATION_BOUNDARY_ENCLOSING_REMAINING": "enclosing-remaining",
    "NAS_DELEGATION_BOUNDARY_FIXED_OCTETS": "fixed-octets",
    "NAS_DELEGATION_BOUNDARY_VARIANT_OCTETS": "variant-octets",
}


class Projector:
    """Project the descriptor extension messages to deterministic JSON."""

    def __init__(self, pb2) -> None:  # noqa: ANN001 - generated module type
        self.pb2 = pb2

    def enum(self, enum_type, enum_name: str) -> str:  # noqa: ANN001
        maps = {
            self.pb2.NasRuleKind: KIND_TO_JSON,
            self.pb2.NasRuleReadiness: READINESS_TO_JSON,
            self.pb2.NasLengthIndicator: WIDTH_TO_JSON,
            self.pb2.NasMessageDirection: DIRECTION_TO_JSON,
            self.pb2.NasConditionScope: CONDITION_SCOPE_TO_JSON,
            self.pb2.NasConditionPresenceRelation: CONDITION_PRESENCE_RELATION_TO_JSON,
            self.pb2.NasConditionOperandKind: OPERAND_KIND_TO_JSON,
            self.pb2.NasConditionOperator: OPERATOR_TO_JSON,
            self.pb2.NasLayoutStepKind: LAYOUT_STEP_KIND_TO_JSON,
            self.pb2.NasLayoutTermination: TERMINATION_TO_JSON,
            self.pb2.NasPlacementKind: PLACEMENT_KIND_TO_JSON,
            self.pb2.NasCountSource: COUNT_SOURCE_TO_JSON,
            self.pb2.NasLengthMeasure: LENGTH_MEASURE_TO_JSON,
            self.pb2.NasConsistencyKind: CONSISTENCY_KIND_TO_JSON,
            self.pb2.NasDelegationBoundary: DELEGATION_BOUNDARY_TO_JSON,
        }
        return maps[enum_type][enum_name]

    def field_ref(self, ref) -> dict:  # noqa: ANN001
        entry = {"field": ref.field}
        if ref.message:
            entry["message"] = ref.message
        return entry

    def operand(self, operand) -> dict:  # noqa: ANN001
        entry: dict = {
            "kind": self.enum(self.pb2.NasConditionOperandKind, self.pb2.NasConditionOperandKind.Name(operand.kind)),
            "operator": self.enum(
                self.pb2.NasConditionOperator, self.pb2.NasConditionOperator.Name(operand.operator)
            ),
        }
        if operand.context_key:
            entry["context_key"] = operand.context_key
        if operand.HasField("field"):
            entry["field"] = self.field_ref(operand.field)
        if operand.integer_values:
            entry["integer_values"] = list(operand.integer_values)
        if operand.enum_values:
            entry["enum_values"] = list(operand.enum_values)
        if operand.directions:
            entry["directions"] = [
                DIRECTION_TO_JSON[self.pb2.NasMessageDirection.Name(direction)]
                for direction in operand.directions
            ]
        return entry

    def expression(self, expression) -> dict:  # noqa: ANN001
        node = expression.WhichOneof("node")
        if node == "operand":
            return {"operand": self.operand(expression.operand)}
        if node == "all_of":
            return {"all_of": [self.expression(item) for item in expression.all_of.operands]}
        if node == "any_of":
            return {"any_of": [self.expression(item) for item in expression.any_of.operands]}
        if node == "not":
            return {"not": self.expression(getattr(expression, "not"))}
        raise SystemExit(f"unknown condition expression node: {node!r}")

    def condition(self, payload) -> dict:  # noqa: ANN001
        entry: dict = {
            "bindings": [
                {
                    "field": self.field_ref(binding.field),
                    "scope": self.enum(
                        self.pb2.NasConditionScope, self.pb2.NasConditionScope.Name(binding.scope)
                    ),
                    "presence_relation": self.enum(
                        self.pb2.NasConditionPresenceRelation,
                        self.pb2.NasConditionPresenceRelation.Name(binding.presence_relation),
                    ),
                    "expression": self.expression(binding.expression),
                }
                for binding in payload.bindings
            ]
        }
        if payload.context_description:
            entry["context_description"] = payload.context_description
        return entry

    def layout_step(self, step) -> dict:  # noqa: ANN001
        entry: dict = {
            "id": step.id,
            "kind": self.enum(
                self.pb2.NasLayoutStepKind, self.pb2.NasLayoutStepKind.Name(step.kind)
            ),
        }
        if step.field:
            entry["field"] = step.field
        if step.octets:
            entry["octets"] = step.octets
        if step.length_width:
            entry["length_width"] = WIDTH_TO_JSON[
                self.pb2.NasLengthIndicator.Name(step.length_width)
            ]
        if step.length_derivation_rule_id:
            entry["length_derivation_rule_id"] = step.length_derivation_rule_id
        if step.element_layout_rule_id:
            entry["element_layout_rule_id"] = step.element_layout_rule_id
        if step.count_rule_id:
            entry["count_rule_id"] = step.count_rule_id
        if step.condition_rule_id:
            entry["condition_rule_id"] = step.condition_rule_id
        if step.termination:
            entry["termination"] = TERMINATION_TO_JSON[
                self.pb2.NasLayoutTermination.Name(step.termination)
            ]
        if step.terminator_values:
            entry["terminator_values"] = list(step.terminator_values)
        if step.terminator_width_octets:
            entry["terminator_width_octets"] = step.terminator_width_octets
        if step.length_from_field:
            entry["length_from_field"] = step.length_from_field
        if step.HasField("shares_discriminator_octet"):
            entry["shares_discriminator_octet"] = step.shares_discriminator_octet
        if step.delegation_rule_id:
            entry["delegation_rule_id"] = step.delegation_rule_id
        if step.steps:
            entry["steps"] = [self.layout_step(item) for item in step.steps]
        if step.notes:
            entry["notes"] = step.notes
        return entry

    def layout(self, payload) -> dict:  # noqa: ANN001
        return {
            "element_message": payload.element_message,
            "steps": [self.layout_step(step) for step in payload.steps],
        }

    def placement(self, payload) -> dict:  # noqa: ANN001
        return {
            "kind": PLACEMENT_KIND_TO_JSON[self.pb2.NasPlacementKind.Name(payload.kind)],
            "after_block": payload.after_block,
            "segments": [
                {
                    "segment": segment.segment,
                    "fields": [self.field_ref(field) for field in segment.fields],
                    "shares_octet_with_previous": segment.shares_octet_with_previous,
                }
                for segment in payload.segments
            ],
        }

    def count(self, payload) -> dict:  # noqa: ANN001
        entry: dict = {
            "count_field": self.field_ref(payload.count_field),
            "list_field": self.field_ref(payload.list_field),
            "default_source": COUNT_SOURCE_TO_JSON[
                self.pb2.NasCountSource.Name(payload.default_source)
            ],
        }
        if payload.default_constant:
            entry["default_constant"] = payload.default_constant
        if payload.HasField("discriminator_field"):
            entry["discriminator_field"] = self.field_ref(payload.discriminator_field)
        if payload.cases:
            entry["cases"] = []
            for case in payload.cases:
                case_entry: dict = {
                    "source": COUNT_SOURCE_TO_JSON[
                        self.pb2.NasCountSource.Name(case.source)
                    ],
                }
                if case.when_value:
                    case_entry["when_value"] = list(case.when_value)
                if case.when_enum_value:
                    case_entry["when_enum_value"] = list(case.when_enum_value)
                if case.constant:
                    case_entry["constant"] = case.constant
                if case.HasField("list_field"):
                    case_entry["list_field"] = self.field_ref(case.list_field)
                entry["cases"].append(case_entry)
        if payload.min_count or payload.max_count:
            entry["min_count"] = payload.min_count
            entry["max_count"] = payload.max_count
        return entry

    def length_derivation(self, payload) -> dict:  # noqa: ANN001
        entry: dict = {
            "length_field": self.field_ref(payload.length_field),
            "default_measure": LENGTH_MEASURE_TO_JSON[
                self.pb2.NasLengthMeasure.Name(payload.default_measure)
            ],
        }
        if payload.HasField("measured_field"):
            entry["measured_field"] = self.field_ref(payload.measured_field)
        if payload.HasField("discriminator_field"):
            entry["discriminator_field"] = self.field_ref(payload.discriminator_field)
        if payload.length_width_rule_id:
            entry["length_width_rule_id"] = payload.length_width_rule_id
        if payload.includes_length_field_itself:
            entry["includes_length_field_itself"] = payload.includes_length_field_itself
        if payload.cases:
            entry["cases"] = [
                {
                    "discriminator_field": case.discriminator_field,
                    **({"when_value": list(case.when_value)} if case.when_value else {}),
                    **(
                        {"when_enum_value": list(case.when_enum_value)}
                        if case.when_enum_value
                        else {}
                    ),
                    "measure": LENGTH_MEASURE_TO_JSON[
                        self.pb2.NasLengthMeasure.Name(case.measure)
                    ],
                    **(
                        {"constant_octets": case.constant_octets}
                        if case.constant_octets
                        else {}
                    ),
                }
                for case in payload.cases
            ]
        return entry

    def consistency(self, payload) -> dict:  # noqa: ANN001
        entry: dict = {
            "kind": CONSISTENCY_KIND_TO_JSON[
                self.pb2.NasConsistencyKind.Name(payload.kind)
            ],
            "fields": [self.field_ref(field) for field in payload.fields],
        }
        if payload.HasField("sequence_pairing"):
            pairing = payload.sequence_pairing
            entry["sequence_pairing"] = {
                "list_field": self.field_ref(pairing.list_field),
                "discriminator_field": pairing.discriminator_field,
                "first_values": list(pairing.first_values),
                "second_values": list(pairing.second_values),
                "one_to_one": pairing.one_to_one,
                "adjacent": pairing.adjacent,
            }
        if payload.note:
            entry["note"] = payload.note
        return entry

    def delegated(self, payload) -> dict:  # noqa: ANN001
        entry: dict = {
            "specification": payload.specification,
            "clause": payload.clause,
            "boundary": DELEGATION_BOUNDARY_TO_JSON[
                self.pb2.NasDelegationBoundary.Name(payload.boundary)
            ],
            "value_domain_delegated": payload.value_domain_delegated,
            "boundary_known": payload.boundary_known,
        }
        if payload.table:
            entry["table"] = payload.table
        if payload.fixed_octets:
            entry["fixed_octets"] = payload.fixed_octets
        if payload.variant_octets:
            entry["variant_octets"] = list(payload.variant_octets)
        if payload.boundary_spec_ref:
            entry["boundary_spec_ref"] = payload.boundary_spec_ref
        if payload.note:
            entry["note"] = payload.note
        return entry

    def length_width(self, payload) -> dict:  # noqa: ANN001
        return {
            "default_width": WIDTH_TO_JSON[
                self.pb2.NasLengthIndicator.Name(payload.default_width)
            ],
            "cases": [
                {
                    "discriminator_field": case.discriminator_field,
                    "when_value": case.when_value,
                    "width": WIDTH_TO_JSON[
                        self.pb2.NasLengthIndicator.Name(case.width)
                    ],
                    "direction": DIRECTION_TO_JSON[
                        self.pb2.NasMessageDirection.Name(case.direction)
                    ],
                }
                for case in payload.cases
            ],
        }

    def alternate_iei(self, payload) -> dict:  # noqa: ANN001
        return {
            "primary_iei": payload.primary_iei,
            "alternate_iei": payload.alternate_iei,
            "iei_width_bits": payload.iei_width_bits,
            "message_type_code": payload.message_type_code,
            "message_name": payload.message_name,
        }

    def rule(self, rule) -> dict:  # noqa: ANN001
        entry: dict = {
            "id": rule.id,
            "kind": KIND_TO_JSON[self.pb2.NasRuleKind.Name(rule.kind)],
            "spec_ref": rule.spec_ref,
            "summary": rule.summary,
            "readiness": READINESS_TO_JSON[
                self.pb2.NasRuleReadiness.Name(rule.readiness)
            ],
        }
        if rule.readiness_note:
            entry["readiness_note"] = rule.readiness_note
        payload_fields = [
            ("length_width", self.length_width),
            ("alternate_iei", self.alternate_iei),
            ("condition", self.condition),
            ("element_layout", self.layout),
            ("placement", self.placement),
            ("count", self.count),
            ("length_derivation", self.length_derivation),
            ("consistency", self.consistency),
            ("delegated", self.delegated),
        ]
        for name, projector in payload_fields:
            if rule.HasField(name):
                entry[name] = projector(getattr(rule, name))
        return entry


def pinned_protoc_version() -> str:
    toolchain = json.loads(TOOLCHAIN.read_text(encoding="utf-8"))
    return toolchain["protoc"]["version_output"]


def verify_public_contract() -> None:
    """Verify the vendored public custom-options contract byte digest."""
    toolchain = json.loads(TOOLCHAIN.read_text(encoding="utf-8"))
    contracts = toolchain.get("public_contracts", {}).get("contracts", {})
    record = contracts.get("nascodec/v1/nas_options.proto")
    if record is None:
        raise SystemExit(
            "evidence/toolchain.json has no public_contracts pin for "
            "nascodec/v1/nas_options.proto"
        )
    path = CONTRACT_ROOT / CONTRACT_PROTO
    if not path.is_file():
        raise SystemExit(f"vendored public contract is missing: {path}")
    digest = sha256_file(path)
    if digest != record["sha256"]:
        raise SystemExit(
            "vendored public contract sha256 mismatch: "
            f"toolchain.json pins {record['sha256']}, file is {digest}"
        )
    if path.stat().st_size != record["bytes"]:
        raise SystemExit(
            "vendored public contract byte size mismatch: "
            f"toolchain.json pins {record['bytes']}, file is {path.stat().st_size}"
        )


def find_protoc(explicit: str | None) -> Path:
    candidate = explicit or os.environ.get("NAS_PROTOC")
    if candidate:
        path = Path(candidate)
        if not path.is_file():
            raise SystemExit(f"protoc not found at {path}")
        return path
    found = shutil.which("protoc")
    if found:
        return Path(found)
    raise SystemExit(
        "protoc was not found. Pin the official compiler (see evidence/toolchain.json) "
        "and pass --protoc PATH or set NAS_PROTOC."
    )


def generate(protoc: Path, output_dir: Path, descriptor_path: Path) -> None:
    include = protoc.parent.parent / "include"
    command = [
        str(protoc),
        f"--proto_path={PACKAGE}",
        f"--proto_path={CONTRACT_ROOT}",
        f"--proto_path={include}",
        f"--descriptor_set_out={descriptor_path}",
        "--include_imports",
        f"--python_out={output_dir}",
        f"--pyi_out={output_dir}",
        *PROTO_FILES,
        CONTRACT_PROTO,
    ]
    subprocess.run(command, check=True, cwd=PACKAGE)


def load_descriptor(descriptor_path: Path) -> descriptor_pb2.FileDescriptorSet:
    descriptor_set = descriptor_pb2.FileDescriptorSet()
    descriptor_set.ParseFromString(descriptor_path.read_bytes())
    return descriptor_set


def rule_registry_projection(descriptor_path: Path, generated_dir: Path) -> dict:
    """Project the embedded rule registry to its deterministic JSON form.

    The generated options module is imported from the same output directory as
    the descriptor set so that the projection always describes the freshly
    compiled schema, never the committed pb2 module.
    """
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(generated_dir))
    try:
        for module_name in [
            name
            for name in sys.modules
            if name.startswith("nas_") or name.startswith("nascodec")
        ]:
            del sys.modules[module_name]
        from nascodec.v1 import nas_options_pb2  # noqa: PLC0415

        descriptor_set = load_descriptor(descriptor_path)
        file_proto = next(
            (item for item in descriptor_set.file if item.name == RULE_REGISTRY_PROTO),
            None,
        )
        if file_proto is None:
            raise SystemExit(f"{RULE_REGISTRY_PROTO} not found in the descriptor set")
        if not file_proto.options.HasExtension(nas_options_pb2.nas_file):
            raise SystemExit(
                f"{RULE_REGISTRY_PROTO} does not declare the (nas_file) option"
            )
        meta = file_proto.options.Extensions[nas_options_pb2.nas_file]
        if not meta.rules:
            raise SystemExit("the embedded rule registry is empty")
        projector = Projector(nas_options_pb2)
        rules = [projector.rule(rule) for rule in meta.rules]
    finally:
        sys.path.pop(0)

    return {
        "registry_version": meta.rules_registry_version,
        "schema_version": meta.schema_version,
        "description": meta.rules_registry_description,
        "authoritative_source": (
            "packages/ca/protocol/nas/v1/nas_rules.proto (nascodec.v1.nas_file).rules; "
            "serialized into evidence/nas_schema.descriptor.pb"
        ),
        "generation": {
            "script": "scripts/generate_nas_proto.py",
            "check": "python scripts/generate_nas_proto.py --check",
        },
        "rules": rules,
    }


def write_rule_registry(
    descriptor_path: Path, generated_dir: Path, json_path: Path
) -> None:
    projection = rule_registry_projection(descriptor_path, generated_dir)
    # newline="\n" is explicit: the projection must be byte-identical across
    # Windows and Linux so the --check drift gate works in both environments.
    with open(json_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(projection, ensure_ascii=False, indent=2) + "\n")


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sha256_text_file(path: Path) -> str:
    """Hash a text source with CRLF normalized to LF.

    Git stores these files with LF (`.gitattributes`: `packages/** text eol=lf`)
    but a Windows working tree can materialise CRLF. Hashing the normalized
    bytes keeps the recorded schema identity identical on every platform, so the
    drift gate cannot fail on a line-ending difference alone.
    """
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def descriptor_identity(
    descriptor_path: Path, generated_dir: Path, protoc: Path
) -> dict:
    """Build the descriptor identity record without self-referential digests."""
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(generated_dir))
    try:
        for module_name in [
            name
            for name in sys.modules
            if name.startswith("nas_") or name.startswith("nascodec")
        ]:
            del sys.modules[module_name]
        from nascodec.v1 import nas_options_pb2  # noqa: PLC0415

        descriptor_set = load_descriptor(descriptor_path)
        file_protos = {item.name: item for item in descriptor_set.file}
        registry = file_protos[RULE_REGISTRY_PROTO].options.Extensions[
            nas_options_pb2.nas_file
        ]
        schema_identities = {}
        schema_versions = set()
        for proto_name in PROTO_FILES:
            file_proto = file_protos[proto_name]
            meta = file_proto.options.Extensions[nas_options_pb2.nas_file]
            schema_identities[proto_name] = meta.schema_identity
            schema_versions.add(meta.schema_version)
        if len(schema_versions) != 1:
            raise SystemExit(
                f"schema files declare different schema versions: {sorted(schema_versions)}"
            )
        rule_count = len(registry.rules)
    finally:
        sys.path.pop(0)

    return {
        "identity_version": 1,
        "descriptor_file": f"evidence/{DESCRIPTOR}",
        "descriptor_sha256": sha256_file(descriptor_path),
        "descriptor_bytes": descriptor_path.stat().st_size,
        "sha256_policy": (
            "SHA-256 over the exact bytes of the FileDescriptorSet produced by the "
            "pinned protoc with --include_imports. The digest is stored in this "
            "side-car file and never inside the descriptor set, so there is no "
            "self-referential digest."
        ),
        "schema": {
            "schema_version": sorted(schema_versions)[0],
            "specification": registry.specification,
            "schema_identities": schema_identities,
            "rules_registry_version": registry.rules_registry_version,
            "rule_count": rule_count,
        },
        "generator": {
            "script": "scripts/generate_nas_proto.py",
            "script_sha256": sha256_text_file(Path(__file__).resolve()),
            "protoc_version_output": subprocess.run(
                [str(protoc), "--version"], check=True, capture_output=True, text=True
            ).stdout.strip(),
        },
        "schema_file_sha256": {
            proto_name: sha256_text_file(PACKAGE / proto_name) for proto_name in PROTO_FILES
        },
    }


def write_identity(
    descriptor_path: Path, generated_dir: Path, protoc: Path, identity_path: Path
) -> None:
    identity = descriptor_identity(descriptor_path, generated_dir, protoc)
    with open(identity_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(identity, ensure_ascii=False, indent=2, sort_keys=True) + "\n")


def check(protoc: Path) -> int:
    committed_python = PACKAGE / "generated/python"
    committed_descriptor = PACKAGE / "evidence" / DESCRIPTOR
    committed_identity = PACKAGE / "evidence" / IDENTITY
    committed_registry = PACKAGE / RULE_REGISTRY_JSON
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        fresh_descriptor = tmp_path / DESCRIPTOR
        generate(protoc, tmp_path, fresh_descriptor)
        fresh_registry = tmp_path / RULE_REGISTRY_JSON
        write_rule_registry(fresh_descriptor, tmp_path, fresh_registry)
        fresh_identity = tmp_path / IDENTITY
        write_identity(fresh_descriptor, tmp_path, protoc, fresh_identity)
        drift = []
        for name in GENERATED_FILES:
            fresh = tmp_path / name
            committed = committed_python / name
            if not committed.is_file() or not filecmp.cmp(fresh, committed, shallow=False):
                drift.append(f"generated/python/{name}")
        if not filecmp.cmp(fresh_descriptor, committed_descriptor, shallow=False):
            drift.append(f"evidence/{DESCRIPTOR}")
        if not filecmp.cmp(fresh_registry, committed_registry, shallow=False):
            drift.append(RULE_REGISTRY_JSON)
        if not filecmp.cmp(fresh_identity, committed_identity, shallow=False):
            drift.append(f"evidence/{IDENTITY}")
        if drift:
            print("DRIFT: committed artifacts differ from the pinned protoc output:")
            for item in drift:
                print(f"  - {item}")
            print(
                "Run scripts/generate_nas_proto.py with the pinned protoc and commit the result."
            )
            return 1
    print(
        "OK: generated artifacts, descriptor set, descriptor identity and "
        "conditional-rules.json match the .proto sources"
    )
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--protoc", help="path to the official protoc binary")
    parser.add_argument("--check", action="store_true", help="verify instead of write")
    args = parser.parse_args(argv)

    protoc = find_protoc(args.protoc)
    verify_public_contract()
    version = subprocess.run(
        [str(protoc), "--version"], check=True, capture_output=True, text=True
    ).stdout.strip()
    expected = pinned_protoc_version()
    if version != expected:
        raise SystemExit(
            f"protoc version mismatch: found {version!r}, pinned toolchain requires {expected!r}. "
            "Install the pinned official protoc (evidence/toolchain.json) instead of regenerating "
            "with a different compiler."
        )

    if args.check:
        return check(protoc)

    generated = PACKAGE / "generated/python"
    generated.mkdir(parents=True, exist_ok=True)
    evidence = PACKAGE / "evidence"
    evidence.mkdir(parents=True, exist_ok=True)
    descriptor_path = evidence / DESCRIPTOR
    generate(protoc, generated, descriptor_path)
    write_rule_registry(descriptor_path, generated, PACKAGE / RULE_REGISTRY_JSON)
    write_identity(descriptor_path, generated, protoc, evidence / IDENTITY)
    print(f"{version}: regenerated {len(PROTO_FILES)} proto files")
    print(f"descriptor set: {descriptor_path}")
    print(f"descriptor identity: {evidence / IDENTITY}")
    print(f"python output:  {generated}")
    print(f"rule registry:  {PACKAGE / RULE_REGISTRY_JSON}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
