#!/usr/bin/env python3
"""Build the full-schema coverage projection (evidence/coverage-full.json).

Everything is recomputed from the committed FileDescriptorSet; the file is a
review projection, not a second protocol model. It is byte-checked by
--check (like conditional-rules.json) so the committed numbers cannot drift.

Counting conventions (round 2):

* A **message content row** is one row of a message content table (58 tables,
  669 rows). It is not the same thing as an IE occurrence: 196 rows are header
  or security-header fields, 46 are spare half-octet rows, and 427 are IE
  occurrences (365 IEI-bearing + 62 mandatory imperative IEs).
* **Structure status** and **external specification ownership** are separate
  axes. An IE can be structurally complete and still carry a payload field
  whose value domain is owned by another specification. "delegated" is not a
  third completeness bucket next to "complete" and "partial".
* An IE is **structurally complete** when no field is the old unmodelled
  ``raw_value`` placeholder. An IE is **partial** only while such a placeholder
  remains. "Complete" says nothing about whether the value domain is owned by
  TS 24.501 or by another specification; that is recorded by
  ``external_delegation`` and ``delegation_mode``.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from google.protobuf import descriptor_pb2

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "packages/ca/protocol/nas/v1"
GENERATED = PACKAGE / "generated/python"
DESCRIPTOR = PACKAGE / "evidence/nas_schema.descriptor.pb"
IDENTITY = PACKAGE / "evidence/nas_schema.descriptor.identity.json"
OUTPUT = PACKAGE / "evidence/coverage-full.json"

sys.dont_write_bytecode = True
if str(GENERATED) not in sys.path:
    sys.path.insert(0, str(GENERATED))

from nascodec.v1 import nas_options_pb2 as options  # noqa: E402

FORMAT = options.NasIeFormat
PRESENCE = options.NasIePresence
TREATMENT = options.NasSpecConflictTreatment
KIND = options.NasRuleKind
READINESS = options.NasRuleReadiness

# Header and security-header fields of the 58 message tables. A field with no
# IEI that is not one of these and is not a spare half-octet row is a mandatory
# imperative IE occurrence.
HEADER_FIELD_NAMES = {
    "extended_protocol_discriminator",
    "security_header_type",
    "message_type",
    "pdu_session_identity",
    "procedure_transaction_identity",
    # 7-octet security-protected wrapper (8.2.28): the MAC and sequence number
    # are part of the security header, the plain message is the payload.
    "message_authentication_code",
    "sequence_number",
    "plain_5gs_nas_message",
}


def load_descriptor() -> descriptor_pb2.FileDescriptorSet:
    ds = descriptor_pb2.FileDescriptorSet()
    ds.ParseFromString(DESCRIPTOR.read_bytes())
    return ds


def field_meta(field) -> object | None:
    if field.options.HasExtension(options.nas):
        return field.options.Extensions[options.nas]
    return None


def is_spare_field(name: str) -> bool:
    return name.startswith("spare_half_octet") or "spare" in name.casefold()


def classify_ie(meta, fields: list[tuple[str, object]]) -> dict:
    """Return structure/delegation axes for one IE (independent of each other)."""
    names = [name for name, _ in fields]
    raw_value = any(name == "raw_value" for name in names)
    delegated_payload_fields = [
        name
        for name, nas in fields
        if nas.HasField("value_source") and nas.value_source == "delegated"
    ]
    delegation_rule_ids = sorted(
        {
            nas.delegation_rule_id
            for _, nas in fields
            if nas.HasField("delegation_rule_id") and nas.delegation_rule_id
        }
    )
    definition_source = meta.definition_source if meta.HasField("definition_source") else ""
    # "not yet modelled" is the round-1 partial-IE placeholder, not an external
    # specification owner; completeness is tracked separately.
    external_definition = bool(definition_source) and (
        "not yet modelled" not in definition_source.casefold()
    )
    external_delegation = bool(
        delegated_payload_fields or delegation_rule_ids or external_definition
    )
    if external_delegation and not delegated_payload_fields:
        delegation_mode = "local_structure_with_external_subfields"
    elif delegated_payload_fields and len(delegated_payload_fields) == len(fields):
        delegation_mode = "external_payload_only"
    elif delegated_payload_fields:
        delegation_mode = "local_container_with_external_payload"
    else:
        delegation_mode = "none"

    coordinate_fields = [
        (name, nas)
        for name, nas in fields
        if "spare" not in name.casefold()
        and "reserved" not in name.casefold()
        and (
            nas.HasField("bit_octet")
            or nas.HasField("bit_msb")
            or nas.HasField("bit_width")
        )
    ]
    if raw_value:
        structure_status = "partial"
        structure_kind = "partial"
    else:
        structure_status = "complete"
        if coordinate_fields:
            structure_kind = "bit_structured"
        elif fields and all(
            nas.HasField("value_source") and nas.value_source == "delegated"
            for _, nas in fields
        ):
            structure_kind = "delegated_payload"
        elif len(fields) == 1 and fields[0][0] == "value":
            structure_kind = "octet_string"
        else:
            structure_kind = "nested_typed"

    return {
        "structure_status": structure_status,
        "structure_kind": structure_kind,
        "external_delegation": external_delegation,
        "delegation_mode": delegation_mode,
        "definition_source": definition_source or None,
        "raw_value": raw_value,
        "delegated_payload_fields": delegated_payload_fields,
        "delegation_rule_ids": delegation_rule_ids,
        "bit_field_count": len(coordinate_fields),
        "field_count": len(fields),
    }


def collect_enums(ds: descriptor_pb2.FileDescriptorSet) -> list[dict]:
    result = []

    def visit(enum, file_name: str, parent: str | None) -> None:
        values = [
            {"name": value.name, "number": value.number}
            for value in enum.value
        ]
        reserved = []
        for rng in enum.reserved_range:
            reserved.append(
                {
                    "start": rng.start,
                    # EnumReservedRange is inclusive at both ends in the
                    # protobuf descriptor schema.
                    "end_inclusive": rng.end,
                }
            )
        result.append(
            {
                "file": file_name,
                "parent": parent,
                "name": enum.name,
                "full_name": f"{parent}.{enum.name}" if parent else enum.name,
                "allow_alias": enum.options.allow_alias,
                "values": values,
                "reserved_ranges": reserved,
            }
        )

    def visit_message(message, file_name: str, prefix: str | None) -> None:
        parent = f"{prefix}.{message.name}" if prefix else message.name
        for enum in message.enum_type:
            visit(enum, file_name, parent)
        for nested in message.nested_type:
            visit_message(nested, file_name, parent)

    for file_descriptor in ds.file:
        if not file_descriptor.name.startswith("nas_"):
            continue
        for enum in file_descriptor.enum_type:
            visit(enum, file_descriptor.name, None)
        for message in file_descriptor.message_type:
            visit_message(message, file_descriptor.name, None)
    result.sort(key=lambda item: (item["file"], item["full_name"]))
    return result


def collect_rules(ds: descriptor_pb2.FileDescriptorSet) -> tuple[dict, list[dict]]:
    rules = []
    for file_descriptor in ds.file:
        if not file_descriptor.options.HasExtension(options.nas_file):
            continue
        meta = file_descriptor.options.Extensions[options.nas_file]
        for rule in meta.rules:
            payload = None
            if rule.HasField("condition"):
                payload = "condition"
            elif rule.HasField("length_width"):
                payload = "length_width"
            elif rule.HasField("element_layout"):
                payload = "element_layout"
            elif rule.HasField("placement"):
                payload = "placement"
            elif rule.HasField("count"):
                payload = "count"
            elif rule.HasField("length_derivation"):
                payload = "length_derivation"
            elif rule.HasField("consistency"):
                payload = "consistency"
            elif rule.HasField("delegated"):
                payload = "delegated"
            elif rule.HasField("alternate_iei"):
                payload = "alternate_iei"
            rules.append(
                {
                    "id": rule.id,
                    "kind": KIND.Name(rule.kind),
                    "readiness": READINESS.Name(rule.readiness),
                    "payload": payload,
                    "file": file_descriptor.name,
                }
            )
    rules.sort(key=lambda item: item["id"])
    kinds: dict[str, int] = {}
    readiness: dict[str, int] = {}
    payloads: dict[str, int] = {}
    for rule in rules:
        kinds[rule["kind"]] = kinds.get(rule["kind"], 0) + 1
        readiness[rule["readiness"]] = readiness.get(rule["readiness"], 0) + 1
        if rule["payload"]:
            payloads[rule["payload"]] = payloads.get(rule["payload"], 0) + 1
    return (
        {
            "rules_total": len(rules),
            "rules_by_kind": dict(sorted(kinds.items())),
            "rules_by_readiness": dict(sorted(readiness.items())),
            "rules_by_structured_payload": dict(sorted(payloads.items())),
        },
        rules,
    )


def build() -> dict:
    ds = load_descriptor()
    messages = []
    ies = []
    for f in ds.file:
        if not f.name.startswith("nas_"):
            continue
        for m in f.message_type:
            if m.options.HasExtension(options.nas_message):
                meta = m.options.Extensions[options.nas_message]
                occ = {
                    "mandatory": 0,
                    "optional": 0,
                    "conditional": 0,
                    "header_fields": 0,
                    "spare_half_octets": 0,
                    "iei_bearing": 0,
                    "mandatory_imperative_ie": 0,
                    "ie_occurrences_total": 0,
                }
                header_occ = {
                    "mandatory": 0,
                    "optional": 0,
                    "conditional": 0,
                }
                ie_occ = {
                    "mandatory": 0,
                    "optional": 0,
                    "conditional": 0,
                }
                formats = {}
                decoder_only = 0
                for fld in m.field:
                    x = field_meta(fld)
                    if x is None:
                        continue
                    if x.decoder_only:
                        decoder_only += 1
                        continue
                    pres = PRESENCE.Name(x.presence)
                    if pres == "NAS_IE_PRESENCE_MANDATORY":
                        occ["mandatory"] += 1
                    elif pres == "NAS_IE_PRESENCE_OPTIONAL":
                        occ["optional"] += 1
                    elif pres == "NAS_IE_PRESENCE_CONDITIONAL":
                        occ["conditional"] += 1
                    has_iei = x.HasField("iei")
                    if has_iei:
                        occ["iei_bearing"] += 1
                        occ["ie_occurrences_total"] += 1
                        ie_occ_key = {
                            "NAS_IE_PRESENCE_MANDATORY": "mandatory",
                            "NAS_IE_PRESENCE_OPTIONAL": "optional",
                            "NAS_IE_PRESENCE_CONDITIONAL": "conditional",
                        }.get(pres)
                        if ie_occ_key:
                            ie_occ[ie_occ_key] += 1
                    elif fld.name.startswith("spare_half_octet"):
                        occ["spare_half_octets"] += 1
                    elif fld.name in HEADER_FIELD_NAMES:
                        occ["header_fields"] += 1
                        header_occ_key = {
                            "NAS_IE_PRESENCE_MANDATORY": "mandatory",
                            "NAS_IE_PRESENCE_OPTIONAL": "optional",
                            "NAS_IE_PRESENCE_CONDITIONAL": "conditional",
                        }.get(pres)
                        if header_occ_key:
                            header_occ[header_occ_key] += 1
                    else:
                        occ["mandatory_imperative_ie"] += 1
                        occ["ie_occurrences_total"] += 1
                        header_occ_key = {
                            "NAS_IE_PRESENCE_MANDATORY": "mandatory",
                            "NAS_IE_PRESENCE_OPTIONAL": "optional",
                            "NAS_IE_PRESENCE_CONDITIONAL": "conditional",
                        }.get(pres)
                        if header_occ_key:
                            ie_occ[header_occ_key] += 1
                    fmt = FORMAT.Name(x.format)
                    formats[fmt] = formats.get(fmt, 0) + 1
                messages.append(
                    {
                        "message": m.name,
                        "file": f.name,
                        "clause": meta.clause,
                        "table": meta.table,
                        "message_type_code": meta.message_type_code,
                        "direction": meta.direction,
                        "significance": meta.significance,
                        "family": "5GMM"
                        if meta.extended_protocol_discriminator == 0x7E
                        else "5GSM",
                        "fields": len(
                            [
                                x
                                for x in m.field
                                if field_meta(x) is not None and not field_meta(x).decoder_only
                            ]
                        ),
                        "decoder_only_fields": decoder_only,
                        "occurrences": occ,
                        "header_occurrences": header_occ,
                        "ie_occurrences": ie_occ,
                        "formats": formats,
                    }
                )
            if m.options.HasExtension(options.nas_ie):
                meta = m.options.Extensions[options.nas_ie]
                fields = []
                for fld in m.field:
                    x = field_meta(fld)
                    if x is not None:
                        fields.append((fld.name, x))
                info = classify_ie(meta, fields)
                conflicts = [
                    {
                        "id": c.id,
                        "validator_treatment": TREATMENT.Name(c.validator_treatment),
                    }
                    for c in meta.spec_conflicts
                ]
                ies.append(
                    {
                        "clause": meta.clause,
                        "name": meta.name,
                        "message": m.name,
                        "file": f.name,
                        "value_min_octets": meta.value_min_octets
                        if meta.HasField("value_min_octets")
                        else None,
                        "value_max_octets": meta.value_max_octets
                        if meta.HasField("value_max_octets")
                        else None,
                        "structure_status": info["structure_status"],
                        "structure_kind": info["structure_kind"],
                        "external_delegation": info["external_delegation"],
                        "delegation_mode": info["delegation_mode"],
                        "definition_source": info["definition_source"],
                        "delegated_payload_fields": info["delegated_payload_fields"],
                        "delegation_rule_ids": info["delegation_rule_ids"],
                        "field_count": info["field_count"],
                        "bit_field_count": info["bit_field_count"],
                        "spec_conflicts": conflicts,
                    }
                )

    messages.sort(key=lambda x: (x["clause"], x["message"]))
    ies.sort(key=lambda x: (x["clause"], x["message"]))

    def fam(prefix):
        return [x for x in messages if x["clause"].startswith(prefix)]

    gmm = fam("8.2.")
    gsm = fam("8.3.")
    wrapper = [x for x in gmm if x["message_type_code"] == 0]
    gmm_types = [x for x in gmm if x["message_type_code"] != 0]

    by_status = {"complete": 0, "partial": 0}
    by_kind: dict[str, int] = {}
    by_delegation: dict[str, int] = {}
    with_external = 0
    with_delegated_payload = 0
    with_structural_delegation = 0
    for x in ies:
        by_status[x["structure_status"]] += 1
        by_kind[x["structure_kind"]] = by_kind.get(x["structure_kind"], 0) + 1
        by_delegation[x["delegation_mode"]] = by_delegation.get(x["delegation_mode"], 0) + 1
        if x["external_delegation"]:
            with_external += 1
        if x["delegated_payload_fields"]:
            with_delegated_payload += 1
        if x["external_delegation"] and not x["delegated_payload_fields"]:
            with_structural_delegation += 1

    rule_summary, _rules = collect_rules(ds)
    enums = collect_enums(ds)
    conflicts = [
        {
            "id": conflict["id"],
            "ie_clause": x["clause"],
            "ie_message": x["message"],
            "validator_treatment": conflict["validator_treatment"],
        }
        for x in ies
        for conflict in x["spec_conflicts"]
    ]
    conflicts.sort(key=lambda item: item["id"])

    def sum_occ(key: str) -> int:
        return sum(x["occurrences"][key] for x in messages)

    def sum_ie_occ(key: str) -> int:
        return sum(x["ie_occurrences"][key] for x in messages)

    return {
        "coverage_version": 2,
        "schema_version": json.loads(IDENTITY.read_text(encoding="utf-8"))["schema"][
            "schema_version"
        ],
        "specification": "3GPP TS 24.501 V19.6.2",
        "source": "recomputed from evidence/nas_schema.descriptor.pb",
        "counting_conventions": {
            "message_content_rows_total": "All rows of the 58 message content tables. Not IE occurrences.",
            "header_fields": "EPD, security header type, message type, PDU session identity, PTI, and the 8.2.28 security-header fields (MAC, sequence number, plain message).",
            "spare_half_octets": "Rows whose field name is a spare half-octet; not IE occurrences.",
            "ie_occurrences_total": "IE rows only: IEI-bearing rows + mandatory imperative IE rows. Excludes header and spare rows.",
            "structure_status": "complete = no unmodelled raw_value placeholder; partial = raw_value placeholder remains.",
            "external_delegation": "True when the IE records an external specification owner or a delegated payload/subfield; independent of structure_status.",
            "delegation_mode": "external_payload_only (the IE is a framing wrapper), local_container_with_external_payload, local_structure_with_external_subfields, or none.",
            "structure_kind": "bit_structured / octet_string / nested_typed / delegated_payload / partial.",
        },
        "counts": {
            "messages_total": len(messages),
            "messages_5gmm": len(gmm_types),
            "messages_5gsm": len(gsm),
            "security_protected_wrappers": len(wrapper),
            "message_content_rows_total": sum(x["fields"] for x in messages),
            "message_content_rows_header_fields": sum_occ("header_fields"),
            "message_content_rows_spare_half_octets": sum_occ("spare_half_octets"),
            "message_content_rows_ie_occurrences": sum_occ("ie_occurrences_total"),
            "message_occurrences_mandatory": sum_occ("mandatory"),
            "message_occurrences_optional": sum_occ("optional"),
            "message_occurrences_conditional": sum_occ("conditional"),
            "ie_occurrences_total": sum_occ("ie_occurrences_total"),
            "ie_occurrences_iei_bearing": sum_occ("iei_bearing"),
            "ie_occurrences_mandatory_imperative": sum_occ("mandatory_imperative_ie"),
            "ie_occurrences_mandatory": sum_ie_occ("mandatory"),
            "ie_occurrences_optional": sum_ie_occ("optional"),
            "ie_occurrences_conditional": sum_ie_occ("conditional"),
            "ie_definitions_total": len(ies),
            "ie_definitions_structurally_complete": by_status["complete"],
            "ie_definitions_partial": by_status["partial"],
            "ie_definitions_with_external_delegation": with_external,
            "ie_definitions_local_structure_only": len(ies) - with_external,
            "ie_definitions_with_delegated_payload_field": with_delegated_payload,
            "ie_definitions_with_structural_delegation_only": with_structural_delegation,
            "ie_definitions_by_structure_kind": dict(sorted(by_kind.items())),
            "ie_definitions_by_delegation_mode": dict(sorted(by_delegation.items())),
            "spec_conflicts_total": len(conflicts),
            "enums_total": len(enums),
            "enum_values_total": sum(len(item["values"]) for item in enums),
            "enum_reserved_ranges_total": sum(
                len(item["reserved_ranges"]) for item in enums
            ),
        },
        "rules": rule_summary,
        "messages": messages,
        "information_elements": ies,
        "spec_conflicts": conflicts,
        "enums": enums,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify instead of write")
    args = parser.parse_args(argv)
    data = build()
    text = json.dumps(data, ensure_ascii=False, indent=1, sort_keys=False) + "\n"
    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_text(encoding="utf-8").replace("\r\n", "\n") != text:
            print(f"DRIFT: {OUTPUT} does not match the descriptor; run with --write")
            return 1
        print("OK: coverage-full.json matches the descriptor")
        return 0
    with open(OUTPUT, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    c = data["counts"]
    print(
        f"wrote {OUTPUT}: {c['messages_total']} messages ({c['messages_5gmm']} 5GMM + "
        f"{c['messages_5gsm']} 5GSM + {c['security_protected_wrappers']} wrapper), "
        f"{c['message_content_rows_total']} content rows = "
        f"{c['message_content_rows_header_fields']} header + "
        f"{c['message_content_rows_spare_half_octets']} spare + "
        f"{c['ie_occurrences_total']} IE occurrences; {c['ie_definitions_total']} IEs "
        f"({c['ie_definitions_structurally_complete']} structurally complete / "
        f"{c['ie_definitions_partial']} partial; "
        f"{c['ie_definitions_with_external_delegation']} with external delegation)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
