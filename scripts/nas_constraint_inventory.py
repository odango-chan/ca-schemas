#!/usr/bin/env python3
"""Build a deterministic NAS wire-constraint inventory from the committed DescriptorSet.

The inventory is a projection of the DescriptorSet, never a second protocol model.
It records which typed descriptor construct carries each fact; it does not claim
that the Codec runtime executes or formally proves that construct.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

from google.protobuf import descriptor_pb2, json_format

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "packages/ca/protocol/nas/v1"
GENERATED = PACKAGE / "generated/python"
DESCRIPTOR = PACKAGE / "evidence/nas_schema.descriptor.pb"
DEFAULT_OUTPUT = PACKAGE / "evidence/constraint-inventory.json"

sys.dont_write_bytecode = True
if str(GENERATED) not in sys.path:
    sys.path.insert(0, str(GENERATED))

from nascodec.v1 import nas_options_pb2 as options  # noqa: E402

FIELD_GROUPS = {
    "wire_identity": ("iei", "iei_width_bits", "format", "category", "wire_role"),
    "presence_and_order": ("presence", "encoding_order", "condition_rule_id", "condition_spec_ref", "repetition"),
    "length_and_bounds": ("length_indicator", "value_min_octets", "value_max_octets", "value_min", "value_max", "value_bits", "length_width_rule_id", "length_derivation_rule_id"),
    "bit_ownership": ("bit_octet", "bit_msb", "bit_width", "variable_position", "placement_rule_id"),
    "layout_and_count": ("element_layout_rule_id", "count_source_field", "count_rule_id"),
    "variant_and_discriminator": ("discriminator", "discriminator_kind", "discriminator_source_kind", "discriminator_source_field", "discriminator_source_message", "alternate_iei"),
    "delegation": ("value_source", "spec_delegation", "delegation_rule_id"),
    "consistency": ("consistency_rule_id",),
    "codec_policy": ("decoder_only",),
    "provenance": ("spec_clause", "spec_table", "notes"),
}

RULE_PAYLOADS = (
    "length_width", "alternate_iei", "condition", "element_layout",
    "placement", "count", "length_derivation", "consistency", "delegated",
)


def enum_name(enum_descriptor, value: int) -> str:
    item = enum_descriptor.values_by_number.get(value)
    return item.name if item else str(value)


def message_to_dict(message) -> dict:
    return json_format.MessageToDict(
        message,
        preserving_proto_field_name=True,
        use_integers_for_enums=False,
    )


def walk_messages(file_descriptor, messages, prefix: str = ""):
    for message in messages:
        full_name = f"{prefix}.{message.name}" if prefix else message.name
        yield file_descriptor, message, full_name
        yield from walk_messages(file_descriptor, message.nested_type, full_name)


def build_inventory() -> dict:
    descriptor_set = descriptor_pb2.FileDescriptorSet()
    descriptor_bytes = DESCRIPTOR.read_bytes()
    descriptor_set.ParseFromString(descriptor_bytes)
    identity = json.loads((PACKAGE / "evidence/nas_schema.descriptor.identity.json").read_text(encoding="utf-8"))
    coverage = json.loads((PACKAGE / "evidence/coverage-full.json").read_text(encoding="utf-8"))

    fields = []
    message_records = []
    fixed_regions = []
    rules = []
    file_names = []

    for file_descriptor in sorted(descriptor_set.file, key=lambda item: item.name):
        if not file_descriptor.name.startswith("nas_"):
            continue
        file_names.append(file_descriptor.name)

        if file_descriptor.options.HasExtension(options.nas_file):
            file_meta = file_descriptor.options.Extensions[options.nas_file]
            for rule in file_meta.rules:
                payload_name = next((name for name in RULE_PAYLOADS if rule.HasField(name)), None)
                payload = getattr(rule, payload_name) if payload_name else None
                rules.append({
                    "id": rule.id,
                    "kind": enum_name(options.NasRuleKind.DESCRIPTOR, rule.kind),
                    "readiness": enum_name(options.NasRuleReadiness.DESCRIPTOR, rule.readiness),
                    "spec_ref": rule.spec_ref or None,
                    "summary": rule.summary or None,
                    "payload_type": payload_name,
                    "payload": message_to_dict(payload) if payload is not None else None,
                    "descriptor_path": f"{file_descriptor.name}.options.(nas_file).rules[{rule.id}]",
                })

        for _, message, full_name in walk_messages(file_descriptor, file_descriptor.message_type, file_descriptor.package):
            message_kinds = []
            for extension_name in ("nas_message", "nas_ie", "nas_wire", "nas_envelope"):
                extension = getattr(options, extension_name)
                if message.options.HasExtension(extension):
                    message_kinds.append(extension_name)
            if message_kinds:
                message_records.append({
                    "message": full_name,
                    "file": file_descriptor.name,
                    "metadata_kinds": message_kinds,
                    "metadata": {name: message_to_dict(message.options.Extensions[getattr(options, name)]) for name in message_kinds},
                    "descriptor_path": f"{file_descriptor.name}.{full_name}.options",
                })

            if message.options.HasExtension(options.nas_wire):
                wire = message.options.Extensions[options.nas_wire]
                for index, region in enumerate(wire.fixed_bit_regions):
                    fixed_regions.append({
                        "message": full_name,
                        "index": index,
                        "metadata": message_to_dict(region),
                        "descriptor_path": f"{file_descriptor.name}.{full_name}.options.(nas_wire).fixed_bit_regions[{index}]",
                        "status": "TYPED_FIXED_BIT_REGION",
                    })

            for field in message.field:
                if not field.options.HasExtension(options.nas):
                    continue
                meta = field.options.Extensions[options.nas]
                present = {descriptor.name for descriptor, _ in meta.ListFields()}
                groups = {
                    group: [name for name in names if name in present]
                    for group, names in FIELD_GROUPS.items()
                }
                groups = {name: values for name, values in groups.items() if values}
                if not groups:
                    continue
                fields.append({
                    "message": full_name,
                    "field": field.name,
                    "protobuf_type": descriptor_pb2.FieldDescriptorProto.Type.Name(field.type),
                    "label": descriptor_pb2.FieldDescriptorProto.Label.Name(field.label),
                    "metadata_groups": groups,
                    "metadata": message_to_dict(meta),
                    "descriptor_path": f"{file_descriptor.name}.{full_name}.{field.name}.options.(nas)",
                    "status": "TYPED_FIELD_METADATA",
                })

    fields.sort(key=lambda item: (item["message"], item["field"]))
    message_records.sort(key=lambda item: (item["file"], item["message"]))
    fixed_regions.sort(key=lambda item: (item["message"], item["index"]))
    rules.sort(key=lambda item: item["id"])

    field_group_counts = Counter(
        group for item in fields for group in item["metadata_groups"]
    )
    message_kind_counts = Counter(kind for item in message_records for kind in item["metadata_kinds"])
    if len(rules) != identity["schema"]["rule_count"]:
        raise ValueError("Descriptor rule count does not match the identity record")
    rule_readiness = Counter(item["readiness"] for item in rules)
    rule_kinds = Counter(item["kind"] for item in rules)
    readiness_by_id = {item["id"]: item["readiness"] for item in rules}
    reference_fields = (
        "condition_rule_id", "element_layout_rule_id", "placement_rule_id",
        "count_rule_id", "length_derivation_rule_id", "length_width_rule_id",
        "delegation_rule_id", "consistency_rule_id",
    )
    group_families = {
        "wire_identity": "wire-framing",
        "presence_and_order": "presence-and-order",
        "length_and_bounds": "length-and-value-domain",
        "bit_ownership": "bit-ownership-and-placement",
        "layout_and_count": "layout-and-cardinality",
        "variant_and_discriminator": "variant-selection",
        "delegation": "external-delegation",
        "consistency": "cross-field-consistency",
        "codec_policy": "codec-policy",
        "provenance": "normative-provenance",
    }
    group_rule_fields = {
        "presence_and_order": ("condition_rule_id",),
        "length_and_bounds": ("length_width_rule_id", "length_derivation_rule_id"),
        "bit_ownership": ("placement_rule_id",),
        "layout_and_count": ("element_layout_rule_id", "count_rule_id"),
        "delegation": ("delegation_rule_id",),
        "consistency": ("consistency_rule_id",),
    }
    group_operations = {
        "wire_identity": "resolve-wire-field-and-IE-framing",
        "presence_and_order": "evaluate-presence-and-canonical-order",
        "length_and_bounds": "read-write-length-and-check-value-domain",
        "bit_ownership": "read-write-bit-slices-and-resolve-placement",
        "layout_and_count": "interpret-layout-and-repeated-cardinality",
        "variant_and_discriminator": "select-oneof-and-IEI-variant",
        "delegation": "enforce-delegated-payload-boundary",
        "consistency": "check-cross-field-or-sequence-relation",
        "codec_policy": "exclude-decoder-only-fields-from-encoding",
    }
    constraints = []
    for item in fields:
        meta = item["metadata"]
        rule_ids = set()
        for name in reference_fields:
            value = meta.get(name)
            if value:
                rule_ids.add(value)
        for alternate in meta.get("alternate_iei", []):
            if alternate.get("condition_rule_id"):
                rule_ids.add(alternate["condition_rule_id"])
        item["source_rule_ids"] = sorted(rule_ids)
        item["constraints"] = []
        for group, names in item["metadata_groups"].items():
            if group == "provenance":
                continue
            group_rule_ids = set()
            for reference_name in group_rule_fields.get(group, ()):
                value = meta.get(reference_name)
                if value:
                    group_rule_ids.add(value)
            if group == "variant_and_discriminator":
                group_rule_ids.update(
                    alternate["condition_rule_id"]
                    for alternate in meta.get("alternate_iei", [])
                    if alternate.get("condition_rule_id")
                )
            related = [
                readiness_by_id[rule_id]
                for rule_id in sorted(group_rule_ids)
                if rule_id in readiness_by_id
            ]
            if "NAS_RULE_READINESS_INCOMPLETE" in related:
                status = "INCOMPLETE_FAIL_CLOSED"
            elif "NAS_RULE_READINESS_SEMANTIC_ONLY" in related:
                status = "SEMANTIC_ONLY"
            elif "NAS_RULE_READINESS_DELEGATED" in related:
                status = "DELEGATED_RULE_REFERENCE"
            else:
                status = "TYPED_DESCRIPTOR_FACT_RUNTIME_NOT_VERIFIED"
            record = {
                "constraint_id": f"{item['message']}.{item['field']}::{group}",
                "family": group_families[group],
                "message": item["message"],
                "field": item["field"],
                "descriptor_path": item["descriptor_path"],
                "metadata_fields": names,
                "source_rule_ids": sorted(group_rule_ids),
                "metadata_paths": [item["descriptor_path"] + "." + name for name in names],
                "required_engine_operation": group_operations.get(group),
                "normative_ref": meta.get("spec_clause") or meta.get("spec_table"),
                "status": status,
            }
            item["constraints"].append(record)
            constraints.append(record)
    constraints.sort(key=lambda item: item["constraint_id"])
    constraint_status = Counter(item["status"] for item in constraints)
    if message_kind_counts["nas_message"] != coverage["counts"]["messages_total"]:
        raise ValueError("NAS message inventory count does not match coverage-full.json")
    if message_kind_counts["nas_ie"] != coverage["counts"]["ie_definitions_total"]:
        raise ValueError("IE definition inventory count does not match coverage-full.json")
    if not fields or not constraints:
        raise ValueError("Field-level constraint inventory is unexpectedly empty")
    if sum(constraint_status.values()) != len(constraints):
        raise ValueError("Field constraint status totals do not reconcile")

    return {
        "inventory_version": 1,
        "source": {
            "descriptor": "packages/ca/protocol/nas/v1/evidence/nas_schema.descriptor.pb",
            "derivation": "generated exclusively from FileDescriptorSet and its typed NAS custom options",
            "schema_version": identity["schema"]["schema_version"],
            "rules_registry_version": identity["schema"]["rules_registry_version"],
            "specification": identity["schema"]["specification"],
            "descriptor_bytes": len(descriptor_bytes),
            "descriptor_sha256": hashlib.sha256(descriptor_bytes).hexdigest(),
            "files": file_names,
        },
        "interpretation": {
            "scope": "typed facts recorded in the DescriptorSet",
            "non_claim": "TYPED_FIELD_METADATA and TYPED_FIXED_BIT_REGION do not assert runtime execution or formal proof",
            "rule_readiness": "copied from NasRuleDefinition.readiness; not inferred from runtime tests",
            "notes": "Free-form notes and summaries are retained as provenance only and are never treated as executable constraints",
        },
        "counts": {
            "nas_files": len(file_names),
            "metadata_bearing_messages_total": len(message_records),
            "nas_messages": message_kind_counts["nas_message"],
            "ie_definitions": message_kind_counts["nas_ie"],
            "fields_with_nas_metadata": len(fields),
            "field_constraint_records": len(constraints),
            "field_constraints_by_status": dict(sorted(constraint_status.items())),
            "fixed_bit_regions": len(fixed_regions),
            "rules": len(rules),
            "field_metadata_groups": dict(sorted(field_group_counts.items())),
            "rules_by_readiness": dict(sorted(rule_readiness.items())),
            "rules_by_kind": dict(sorted(rule_kinds.items())),
        },
        "messages": message_records,
        "fields": fields,
        "constraints": constraints,
        "fixed_bit_regions": fixed_regions,
        "rules": rules,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--check", action="store_true", help="compare generated bytes with --output")
    parser.add_argument("--stdout", action="store_true", help="write JSON to stdout")
    args = parser.parse_args(argv)
    output_path = args.output if args.output.is_absolute() else ROOT / args.output

    rendered = json.dumps(build_inventory(), ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    if args.stdout:
        sys.stdout.write(rendered)
        return 0
    if args.check:
        if not output_path.is_file():
            print(f"ERROR: inventory file missing: {output_path}", file=sys.stderr)
            return 1
        actual = output_path.read_text(encoding="utf-8")
        if actual != rendered:
            print(f"ERROR: stale NAS constraint inventory: {output_path}", file=sys.stderr)
            return 1
        print(f"NAS constraint inventory: PASS ({output_path.relative_to(ROOT)})")
        return 0

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(rendered, encoding="utf-8")
    print(f"Wrote {output_path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
