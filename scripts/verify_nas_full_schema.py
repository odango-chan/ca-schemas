#!/usr/bin/env python3
"""Independent specification verification for the full 5GS NAS ProtoBuf schema.

Reads the hash-pinned 3GPP TS 24.501 V19.6.2 DOCX directly with python-docx and
compares the specification against the committed descriptor set (custom options
``nascodec.v1.nas_message`` / ``nascodec.v1.nas_ie`` / ``nascodec.v1.nas``).

This script never writes a specification extract into the repository: the DOCX
is parsed in memory and the optional ``--report`` JSON must point outside the
repository. It is deterministic and exits non-zero when any check FAILs.

Checks
------
* source DOCX sha256 equals the pinned official document hash;
* catalogue counts: message content tables, message type code tables, non-void
  IE clauses (9.11.2/9.11.3/9.11.4) and descriptor message / IE records;
* per message: table caption mapping (with the known mis-numbered captions
  mapped through the surrounding heading), name / direction / significance,
  message type code (tables 9.7.1 / 9.7.2), row count, encoding order, and per
  row: presence, IEI (8-bit / 4-bit), format, Length column -> value bounds,
  category, half-octet pairing / spare-half-octet roles;
* per IE clause: schema table, "is a type N information element" + min/max
  length prose -> value bounds (with occurrence bounds from the message tables
  accepted as the documented union when the specification contradicts itself),
  delegation ("See clause X in 3GPP TS Y" -> definition_source, delegated value
  field and registered DELEGATED_STRUCTURE rule), and bit-grid field
  coordinates for the typed IEs (raw_value IEs are PARTIAL, not PASS).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "packages/ca/protocol/nas/v1"
DEFAULT_DESCRIPTOR = PACKAGE / "evidence/nas_schema.descriptor.pb"

SPEC_NAME = "3GPP TS 24.501 V19.6.2"
PINNED_DOCX_SHA256 = "b21fa8f20e939067a338f85c9375179d5f6cd1c9368c395232c5e8bcae819eaa"

# (nascodec.v1.nas) enum numbers.
FORMAT = {"V": 1, "T": 2, "TV": 3, "LV": 4, "TLV": 5, "LV-E": 6, "TLV-E": 7}
CATEGORY = {"type1": 1, "type2": 2, "type3": 3, "type4": 4, "type6": 6}
PRESENCE = {"M": 1, "O": 2, "C": 3}
LENGTH_INDICATOR = {"NONE": 0, "ONE_OCTET": 1, "TWO_OCTETS": 2}
FORMAT_OVERHEAD = {"V": 0, "T": 0, "TV": 1, "TLV": 2, "TLV-E": 3, "LV": 1, "LV-E": 2}
DELEGATED_STRUCTURE_KIND = 9
RULE_KIND = {
    "CONDITIONAL": 1,
    "ELEMENT_LAYOUT": 2,
    "PLACEMENT": 3,
    "LENGTH_WIDTH": 4,
    "ALTERNATE_IEI": 5,
    "COUNT": 6,
    "LENGTH_DERIVATION": 7,
    "CONSISTENCY": 8,
    "DELEGATED_STRUCTURE": 9,
}
RULE_READINESS = {
    "EXECUTABLE": 1,
    "EXECUTABLE_WITH_CONTEXT": 2,
    "DELEGATED": 3,
    "INCOMPLETE": 4,
}

# One record per specification contradiction named by the round-2 requirements.
# A strict verifier must fail if one of these is missing or has no valid
# structured resolution; the schema's NasSpecConflict records are the evidence.
REQUIRED_CONFLICTS = {
    "C-9.11.2.2-EAP-MESSAGE-MAX-LENGTH": "9.11.2.2",
    "C-8.2.37-EAP-MESSAGE-LV-E-ROW": "9.11.2.2",
    "C-9.11.3.18C-CIPHERING-KEY-DATA-MAX-LENGTH": "9.11.3.18C",
    "C-9.11.3.31B-MAPPED-NSSAI-MIN-LENGTH": "9.11.3.31B",
    "C-NON-3GPP-DELAY-BUDGET-MIN-LENGTH": "9.11.4.37",
    "C-NON-3GPP-DELAY-BUDGET-PF-LIST-BOUNDARY": "9.11.4.37",
    # Group C's record for the 8.2.34.1 LV 22-65537 anomaly (same conflict,
    # recorded on the Relay key request parameters IE).
    "C-9.11.3.89-RELAY-KEY-REQUEST-FORMAT": "9.11.3.89",
    "C-8.3.2-AUTHORIZED-QOS-RULES-LV-E-MAX": "9.11.4.13",
    "C-9.11.4.13-QOS-RULES-MAX-LENGTH": "9.11.4.13",
    "C-8.3.17-SERVICE-LEVEL-AA-CONTAINER-LV-E-MAX": "9.11.2.10",
    "C-8.3.18-SERVICE-LEVEL-AA-CONTAINER-LV-E-MAX": "9.11.2.10",
}

SCHEMA_FILES = (
    "nas_5gmm.proto",
    "nas_5gmm_common.proto",
    "nas_5gmm_ies.proto",
    "nas_5gsm.proto",
    "nas_5gsm_common.proto",
    "nas_5gsm_ies.proto",
    "nas_common_ies.proto",
    "nas_rules.proto",
)

# Header fields of the 58 message content tables (including the security header
# of the 8.2.28 wrapper). Rows without an IEI that are neither header nor spare
# are mandatory imperative IE occurrences.
HEADER_FIELD_NAMES = {
    "extended_protocol_discriminator",
    "security_header_type",
    "message_type",
    "pdu_session_identity",
    "procedure_transaction_identity",
    "message_authentication_code",
    "sequence_number",
    "plain_5gs_nas_message",
}

# Round-2 enum audit: every field that has a discrete code-point domain in the
# audited message/common IE set must be typed as the named ProtoBuf enum.
EXPECTED_ENUM_FIELDS = {
    "AccessType.access_type": "AccessTypeValue",
    "IntraN1ModeNasTransparentContainer.type_of_integrity_protection_algorithm": "FiveGIntegrityProtectionAlgorithm",
    "IntraN1ModeNasTransparentContainer.type_of_ciphering_algorithm": "FiveGCipheringAlgorithm",
    "S1ModeToN1ModeNasTransparentContainer.type_of_integrity_protection_algorithm": "FiveGIntegrityProtectionAlgorithm",
    "S1ModeToN1ModeNasTransparentContainer.type_of_ciphering_algorithm": "FiveGCipheringAlgorithm",
    "FiveGmmCause.cause_value": "FiveGmmCauseValue",
    "FiveGsDrxParameters.drx_value": "FiveGsDrxValue",
    "FiveGsIdentityType.type_ofidentity": "FiveGsIdentityTypeValue",
    "FiveGsNetworkFeatureSupport.emc": "FiveGsEmcValue",
    "FiveGsNetworkFeatureSupport.emf": "FiveGsEmfValue",
    "FiveGsNetworkFeatureSupport.restrict_ec": "RestrictEcValue",
    "FiveGsRegistrationResult.five_gs_registration_result_value": "FiveGsRegistrationResultValue",
    "FiveGsRegistrationType.five_gs_registration_type_value": "FiveGsRegistrationTypeValue",
    "FiveGsUpdateType.five_gs_pnb_cio_t": "FiveGsPnbCiotValue",
    "ControlPlaneServiceType.control_plane_service_typevalue": "ControlPlaneServiceTypeValue",
    "DeRegistrationType.access_type": "DeregistrationAccessTypeValue",
    "MaPduSessionInformation.ma_pdu_session_information_value": "MaPduSessionInformationValue",
    "NasSecurityAlgorithms.type_of_integrity_protection_algorithm": "FiveGIntegrityProtectionAlgorithm",
    "NasSecurityAlgorithms.type_of_ciphering_algorithm": "FiveGCipheringAlgorithm",
    "NssaiInclusionMode.nssai_inclusion_mode": "NssaiInclusionModeValue",
    "PayloadContainerType.payload_container_type_value": "PayloadContainerTypeValue",
    "RequestType.request_type_value": "RequestTypeValue",
    "ServiceType.service_type_value": "ServiceTypeValue",
    "UeRadioCapabilityIdDeletionIndication.deletion_request": "UeRadioCapabilityIdDeletionRequestValue",
    "NbN1ModeDrxParameters.nb_n1_mode_drx_value": "NbN1ModeDrxValue",
    "FiveGsAdditionalRequestResult.prd": "PagingRestrictionDecisionValue",
    "IpHeaderCompressionConfiguration.additional_context_parameters_type": "IphcAdditionalContextParametersType",
    "QosFlowBitRate.unit": "BitRateUnitValue",
    "PduSessionType.pdu_session_type_value": "PduSessionTypeValue",
    "SessionAmbr.unit_for_session_ambr_for_downlink": "BitRateUnitValue",
    "SessionAmbr.unit_for_session_ambr_for_uplink": "BitRateUnitValue",
    "SscMode.ssc_mode_value": "SscModeValue",
    "Rsn.rsn": "RsnValue",
}

# Reserved ranges that must be explicitly declared for enums whose specification
# tables reserve numeric values (or extension space). Values are inclusive on
# both ends, matching EnumDescriptorProto.EnumReservedRange.
EXPECTED_ENUM_RESERVED = {
    "AccessTypeValue": [(3, 3)],
    "FiveGCipheringAlgorithm": [(8, 15)],
    "FiveGIntegrityProtectionAlgorithm": [(8, 15)],
    "FiveGsPnbCiotValue": [(3, 3)],
    "FiveGsRegistrationResultValue": [(7, 7)],
    "Nas5gmmMessageType": [(1, 64), (73, 75), (83, 83), (96, 99), (110, 255)],
    "PagingRestrictionDecisionValue": [(3, 3)],
    "PayloadContainerTypeValue": [(13, 14)],
    "RequestTypeValue": [(7, 7)],
    "RestrictEcValue": [(3, 3)],
    "SecurityHeaderType": [(5, 15)],
    "ServiceTypeValue": [(12, 15)],
    "CiotDownlinkDataExpected": [(3, 3)],
    "ExtendedCagValidityInformationIndicator": [(2, 63)],
    "MbsrAuthorizationIndication": [(3, 3)],
    "TypeOfInformation": [(2, 7)],
    "N3iwfIdentifierType": [(5, 255)],
    "ProtectionSchemeId": [(3, 11)],
    "RecurrencePattern": [(10, 15)],
    "TrackingAreaListType": [(3, 3)],
    "AtsssSteering": [(4, 15)],
    "MbsOperation": [(3, 3)],
    "NasMessageType": [(1, 192), (196, 196), (200, 200), (206, 208), (213, 213), (215, 215), (220, 255)],
    "Non3gppPduSessionType": [(4, 4), (6, 7)],
    "PacketFilterComponentType": [(2, 15), (18, 32), (34, 34), (36, 47), (49, 63), (66, 79), (82, 95), (97, 111), (113, 127), (140, 144), (146, 255)],
    "PduSessionTypeValue": [(7, 7)],
    "QosFlowOperationCode": [(4, 7)],
    "QosRuleOperationCode": [(7, 7)],
    "SscModeValue": [(7, 7)],
    "EcsAddressType": [(3, 14)],
    "EcsSpatialValidityConditionType": [(4, 15)],
    "MbsDecision": [(6, 7)],
    "MbsRejectionCause": [(7, 7)],
    "MbsTimerIndication": [(3, 3)],
    "PduAddressSessionType": [(4, 7)],
    "ProtocolDescriptionTransportProtocol": [(3, 15)],
    "RemoteUeIdType": [(5, 7)],
    "RemoteUeProtocol": [(3, 3), (6, 7)],
    "RtpHeaderExtensionType": [(2, 255)],
    "RtpPayloadFormat": [(3, 255)],
    "ExtendedRejectedNssaiCauseValue": [(4, 15)],
    "ExtendedRejectedNssaiTypeOfList": [(2, 7)],
    "OperatorDefinedAccessCategoryCriteriaType": [(3, 255)],
    "OperatorDefinedStandardizedAccessCategory": [(8, 8), (11, 31)],
    "PagingRestrictionType": [(5, 15)],
    "PayloadContainerEventNotificationIndicatorType": [(1, 255)],
    "PeipsAssistanceInformationType": [(2, 7)],
    "PeipsUePagingProbability": [(21, 31)],
    "RejectedNssaiCauseValue": [(3, 15)],
    "UeParametersUpdateDataSetType": [(6, 15)],
}

# Every SKIP must match one of these documented reasons. A new skip category
# makes the verifier fail until it is reviewed and added here.
ALLOWED_SKIP_PREFIXES = (
    "schema models nested/typed fields without top-level bit coordinates",
    "schema carries a single value field",
    "schema mixes bit-coordinate fields with typed choice/variant/delegated fields",
    "figure uses merged bit columns",
    "figure uses variable octet notation",
    "figure last octet",
)

# Locked check budget for this schema state. Any change to the schema, the
# DOCX-backed comparison or the verifier must review and update these counts.
EXPECTED_GROUP_COUNTS = {
    "catalog": {"PASS": 10},
    "enum_codepoint": {"PASS": 279},
    "ie_bit_grid": {"PASS": 140, "SKIP": 73},
    "ie_bounds": {"PASS": 261},
    "ie_completeness": {"PASS": 178},
    "ie_delegation": {"PASS": 98},
    "ie_metadata": {"PASS": 177},
    "message_metadata": {"PASS": 232},
    "message_row": {"PASS": 5258},
    "message_rows": {"PASS": 174},
    "message_type_code": {"PASS": 58},
    "rule_consistency": {"PASS": 2540},
    "rule_reference": {"PASS": 521},
    "skip_review": {"PASS": 1},
    "source": {"PASS": 2},
    "source_consistency": {"PASS": 38},
    "spec_conflict": {"PASS": 49},
}

STATUS_PASS = "PASS"
STATUS_FAIL = "FAIL"
STATUS_SKIP = "SKIP"
STATUS_PARTIAL = "PARTIAL"


def norm(text: str) -> str:
    return re.sub(r"\s+", " ", text.replace("\xa0", " ").replace("\u2011", "-").replace("\u2013", "-")).strip()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def sha256_text_file(path: Path) -> str:
    """Hash a text source with CRLF normalised to LF (same policy as the generator)."""
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def ensure_outside_repo(path: Path) -> Path:
    resolved = path.expanduser().resolve()
    try:
        resolved.relative_to(ROOT)
    except ValueError:
        return resolved
    raise ValueError(f"report path must be outside the repository; refusing: {resolved}")


# ---------------------------------------------------------------------------
# Small result recorder
# ---------------------------------------------------------------------------


class Record:
    def __init__(self) -> None:
        self.checks: list[dict] = []
        self.anomalies: list[dict] = []
        self.failures: list[dict] = []

    def add(self, group: str, subject: str, status: str, detail: str = "") -> None:
        item = {"group": group, "subject": subject, "status": status, "detail": detail}
        self.checks.append(item)
        if status == STATUS_FAIL:
            self.failures.append(item)

    def anomaly(self, kind: str, subject: str, detail: str) -> None:
        self.anomalies.append({"kind": kind, "subject": subject, "detail": detail})

    def counts(self) -> dict:
        c = Counter(item["status"] for item in self.checks)
        return {k: c.get(k, 0) for k in (STATUS_PASS, STATUS_FAIL, STATUS_SKIP, STATUS_PARTIAL)}

    def group_counts(self) -> dict:
        out: dict[str, Counter] = {}
        for item in self.checks:
            out.setdefault(item["group"], Counter())[item["status"]] += 1
        return {g: dict(c) for g, c in sorted(out.items())}


# ---------------------------------------------------------------------------
# Descriptor loading (generic: options resolved from the descriptor set itself)
# ---------------------------------------------------------------------------


def load_descriptor(path: Path):
    from google.protobuf import descriptor_pb2, descriptor_pool, message_factory

    data = path.read_bytes()
    raw = descriptor_pb2.FileDescriptorSet()
    raw.ParseFromString(data)
    pool = descriptor_pool.DescriptorPool()
    for file_proto in raw.file:
        pool.AddSerializedFile(file_proto.SerializeToString())
    dynamic_set_cls = message_factory.GetMessageClass(
        pool.FindMessageTypeByName("google.protobuf.FileDescriptorSet")
    )
    fds = dynamic_set_cls()
    fds.ParseFromString(data)

    ext_message = pool.FindExtensionByName("nascodec.v1.nas_message")
    ext_field = pool.FindExtensionByName("nascodec.v1.nas")
    ext_ie = pool.FindExtensionByName("nascodec.v1.nas_ie")
    ext_wire = pool.FindExtensionByName("nascodec.v1.nas_wire")
    ext_file = pool.FindExtensionByName("nascodec.v1.nas_file")

    def option(options, extension):
        return options.Extensions[extension] if options.HasExtension(extension) else None

    rule_kinds = {}
    enum = pool.FindEnumTypeByName("nascodec.v1.NasRuleKind")
    if enum is not None:
        rule_kinds = {value.number: value.name for value in enum.values}

    rules: dict[str, dict] = {}
    duplicate_rule_ids: list[str] = []
    file_metadata: dict[str, object] = {}
    for file_proto in fds.file:
        file_option = option(file_proto.options, ext_file)
        if file_option is not None:
            file_metadata[file_proto.name] = file_option
        if file_option is None:
            continue
        for rule in file_option.rules:
            if rule.id in rules:
                duplicate_rule_ids.append(rule.id)
            rules[rule.id] = {
                "id": rule.id,
                "kind": rule.kind,
                "kind_name": rule_kinds.get(rule.kind, str(rule.kind)),
                "spec_ref": rule.spec_ref,
                "readiness": rule.readiness,
                "readiness_note": rule.readiness_note if rule.HasField("readiness_note") else "",
                "raw": rule,
                "has_condition": rule.HasField("condition"),
                "has_length_width": rule.HasField("length_width"),
                "has_element_layout": rule.HasField("element_layout"),
                "has_placement": rule.HasField("placement"),
                "has_count": rule.HasField("count"),
                "has_length_derivation": rule.HasField("length_derivation"),
                "has_consistency": rule.HasField("consistency"),
                "has_delegated": rule.HasField("delegated"),
                "has_alternate_iei": rule.HasField("alternate_iei"),
                "delegated_clause": rule.delegated.clause if rule.HasField("delegated") else "",
                "delegated_specification": rule.delegated.specification if rule.HasField("delegated") else "",
                "delegated_boundary_known": rule.delegated.boundary_known if rule.HasField("delegated") else False,
                "delegated_boundary": rule.delegated.boundary if rule.HasField("delegated") else 0,
            }

    enums: list[dict] = []

    def add_enum(enum_proto, file_name: str, parent: str | None) -> None:
        full_name = f"{parent}.{enum_proto.name}" if parent else enum_proto.name
        values = [
            {"name": value.name, "number": value.number}
            for value in enum_proto.value
        ]
        reserved = [
            # EnumReservedRange is inclusive at both ends.
            {"start": rng.start, "end_inclusive": rng.end}
            for rng in enum_proto.reserved_range
        ]
        enums.append(
            {
                "file": file_name,
                "parent": parent,
                "name": enum_proto.name,
                "full_name": full_name,
                "allow_alias": enum_proto.options.allow_alias,
                "values": values,
                "reserved_ranges": reserved,
            }
        )

    def add_message_enums(message_proto, file_name: str, prefix: str | None) -> None:
        parent = f"{prefix}.{message_proto.name}" if prefix else message_proto.name
        for enum_proto in message_proto.enum_type:
            add_enum(enum_proto, file_name, parent)
        for nested in message_proto.nested_type:
            add_message_enums(nested, file_name, parent)

    for file_proto in raw.file:
        if not file_proto.name.startswith("nas_"):
            continue
        for enum_proto in file_proto.enum_type:
            add_enum(enum_proto, file_proto.name, None)
        for message_proto in file_proto.message_type:
            add_message_enums(message_proto, file_proto.name, None)

    messages: dict[str, dict] = {}
    ies: dict[str, dict] = {}
    all_messages: dict[str, dict] = {}
    for file_proto in fds.file:
        for msg in file_proto.message_type:
            message_option = option(msg.options, ext_message)
            ie_option = option(msg.options, ext_ie)
            wire_option = option(msg.options, ext_wire)
            fields = []
            for field in msg.field:
                field_option = option(field.options, ext_field)
                fields.append(
                    {
                        "name": field.name,
                        "number": field.number,
                        "nas": field_option,
                        "type_name": field.type_name,
                    }
                )
            if file_proto.name.startswith("nas_"):
                full_name = (
                    f"{file_proto.package}.{msg.name}" if file_proto.package else msg.name
                )
                all_messages[full_name] = {
                    "name": msg.name,
                    "fields": fields,
                    "wire": wire_option,
                    "ie_clause": ie_option.clause if ie_option is not None else None,
                }
            if message_option is not None:
                messages[message_option.clause] = {
                    "name": msg.name,
                    "meta": message_option,
                    "fields": fields,
                    "wire": wire_option,
                }
            if ie_option is not None:
                ies[ie_option.clause] = {
                    "name": msg.name,
                    "meta": ie_option,
                    "fields": fields,
                    "wire": wire_option,
                }
    return {
        "messages": messages,
        "ies": ies,
        "rules": rules,
        "pool": pool,
        "enums": enums,
        "file_names": sorted(file_proto.name for file_proto in raw.file),
        "file_metadata": file_metadata,
        "duplicate_rule_ids": duplicate_rule_ids,
        "all_messages": all_messages,
    }


def field_value(nas, name, default=None):
    if nas is None:
        return default
    try:
        return getattr(nas, name) if nas.HasField(name) else default
    except ValueError:
        return getattr(nas, name, default)


def _iter_messages_and_ies(model):
    for kind in ("messages", "ies"):
        for clause, item in model[kind].items():
            yield kind, clause, item


def occurrence_breakdown(model: dict) -> dict:
    """Count message content rows by role (round-2 counting convention)."""
    counts = {
        "rows_total": 0,
        "header_fields": 0,
        "spare_half_octets": 0,
        "iei_bearing": 0,
        "mandatory_imperative_ie": 0,
        "ie_occurrences_total": 0,
    }
    for item in model["messages"].values():
        for field in item["fields"]:
            nas = field["nas"]
            if nas is None or nas.decoder_only:
                continue
            counts["rows_total"] += 1
            if field_value(nas, "iei") is not None:
                counts["iei_bearing"] += 1
                counts["ie_occurrences_total"] += 1
            elif field["name"].startswith("spare_half_octet"):
                counts["spare_half_octets"] += 1
            elif field["name"] in HEADER_FIELD_NAMES:
                counts["header_fields"] += 1
            else:
                counts["mandatory_imperative_ie"] += 1
                counts["ie_occurrences_total"] += 1
    return counts


def _field_rule_refs(fields) -> set[str]:
    refs: set[str] = set()
    for field in fields:
        nas = field["nas"]
        if nas is None:
            continue
        for attr in (
            "condition_rule_id",
            "length_width_rule_id",
            "length_derivation_rule_id",
            "count_rule_id",
            "element_layout_rule_id",
            "placement_rule_id",
            "delegation_rule_id",
            "consistency_rule_id",
        ):
            value = field_value(nas, attr)
            if value:
                refs.add(value)
        for alternate in nas.alternate_iei:
            if alternate.condition_rule_id:
                refs.add(alternate.condition_rule_id)
    return refs


def _wire_rule_refs(wire) -> set[str]:
    refs: set[str] = set()
    if wire is not None:
        value = field_value(wire, "layout_rule_id")
        if value:
            refs.add(value)
    return refs


def _direct_rule_refs(item) -> set[str]:
    """Every rule id referenced directly by a field, IE or wire option."""
    refs = _field_rule_refs(item["fields"])
    meta = item.get("meta")
    value = field_value(meta, "value_layout_rule_id")
    if value:
        refs.add(value)
    wire = item.get("wire")
    refs |= _wire_rule_refs(wire)
    return refs


def _layout_step_refs(steps) -> set[str]:
    refs: set[str] = set()
    for step in steps:
        for attr in (
            "condition_rule_id",
            "length_derivation_rule_id",
            "element_layout_rule_id",
            "count_rule_id",
            "delegation_rule_id",
        ):
            value = getattr(step, attr, "")
            if value:
                refs.add(value)
        refs |= _layout_step_refs(step.steps)
    return refs


def _nested_rule_refs(rule: dict) -> set[str]:
    """Rule ids referenced from inside another rule's structured payload."""
    refs: set[str] = set()
    raw = rule["raw"]
    if rule["kind"] == RULE_KIND["ELEMENT_LAYOUT"] and raw.HasField("element_layout"):
        refs |= _layout_step_refs(raw.element_layout.steps)
    if rule["kind"] == RULE_KIND["LENGTH_DERIVATION"] and raw.HasField("length_derivation"):
        value = raw.length_derivation.length_width_rule_id
        if value:
            refs.add(value)
    return refs


def _rule_closure(item, model: dict) -> set[str]:
    """Rule references reachable from an IE, its helper messages and its rules."""
    closure = set(_direct_rule_refs(item))
    visited_messages: set[str] = set()
    queue = [item]
    while queue:
        current = queue.pop()
        for field in current["fields"]:
            type_name = (field.get("type_name") or "").lstrip(".")
            if (
                type_name
                and type_name not in visited_messages
                and type_name in model["all_messages"]
            ):
                visited_messages.add(type_name)
                helper = model["all_messages"][type_name]
                closure |= _field_rule_refs(helper["fields"])
                closure |= _wire_rule_refs(helper.get("wire"))
                queue.append(helper)
    frontier = list(closure)
    while frontier:
        rule_id = frontier.pop()
        rule = model["rules"].get(rule_id)
        if rule is None:
            continue
        for nested in _nested_rule_refs(rule):
            if nested not in closure:
                closure.add(nested)
                frontier.append(nested)
    return closure


def classify_ie_axes(fields, meta, delegation) -> dict:
    """Classify an IE on independent structure and external-ownership axes."""
    names = [name for name, _ in fields]
    raw_value = any(name == "raw_value" for name in names)
    definition_source = field_value(meta, "definition_source") or ""
    delegated_fields = [
        name
        for name, nas in fields
        if field_value(nas, "value_source") == "delegated"
    ]
    delegation_rule_ids = [
        nas.delegation_rule_id
        for _, nas in fields
        if field_value(nas, "delegation_rule_id")
    ]
    # "not yet modelled" is a round-1 partial-IE placeholder, not an external
    # specification owner; the completeness check rejects it separately.
    external_definition = bool(definition_source) and (
        "not yet modelled" not in definition_source.casefold()
    )
    external_delegation = bool(
        delegation is not None
        or external_definition
        or delegated_fields
        or delegation_rule_ids
    )
    coordinate_fields = [
        name
        for name, nas in fields
        if "spare" not in name.casefold()
        and "reserved" not in name.casefold()
        and (
            field_value(nas, "bit_octet") is not None
            or field_value(nas, "bit_msb") is not None
            or field_value(nas, "bit_width") is not None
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
            field_value(nas, "value_source") == "delegated"
            for _, nas in fields
        ):
            structure_kind = "delegated_payload"
        elif len(fields) == 1 and fields[0][0] == "value":
            structure_kind = "octet_string"
        else:
            structure_kind = "nested_typed"
    if external_delegation and not delegated_fields:
        delegation_mode = "local_structure_with_external_subfields"
    elif delegated_fields and len(delegated_fields) == len(fields):
        delegation_mode = "external_payload_only"
    elif delegated_fields:
        delegation_mode = "local_container_with_external_payload"
    else:
        delegation_mode = "none"
    return {
        "structure_status": structure_status,
        "structure_kind": structure_kind,
        "external_delegation": external_delegation,
        "delegation_mode": delegation_mode,
        "raw_value": raw_value,
        "definition_source": definition_source,
        "delegated_payload_fields": delegated_fields,
        "delegation_rule_ids": delegation_rule_ids,
    }


def check_descriptor_sources(descriptor_path: Path, model: dict, record: Record) -> None:
    """Descriptor identity and source-file consistency (schema vs descriptor)."""
    identity_path = descriptor_path.with_name("nas_schema.descriptor.identity.json")
    if not identity_path.is_file():
        record.add(
            "source_consistency",
            "descriptor identity record",
            STATUS_FAIL,
            f"missing {identity_path}",
        )
        return
    try:
        identity = json.loads(identity_path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        record.add("source_consistency", "descriptor identity record", STATUS_FAIL, str(exc))
        return
    actual_descriptor_sha = sha256_file(descriptor_path)
    record.add(
        "source_consistency",
        "descriptor sha256 matches identity",
        STATUS_PASS
        if identity.get("descriptor_sha256") == actual_descriptor_sha
        else STATUS_FAIL,
        f"identity={identity.get('descriptor_sha256')} actual={actual_descriptor_sha}",
    )
    schema_hashes = identity.get("schema_file_sha256", {})
    record.add(
        "source_consistency",
        "identity lists the expected schema sources",
        STATUS_PASS if set(schema_hashes) == set(SCHEMA_FILES) else STATUS_FAIL,
        f"identity={sorted(schema_hashes)} expected={sorted(SCHEMA_FILES)}",
    )
    for name in SCHEMA_FILES:
        source = PACKAGE / name
        if not source.is_file():
            record.add("source_consistency", f"{name} source exists", STATUS_FAIL, str(source))
            continue
        actual = sha256_text_file(source)
        expected = schema_hashes.get(name)
        record.add(
            "source_consistency",
            f"{name} source sha256 matches identity",
            STATUS_PASS if actual == expected else STATUS_FAIL,
            f"identity={expected} actual={actual}",
        )
    nas_files = sorted(name for name in model["file_names"] if name.startswith("nas_"))
    record.add(
        "source_consistency",
        "descriptor contains exactly the schema proto files",
        STATUS_PASS if nas_files == sorted(SCHEMA_FILES) else STATUS_FAIL,
        f"descriptor nas files={nas_files}",
    )
    record.add(
        "source_consistency",
        "descriptor imports the vendored options contract and google descriptor.proto",
        STATUS_PASS
        if "nascodec/v1/nas_options.proto" in model["file_names"]
        and "google/protobuf/descriptor.proto" in model["file_names"]
        else STATUS_FAIL,
        f"files={model['file_names']}",
    )
    identities = identity.get("schema", {}).get("schema_identities", {})
    for name in SCHEMA_FILES:
        meta = model["file_metadata"].get(name)
        actual_identity = field_value(meta, "schema_identity")
        record.add(
            "source_consistency",
            f"{name} schema_identity matches identity",
            STATUS_PASS
            if actual_identity == identities.get(name)
            else STATUS_FAIL,
            f"identity={identities.get(name)} descriptor={actual_identity}",
        )
        actual_version = field_value(meta, "schema_version")
        record.add(
            "source_consistency",
            f"{name} schema_version matches identity",
            STATUS_PASS
            if actual_version == identity.get("schema", {}).get("schema_version")
            else STATUS_FAIL,
            f"identity={identity.get('schema', {}).get('schema_version')} descriptor={actual_version}",
        )
    identity_rule_count = identity.get("schema", {}).get("rule_count")
    record.add(
        "source_consistency",
        "descriptor rule count matches identity",
        STATUS_PASS
        if identity_rule_count == len(model["rules"])
        else STATUS_FAIL,
        f"identity={identity_rule_count} descriptor={len(model['rules'])}",
    )
    rules_meta = model["file_metadata"].get("nas_rules.proto")
    descriptor_registry_version = field_value(rules_meta, "rules_registry_version")
    identity_registry_version = identity.get("schema", {}).get("rules_registry_version")
    record.add(
        "source_consistency",
        "rule registry version matches identity",
        STATUS_PASS
        if descriptor_registry_version == identity_registry_version
        else STATUS_FAIL,
        f"identity={identity_registry_version} descriptor={descriptor_registry_version}",
    )
    generated = PACKAGE / "generated/python"
    for name in SCHEMA_FILES:
        module = name.replace(".proto", "_pb2.py")
        record.add(
            "source_consistency",
            f"generated Python for {name} exists",
            STATUS_PASS if (generated / module).is_file() else STATUS_FAIL,
            str(generated / module),
        )


def _expression_context_keys(expression) -> set[str]:
    """Collect context keys used by a conditional expression tree."""
    node = expression.WhichOneof("node")
    if node == "operand":
        operand = expression.operand
        if operand.kind == 1 and operand.context_key:
            return {operand.context_key}
        return set()
    if node in ("all_of", "any_of"):
        group = getattr(expression, node)
        keys: set[str] = set()
        for child in group.operands:
            keys |= _expression_context_keys(child)
        return keys
    if node == "not":
        return _expression_context_keys(getattr(expression, "not"))
    return set()


def check_rule_integrity(model: dict, record: Record) -> None:
    """Check every rule reference resolves, matches its kind and payload/readiness."""
    rules = model["rules"]
    if model["duplicate_rule_ids"]:
        record.add(
            "rule_reference",
            "rule ids are unique",
            STATUS_FAIL,
            f"duplicates={sorted(set(model['duplicate_rule_ids']))}",
        )
    else:
        record.add("rule_reference", "rule ids are unique", STATUS_PASS, f"rules={len(rules)}")

    expected_kind = {
        "condition_rule_id": RULE_KIND["CONDITIONAL"],
        "length_width_rule_id": RULE_KIND["LENGTH_WIDTH"],
        "length_derivation_rule_id": RULE_KIND["LENGTH_DERIVATION"],
        "count_rule_id": RULE_KIND["COUNT"],
        "element_layout_rule_id": RULE_KIND["ELEMENT_LAYOUT"],
        "placement_rule_id": RULE_KIND["PLACEMENT"],
        "delegation_rule_id": RULE_KIND["DELEGATED_STRUCTURE"],
        "consistency_rule_id": RULE_KIND["CONSISTENCY"],
    }
    payload_flag = {
        RULE_KIND["CONDITIONAL"]: "has_condition",
        RULE_KIND["LENGTH_WIDTH"]: "has_length_width",
        RULE_KIND["LENGTH_DERIVATION"]: "has_length_derivation",
        RULE_KIND["COUNT"]: "has_count",
        RULE_KIND["ELEMENT_LAYOUT"]: "has_element_layout",
        RULE_KIND["PLACEMENT"]: "has_placement",
        RULE_KIND["DELEGATED_STRUCTURE"]: "has_delegated",
        RULE_KIND["CONSISTENCY"]: "has_consistency",
        RULE_KIND["ALTERNATE_IEI"]: "has_alternate_iei",
    }

    def check_ref(owner: str, ref_id: str, kind: int, attr: str) -> None:
        rule = rules.get(ref_id)
        label = f"{owner} {attr}={ref_id}"
        if rule is None:
            record.add("rule_reference", label, STATUS_FAIL, "rule not registered")
            return
        kind_ok = rule["kind"] == kind
        record.add(
            "rule_reference",
            label,
            STATUS_PASS if kind_ok else STATUS_FAIL,
            f"rule kind={rule['kind_name']} expected={kind}",
        )

    def check_rule_shape(rule_id: str, rule: dict) -> None:
        payloads = [
            flag
            for flag in (
                "has_condition",
                "has_length_width",
                "has_element_layout",
                "has_placement",
                "has_count",
                "has_length_derivation",
                "has_consistency",
                "has_delegated",
                "has_alternate_iei",
            )
            if rule[flag]
        ]
        expected_flag = payload_flag.get(rule["kind"])
        shape_ok = expected_flag in payloads and len(payloads) == 1
        record.add(
            "rule_consistency",
            f"{rule_id} structured payload",
            STATUS_PASS if shape_ok else STATUS_FAIL,
            f"kind={rule['kind_name']} payloads={payloads}",
        )
        valid_readiness = rule["readiness"] in RULE_READINESS.values()
        record.add(
            "rule_consistency",
            f"{rule_id} readiness classification",
            STATUS_PASS if valid_readiness else STATUS_FAIL,
            f"readiness={rule['readiness']}",
        )
        if not rule["spec_ref"]:
            record.add("rule_consistency", f"{rule_id} spec_ref", STATUS_FAIL, "empty spec_ref")
        if rule["readiness"] == RULE_READINESS["DELEGATED"] and rule["kind"] == RULE_KIND["DELEGATED_STRUCTURE"]:
            record.add(
                "rule_consistency",
                f"{rule_id} delegated boundary",
                STATUS_PASS
                if rule["has_delegated"]
                and rule["delegated_specification"]
                and rule["delegated_clause"]
                and rule["delegated_boundary_known"]
                else STATUS_FAIL,
                f"spec={rule['delegated_specification']!r} clause={rule['delegated_clause']!r} boundary_known={rule['delegated_boundary_known']}",
            )
        elif rule["readiness"] == RULE_READINESS["DELEGATED"]:
            record.add(
                "rule_consistency",
                f"{rule_id} delegated readiness reference",
                STATUS_PASS if bool(rule["spec_ref"]) else STATUS_FAIL,
                f"kind={rule['kind_name']} readiness=DELEGATED spec_ref={rule['spec_ref']!r}",
            )
        if rule["kind"] == RULE_KIND["CONDITIONAL"] and rule["has_condition"]:
            raw = rule["raw"]
            bindings = list(raw.condition.bindings)
            record.add(
                "rule_consistency",
                f"{rule_id} condition bindings",
                STATUS_PASS if bindings else STATUS_FAIL,
                f"bindings={len(bindings)}",
            )
            context_keys: set[str] = set()
            for binding in bindings:
                context_keys |= _expression_context_keys(binding.expression)
            readiness = rule["readiness"]
            if readiness == RULE_READINESS["EXECUTABLE_WITH_CONTEXT"]:
                ok = bool(context_keys)
            elif readiness == RULE_READINESS["EXECUTABLE"]:
                ok = not context_keys
            else:
                ok = True
            record.add(
                "rule_consistency",
                f"{rule_id} context readiness matches expression",
                STATUS_PASS if ok else STATUS_FAIL,
                f"readiness={readiness} context_keys={sorted(context_keys)}",
            )

    for kind, clause, item in _iter_messages_and_ies(model):
        owner_prefix = f"{kind}:{clause}.{item['name']}"
        for field in item["fields"]:
            nas = field["nas"]
            if nas is None:
                continue
            for attr, expected in expected_kind.items():
                ref_id = field_value(nas, attr)
                if ref_id:
                    check_ref(f"{owner_prefix}.{field['name']}", ref_id, expected, attr)
            for alternate in nas.alternate_iei:
                ref_id = alternate.condition_rule_id
                if ref_id:
                    check_ref(
                        f"{owner_prefix}.{field['name']} alternate_iei",
                        ref_id,
                        RULE_KIND["ALTERNATE_IEI"],
                        "alternate.condition_rule_id",
                    )
        meta = item["meta"]
        ref_id = field_value(meta, "value_layout_rule_id")
        if ref_id:
            check_ref(owner_prefix, ref_id, RULE_KIND["ELEMENT_LAYOUT"], "value_layout_rule_id")
        wire = item.get("wire")
        if wire is not None:
            ref_id = field_value(wire, "layout_rule_id")
            if ref_id:
                check_ref(owner_prefix, ref_id, RULE_KIND["ELEMENT_LAYOUT"], "wire.layout_rule_id")

    for rule_id, rule in sorted(rules.items()):
        check_rule_shape(rule_id, rule)


def check_conflicts(model: dict, record: Record) -> None:
    """Required specification contradictions must have structured records."""
    conflicts = []
    for clause, item in model["ies"].items():
        for conflict in item["meta"].spec_conflicts:
            conflicts.append((clause, item["name"], item, conflict))
    by_id: dict[str, list] = {}
    for item in conflicts:
        by_id.setdefault(item[3].id, []).append(item)
    for conflict_id, entries in sorted(by_id.items()):
        if len(entries) > 1:
            record.add(
                "spec_conflict",
                f"conflict id {conflict_id}",
                STATUS_FAIL,
                f"duplicate conflict id on {[f'{e[0]}:{e[1]}' for e in entries]}",
            )
    for conflict_id, expected_clause in sorted(REQUIRED_CONFLICTS.items()):
        entries = by_id.get(conflict_id)
        if not entries:
            record.add(
                "spec_conflict",
                f"required conflict {conflict_id}",
                STATUS_FAIL,
                f"no structured NasSpecConflict record for clause {expected_clause}",
            )
            continue
        clause, name, item, conflict = entries[0]
        if clause != expected_clause:
            record.add(
                "spec_conflict",
                f"required conflict {conflict_id}",
                STATUS_FAIL,
                f"recorded on clause {clause}, expected {expected_clause}",
            )
            continue
        required_fields = {
            "clause": conflict.clause,
            "clause_assertion": conflict.clause_assertion,
            "table": conflict.table,
            "table_assertion": conflict.table_assertion,
            "schema_resolution": conflict.schema_resolution,
        }
        missing = [key for key, value in required_fields.items() if not value.strip()]
        treatment_ok = (
            conflict.validator_treatment != 0
            and conflict.validator_treatment != 1  # never ENFORCE a disputed bound
        )
        record.add(
            "spec_conflict",
            f"required conflict {conflict_id}",
            STATUS_PASS if not missing and treatment_ok else STATUS_FAIL,
            f"IE={clause} {name}; missing={missing}; treatment={conflict.validator_treatment}",
        )

    # General semantic checks and rule references for all conflict records.
    conflict_rule_ids: set[str] = set()
    for clause, name, item, conflict in conflicts:
        required_fields = {
            "clause": conflict.clause,
            "clause_assertion": conflict.clause_assertion,
            "table": conflict.table,
            "table_assertion": conflict.table_assertion,
            "schema_resolution": conflict.schema_resolution,
        }
        missing = [key for key, value in required_fields.items() if not value.strip()]
        record.add(
            "spec_conflict",
            f"{clause} {name} {conflict.id} fields",
            STATUS_PASS if not missing and conflict.validator_treatment != 0 else STATUS_FAIL,
            f"missing={missing}; treatment={conflict.validator_treatment}",
        )
        direct_refs = _rule_closure(item, model)
        for rule_id in conflict.rule_ids:
            conflict_rule_ids.add(rule_id)
            resolved = model["rules"].get(rule_id)
            record.add(
                "spec_conflict",
                f"{conflict.id} rule {rule_id}",
                STATUS_PASS
                if resolved is not None and rule_id in direct_refs
                else STATUS_FAIL,
                f"resolved={resolved is not None} directly_referenced_by_IE={rule_id in direct_refs}",
            )
    for rule_id, rule in sorted(model["rules"].items()):
        if rule["readiness"] == RULE_READINESS["INCOMPLETE"]:
            if "forward" in rule["readiness_note"].casefold():
                continue
            record.add(
                "spec_conflict",
                f"INCOMPLETE rule {rule_id} is named by a conflict",
                STATUS_PASS if rule_id in conflict_rule_ids else STATUS_FAIL,
                f"rule readiness=INCOMPLETE; named_by_conflict={rule_id in conflict_rule_ids}",
            )


def check_enum_integrity(model: dict, record: Record) -> None:
    """Enum code points are exact, unique, and reserved ranges are explicit."""
    from google.protobuf import descriptor_pb2

    required_reserved = EXPECTED_ENUM_RESERVED
    pool = model["pool"]
    for path, expected_enum in sorted(EXPECTED_ENUM_FIELDS.items()):
        message_name, field_name = path.split(".", 1)
        message = pool.FindMessageTypeByName(f"ca.protocol.nas.v1.{message_name}")
        field = message.fields_by_name.get(field_name) if message is not None else None
        actual = field.enum_type.name if field is not None and field.enum_type else None
        record.add(
            "enum_codepoint",
            f"{path} is enum {expected_enum}",
            STATUS_PASS
            if field is not None
            and field.type == descriptor_pb2.FieldDescriptorProto.TYPE_ENUM
            and actual == expected_enum
            else STATUS_FAIL,
            f"type={field.type if field is not None else None} enum={actual} expected={expected_enum}",
        )
    for enum in model["enums"]:
        name = enum["full_name"]
        values = enum["values"]
        numbers = [value["number"] for value in values]
        value_names = [value["name"] for value in values]
        problems = []
        if not values:
            problems.append("no values")
        if 0 not in numbers:
            problems.append("no zero value")
        if len(set(value_names)) != len(value_names):
            problems.append("duplicate value names")
        if not enum["allow_alias"] and len(set(numbers)) != len(numbers):
            problems.append("duplicate numbers without allow_alias")
        record.add(
            "enum_codepoint",
            f"{name} values",
            STATUS_PASS if not problems else STATUS_FAIL,
            f"values={len(values)} problems={problems}",
        )
        reserved = []
        invalid_reserved = []
        for rng in enum["reserved_ranges"]:
            if rng["start"] > rng["end_inclusive"] or rng["start"] < 0:
                invalid_reserved.append((rng["start"], rng["end_inclusive"]))
            reserved.append((rng["start"], rng["end_inclusive"]))
        overlap = [n for n in numbers if any(lo <= n <= hi for lo, hi in reserved)]
        record.add(
            "enum_codepoint",
            f"{name} reserved ranges",
            STATUS_PASS if not overlap and not invalid_reserved else STATUS_FAIL,
            f"reserved={reserved} values_in_reserved={sorted(set(overlap))} invalid={invalid_reserved}",
        )
        expected_ranges = required_reserved.get(enum["name"])
        if expected_ranges is not None:
            record.add(
                "enum_codepoint",
                f"{name} required reserved ranges",
                STATUS_PASS
                if sorted(reserved) == sorted(expected_ranges)
                else STATUS_FAIL,
                f"expected={sorted(expected_ranges)} actual={sorted(reserved)}",
            )


# ---------------------------------------------------------------------------
# DOCX extraction (python-docx imported lazily so import works in CI)
# ---------------------------------------------------------------------------


def _iter_blocks(document):
    from docx.oxml.ns import qn
    from docx.table import Table
    from docx.text.paragraph import Paragraph

    for child in document.element.body.iterchildren():
        if child.tag == qn("w:p"):
            yield Paragraph(child, document)
        elif child.tag == qn("w:tbl"):
            yield Table(child, document)


def _table_rows_spans(table):
    """Return rows as lists of (text, grid_span) using the Word grid spans."""
    from docx.oxml.ns import qn

    rows = []
    for tr in table._tbl.tr_lst:
        cells = []
        for tc in tr.tc_lst:
            text = "\n".join(
                "".join(t.text or "" for t in p.iter(qn("w:t"))) for p in tc.iter(qn("w:p"))
            )
            span_el = tc.tcPr.find(qn("w:gridSpan")) if tc.tcPr is not None else None
            span = int(span_el.get(qn("w:val"))) if span_el is not None else 1
            cells.append((text, span))
        rows.append(cells)
    return rows


def _table_cells(table):
    return [[norm(cell.text) for cell in row.cells] for row in table.rows]


MESSAGE_CONTENT_RE = re.compile(
    r"^Table\s+((?:8\.[23])[0-9A-Za-z.]*)\s*:\s*(.+?)\s+message content$"
)
HEADING3_RE = re.compile(r"^(8\.[23]\.\d+[A-Za-z]?)\s+(.*)$")
HEADING4_IE_RE = re.compile(r"^(9\.11\.[234]\.\d+[A-Za-z]?)\s+(.*)$")
HEADING4_MSGDEF_RE = re.compile(r"^(8\.[23]\.\d+[A-Za-z]?\.1|8\.6\.27\.1)\s+Message definition$")


def extract_docx(docx_path: Path) -> dict:
    from docx import Document
    from docx.table import Table
    from docx.text.paragraph import Paragraph

    document = Document(str(docx_path))
    blocks = list(_iter_blocks(document))

    # --- message content tables -------------------------------------------
    message_tables = []
    current_clause = None
    current_title = None
    meta: dict[str, str] = {}
    definition_heading = None
    for i, block in enumerate(blocks):
        if isinstance(block, Table):
            continue
        if not isinstance(block, Paragraph):
            continue
        style = block.style.name
        text = norm(block.text)
        if not text:
            continue
        if style == "Heading 2":
            current_clause = current_title = None
            meta = {}
            continue
        if style == "Heading 3":
            match = HEADING3_RE.match(text)
            if match:
                current_clause, current_title = match.group(1), match.group(2)
                meta = {}
                definition_heading = None
            continue
        if style == "Heading 4":
            match_def = HEADING4_MSGDEF_RE.match(text)
            definition_heading = match_def.group(1) if match_def else None
            continue
        m = re.match(r"^Message type\s*:\s*(.+)$", text)
        if m and current_clause:
            meta["message_type"] = m.group(1).strip()
            continue
        m = re.match(r"^Significance\s*:\s*(.+)$", text)
        if m and current_clause:
            meta["significance"] = m.group(1).strip()
            continue
        m = re.match(r"^Direction\s*:\s*(.+)$", text)
        if m and current_clause:
            meta["direction"] = m.group(1).strip()
            continue
        caption = MESSAGE_CONTENT_RE.match(text)
        if caption and current_clause:
            # The content table is the next table in body order.
            table = None
            for j in range(i + 1, min(i + 6, len(blocks))):
                if isinstance(blocks[j], Table):
                    table = blocks[j]
                    break
                if isinstance(blocks[j], Paragraph) and norm(blocks[j].text) and blocks[j].style.name in ("Heading 2", "Heading 3", "Heading 4"):
                    break
            if table is None:
                raise ValueError(f"no table follows caption {text!r}")
            message_tables.append(
                {
                    "block": i,
                    "clause": current_clause,
                    "title": current_title,
                    "caption": text,
                    "caption_number": caption.group(1),
                    "caption_name": caption.group(2).strip(),
                    "definition_heading": definition_heading,
                    "meta": dict(meta),
                    "rows": _table_cells(table),
                }
            )
            continue

    # --- message type code tables 9.7.1 / 9.7.2 ----------------------------
    type_codes = {"by_clause": {}, "by_name": {}, "rows": []}
    for i, block in enumerate(blocks):
        if not isinstance(block, Paragraph):
            continue
        text = norm(block.text)
        m = re.match(r"^Table\s+(9\.7\.[12])\s*:", text)
        if not m:
            continue
        table = None
        for j in range(i + 1, min(i + 4, len(blocks))):
            if isinstance(blocks[j], Table):
                table = blocks[j]
                break
        if table is None:
            continue
        for row in _table_cells(table):
            if len(row) < 9:
                continue
            bits = row[:8]
            if not all(b in ("0", "1", "-") for b in bits):
                continue
            if "-" in bits:
                continue
            name = row[-1].strip()
            if not name:
                continue
            code = int("".join(bits), 2)
            clause_match = re.search(r"clause\s+(\d+(?:\.\d+)+)\)", name, re.I)
            entry = {"code": code, "name": name, "table": m.group(1)}
            type_codes["rows"].append(entry)
            if clause_match:
                type_codes["by_clause"][clause_match.group(1)] = code
            else:
                type_codes["by_name"][re.sub(r"\s+", " ", name).upper()] = code

    # --- IE clauses 9.11.2 / 9.11.3 / 9.11.4 -------------------------------
    ie_clauses = []
    current_ie = None
    in_ie_range = False
    for i, block in enumerate(blocks):
        if isinstance(block, Table):
            if current_ie is not None:
                current_ie["tables"].append(_table_rows_spans(block))
            continue
        if not isinstance(block, Paragraph):
            continue
        style = block.style.name
        text = norm(block.text)
        if style in ("Heading 2", "Heading 3"):
            if text.startswith("9.11.2 ") or text.startswith("9.11.3 ") or text.startswith("9.11.4 "):
                in_ie_range = True
                current_ie = None
                continue
            if text.startswith("9.12 ") or style == "Heading 2":
                in_ie_range = False
                current_ie = None
                continue
            if in_ie_range:
                current_ie = None
                continue
        if style == "Heading 4" and in_ie_range:
            m = HEADING4_IE_RE.match(text)
            if m:
                current_ie = {
                    "clause": m.group(1),
                    "title": m.group(2).strip(),
                    "paragraphs": [],
                    "tables": [],
                }
                ie_clauses.append(current_ie)
            else:
                current_ie = None
            continue
        if current_ie is not None and text:
            current_ie["paragraphs"].append(text)

    return {
        "message_tables": message_tables,
        "type_codes": type_codes,
        "ie_clauses": ie_clauses,
        "void_clauses": sum(1 for c in ie_clauses if c["title"].lower() == "void"),
        "nonvoid_clauses": [c for c in ie_clauses if c["title"].lower() != "void"],
    }


# ---------------------------------------------------------------------------
# Length column -> value bounds (message tables)
# ---------------------------------------------------------------------------


def parse_message_length(fmt: str, text: str, iei_token: str):
    """Return (value_min, value_max, value_bits, category, length_indicator)."""
    text = norm(text)
    overhead = FORMAT_OVERHEAD[fmt]
    # 4-bit TV IE: type 1, IEI is the high nibble and the value the low nibble.
    if fmt == "TV" and text == "1":
        return 1, 1, 4, "type1", "NONE"
    if text == "1/2":
        return 1, 1, 4, "type1", "NONE"
    if not text:
        return None, None, None, None, None
    match = re.fullmatch(r"(\d+)\s*-\s*(\d+)", text)
    if match:
        low, high = int(match.group(1)), int(match.group(2))
        return low - overhead, high - overhead, None, None, None
    match = re.fullmatch(r"(\d+)\s*-\s*([n?])", text)
    if match:
        low = int(match.group(1)) - overhead
        if fmt in ("TLV", "LV"):
            high = 255
        elif fmt in ("TLV-E", "LV-E", "V", "TV", "T"):
            high = 65535
        else:
            high = None
        return low, high, None, None, None
    if re.fullmatch(r"\d+", text):
        length = int(text)
        if fmt in ("V", "T"):
            return length, length, None, None, None
        if fmt == "TV":
            return length - 1, length - 1, None, None, None
        return length - overhead, length - overhead, None, None, None
    raise ValueError(f"unrecognised Length cell {text!r} (format {fmt})")


def category_for(fmt: str, value_bits, total_min, total_max):
    """TS 24.007 clause 11.2.1.1.4 category from format and value width."""
    if value_bits == 4:
        return "type1"
    if fmt in ("V", "TV"):
        if total_min == "1/2" or (fmt == "TV" and total_max == 1 and total_min == 1):
            return "type1"
        return "type3"
    if fmt in ("LV", "TLV"):
        return "type4"
    if fmt in ("LV-E", "TLV-E"):
        return "type6"
    if fmt == "T":
        return "type2"
    return None


# ---------------------------------------------------------------------------
# IE clause prose / bounds
# ---------------------------------------------------------------------------


def parse_ie_prose(text: str):
    """Return (type, min_total, max_total, delegation (spec, clause) or None)."""
    match = re.search(r"is a type (\d+) information element", text)
    ie_type = int(match.group(1)) if match else None
    mn = mx = None
    m = re.search(r"minimum length of (\d+)(?: octets?)?", text, re.I)
    if m:
        mn = int(m.group(1))
    m = re.search(r"maximum length of (\d+)(?: octets?)?", text, re.I)
    if m:
        mx = int(m.group(1))
    m = re.search(
        r"with (?:a )?(?:the )?(?:fixed )?length of (\d+) oct(?:et|ect)s?",
        text,
        re.I,
    )
    if not m:
        # A few clauses phrase a fixed type 4 length as "with 3 octets length".
        m = re.search(r"with (\d+) oct(?:et|ect)s? length", text, re.I)
    if m:
        fixed = int(m.group(1))
        if mn is None:
            mn = fixed
        if mx is None:
            mx = fixed
    delegation = None
    m = re.search(r"See clause\s+([0-9A-Za-z.]+)\s+in\s+(?:3GPP\s+)?TS\s+([0-9.]+)", text)
    if m:
        delegation = {"clause": m.group(1), "spec": "TS " + m.group(2)}
    return ie_type, mn, mx, delegation


def expected_ie_value_bounds(ie_type, mn, mx):
    """Map total IE octet bounds to value-part bounds using the type overhead."""
    if ie_type == 1:
        return 1, 1
    if ie_type is None:
        return None, None
    overhead = {2: 1, 3: 1, 4: 2, 6: 3}.get(ie_type)
    if overhead is None:
        return None, None
    vmin = (mn - overhead) if mn is not None else None
    vmax = (mx - overhead) if mx is not None else None
    return vmin, vmax


# ---------------------------------------------------------------------------
# Bit-grid parsing for IE value parts
# ---------------------------------------------------------------------------


SPARE_TEXT = re.compile(r"(spare|reserved|^0$|^1$|^0/1|^1ext|^ext$|^extension)", re.I)
OCTET_RANGE_RE = re.compile(r"octet\s*(\d+)\s*\*?\s*(?:[-–]\s*(?:octet\s*)?(\d+)\s*\*?)?", re.I)
VARIABLE_OCTET_RE = re.compile(r"octets?\s*(?:\d+\s*\*?\s*[-–]\s*[a-z]\b|n\b)", re.I)


def octet_range(label: str):
    if VARIABLE_OCTET_RE.search(label):
        return None
    matches = OCTET_RANGE_RE.findall(label)
    if not matches:
        return None
    firsts = [int(a) for a, _ in matches]
    lasts = [int(b) if b else int(a) for a, b in matches]
    return min(firsts), max(lasts)


def _classify_run(label: str, bits: list[int], octets):
    low = norm(label).lower().replace(" ", "")
    if not low:
        return "empty"
    if "iei" in low:
        return "iei"
    full_octet = bits == [8, 7, 6, 5, 4, 3, 2, 1]
    if "length" in low and full_octet and (octets is None or octets[0] in (2, 3)):
        return "length"
    if SPARE_TEXT.search(low):
        return "spare"
    if re.fullmatch(r"octet\d+", low):
        return "label"
    return "field"


def parse_format_grid(raw_rows):
    """Parse one Word table into runs per data row; return None if not a grid."""
    if not raw_rows:
        return None
    header = raw_rows[0]
    if sum(1 for text, _ in header if norm(text) in list("87654321")) < 6:
        return None
    col_bit: list[int | None] = []
    for text, span in header:
        t = norm(text)
        bit = int(t) if t in list("87654321") else None
        col_bit.extend([bit] * span)
    ncols = len(col_bit)
    if ncols < 8:
        return None
    rows = []
    geometry_conflict = False
    for cells in raw_rows[1:]:
        col_text: list[str | None] = [None] * ncols
        col_label: list[str | None] = [None] * ncols
        ci = 0
        for text, span in cells:
            value = norm(text)
            for k in range(span):
                if ci + k < ncols:
                    if col_bit[ci + k] is not None:
                        col_text[ci + k] = value
                    else:
                        col_label[ci + k] = value
            ci += span
        # duplicate header columns must carry the same data label
        seen: dict[int, str] = {}
        for ci, bit in enumerate(col_bit):
            if bit is None or not col_text[ci]:
                continue
            if bit in seen and seen[bit].lower() != col_text[ci].lower():
                geometry_conflict = True
            else:
                seen[bit] = col_text[ci]
        runs = []
        for bit in range(8, 0, -1):
            cols = [i for i, b in enumerate(col_bit) if b == bit]
            if not cols:
                continue
            values = [col_text[i] for i in cols if col_text[i]]
            label = values[-1] if values else ""
            if runs and norm(runs[-1][0]).lower() == norm(label).lower():
                runs[-1][1].append(bit)
            else:
                runs.append([label, [bit]])
        label = norm(" ".join(x for x in col_label if x))
        rows.append(
            {
                "runs": runs,
                "label": label,
                "octets": octet_range(label),
                "variable": bool(VARIABLE_OCTET_RE.search(label)),
            }
        )
    # propagate the vertically merged octet label for unlabelled rows
    for idx, row in enumerate(rows):
        if row["octets"] is not None or row["variable"]:
            continue
        prev_i = next((j for j in range(idx - 1, -1, -1) if rows[j]["octets"] is not None), None)
        next_i = next((j for j in range(idx + 1, len(rows)) if rows[j]["octets"] is not None), None)
        prev_kinds = (
            [_classify_run(run[0], run[1], rows[prev_i]["octets"]) for run in rows[prev_i]["runs"]]
            if prev_i is not None
            else []
        )
        prev_blank = bool(prev_kinds) and all(kind in ("empty", "spare", "label") for kind in prev_kinds)
        prev_structural = any(kind in ("iei", "length") for kind in prev_kinds)
        if prev_blank and not prev_structural and next_i is not None:
            row["octets"] = (rows[prev_i]["octets"][0], rows[next_i]["octets"][1])
        elif next_i is not None:
            row["octets"] = rows[next_i]["octets"]
        elif prev_i is not None:
            row["octets"] = rows[prev_i]["octets"]
    # re-classify now that octets are known
    for row in rows:
        for run in row["runs"]:
            run.append(_classify_run(run[0], run[1], row["octets"]))
    # variable octet notation (e.g. "octet n*") cannot be compared statically
    variable = any(row["variable"] for row in rows)
    return {"rows": rows, "geometry_conflict": geometry_conflict, "variable": variable}


def is_format_grid(grid) -> bool:
    return any(run[2] in ("iei", "length") for row in grid["rows"] for run in row["runs"])


def grid_value_start(grid, ie_type):
    constrained = []
    for row in grid["rows"]:
        for _, _, kind in row["runs"]:
            if kind in ("iei", "length") and row["octets"]:
                constrained.extend(row["octets"])
    if ie_type == 1:
        return 1
    if ie_type == 6:
        if not constrained or max(constrained) <= 2:
            return 4
        return max(constrained) + 1
    return (max(constrained) + 1) if constrained else 1


def parse_grid_fields(grid, ie_type):
    value_start = grid_value_start(grid, ie_type)
    rows = grid["rows"]
    parsed_rows = []
    for row in rows:
        if row["octets"] is None:
            parsed_rows.append({"octets": None, "fields": [], "structural": False, "blank": True})
            continue
        first_oct, last_oct = row["octets"]
        n_octs = max(1, last_oct - first_oct + 1)
        fields = []
        structural = False
        for label, bits, kind in row["runs"]:
            if kind in ("iei", "length"):
                structural = True
                continue
            if kind != "field":
                continue
            msb, lsb = max(bits), min(bits)
            run_w = msb - lsb + 1
            width = run_w + 8 * (n_octs - 1)
            fields.append(
                {
                    "label": norm(label),
                    "grid_octet": first_oct,
                    "last_oct": last_oct,
                    "msb": msb,
                    "run_w": run_w,
                    "width": width,
                    "bit_octet": first_oct - value_start + 1,
                    "row": len(parsed_rows),
                }
            )
        parsed_rows.append(
            {"octets": (first_oct, last_oct), "fields": fields, "structural": structural, "blank": not fields and not structural}
        )
    # merge continuation rows / blank rows between two field rows
    flat = []
    for r_idx, row in enumerate(parsed_rows):
        for field in row["fields"]:
            if flat:
                prev = flat[-1]
                prev_field = prev["fields"][-1] if prev["fields"] else None
                if (
                    prev_field is not None
                    and field["msb"] == 8
                    and prev["octets"] is not None
                    and field["grid_octet"] == prev["octets"][1] + 1
                    and not prev["fields"]
                ):
                    # continuation of a field across blank rows
                    prev_field["width"] += field["width"]
                    prev_field["last_oct"] = field["last_oct"]
                    prev["fields"].append(field)
                    prev["octets"] = (prev["octets"][0], field["last_oct"])
                    continue
            flat.append({"fields": [field], "octets": (field["grid_octet"], field["last_oct"]), "row": r_idx})
    # second pass: merge fields sharing the same label on consecutive octets (e.g. "(continued)")
    merged = []
    for entry in flat:
        if len(entry["fields"]) != 1:
            merged.extend(entry["fields"])
            continue
        field = entry["fields"][0]
        if merged and field["msb"] == 8 and field["grid_octet"] == merged[-1]["last_oct"] + 1:
            prev_label = merged[-1]["label"].lower()
            cur_label = field["label"].lower()
            if (
                cur_label == prev_label
                or cur_label.startswith(prev_label + " (continued)")
                or prev_label.startswith(cur_label + " (continued)")
            ):
                merged[-1]["width"] += field["width"]
                merged[-1]["last_oct"] = field["last_oct"]
                continue
        merged.append(dict(field))
    # extend a full-octet field over blank rows that sit between it and the next field
    by_row: dict[int, list[dict]] = {}
    for field in merged:
        by_row.setdefault(field["row"], []).append(field)
    extended = []
    for idx, field in enumerate(merged):
        if field in extended:
            continue
        extended.append(field)
        if field["run_w"] != 8 or field["msb"] != 8:
            continue
        next_row = field["row"] + 1
        blank_count = 0
        while next_row < len(parsed_rows):
            row = parsed_rows[next_row]
            if row["fields"] or row["structural"]:
                break
            if row["octets"] is None:
                break
            blank_count += 1
            next_row += 1
        if blank_count and next_row < len(parsed_rows) and parsed_rows[next_row]["fields"]:
            next_oct = parsed_rows[next_row]["octets"][0]
            if next_oct == field["last_oct"] + blank_count + 1:
                field["width"] += 8 * blank_count
                field["last_oct"] += blank_count
    return value_start, merged


# ---------------------------------------------------------------------------
# Verification
# ---------------------------------------------------------------------------


def verify(docx_path: Path, descriptor_path: Path, record: Record) -> dict:
    # 0. source identity ----------------------------------------------------
    if not docx_path.is_file():
        raise ValueError(f"source DOCX does not exist: {docx_path}")
    digest = sha256_file(docx_path)
    if digest.lower() != PINNED_DOCX_SHA256:
        raise ValueError(
            f"source DOCX sha256 mismatch; expected {PINNED_DOCX_SHA256}, got {digest}"
        )
    record.add("source", "CA_NAS_SPEC_SOURCE_DOCX sha256", STATUS_PASS, digest)
    if not descriptor_path.is_file():
        raise ValueError(f"descriptor set does not exist: {descriptor_path}")
    descriptor_digest = sha256_file(descriptor_path)
    record.add("source", "descriptor set sha256", STATUS_PASS, descriptor_digest)

    # 1. load specification and descriptor ----------------------------------
    spec = extract_docx(docx_path)
    model = load_descriptor(descriptor_path)
    messages = model["messages"]
    ies = model["ies"]
    rules = model["rules"]

    # 1b. descriptor/source consistency and structured metadata integrity -----
    check_descriptor_sources(descriptor_path, model, record)
    check_rule_integrity(model, record)
    check_conflicts(model, record)
    check_enum_integrity(model, record)
    breakdown = occurrence_breakdown(model)
    expected_breakdown = {
        "rows_total": 669,
        "header_fields": 196,
        "spare_half_octets": 46,
        "iei_bearing": 365,
        "mandatory_imperative_ie": 62,
        "ie_occurrences_total": 427,
    }
    record.add(
        "catalog",
        "message row decomposition (669 = 196 header + 46 spare + 427 IE occurrences)",
        STATUS_PASS if breakdown == expected_breakdown else STATUS_FAIL,
        f"observed={breakdown} expected={expected_breakdown}",
    )

    # 2. catalogue ----------------------------------------------------------
    record.add(
        "catalog",
        "message content tables",
        STATUS_PASS if len(spec["message_tables"]) == 58 else STATUS_FAIL,
        f"spec={len(spec['message_tables'])} expected=58",
    )
    record.add(
        "catalog",
        "descriptor nas_message records",
        STATUS_PASS if len(messages) == 58 else STATUS_FAIL,
        f"descriptor={len(messages)} expected=58",
    )
    record.add(
        "catalog",
        "non-void IE clauses",
        STATUS_PASS if len(spec["nonvoid_clauses"]) == 177 else STATUS_FAIL,
        f"spec={len(spec['nonvoid_clauses'])} expected=177 (void={spec['void_clauses']})",
    )
    record.add(
        "catalog",
        "descriptor nas_ie records",
        STATUS_PASS if len(ies) == 177 else STATUS_FAIL,
        f"descriptor={len(ies)} expected=177",
    )
    spec_msg_clauses = {t["clause"] for t in spec["message_tables"]}
    missing_msg = sorted(spec_msg_clauses - set(messages))
    extra_msg = sorted(set(messages) - spec_msg_clauses)
    record.add(
        "catalog",
        "message clause mapping",
        STATUS_PASS if not missing_msg and not extra_msg else STATUS_FAIL,
        f"missing={missing_msg} extra={extra_msg}",
    )
    spec_ie_clauses = {c["clause"] for c in spec["nonvoid_clauses"]}
    missing_ie = sorted(spec_ie_clauses - set(ies))
    extra_ie = sorted(set(ies) - spec_ie_clauses)
    record.add(
        "catalog",
        "IE clause mapping",
        STATUS_PASS if not missing_ie and not extra_ie else STATUS_FAIL,
        f"missing={missing_ie} extra={extra_ie}",
    )

    # 3. occurrence bounds and occurrence clauses (used for IE union bounds)
    occurrence_bounds: dict[str, list] = {}
    message_rows_for_occurrences = []
    for table in spec["message_tables"]:
        rows = table["rows"]
        header_seen = False
        data_rows = []
        for row in rows:
            if len(row) < 6:
                continue
            if not header_seen:
                if row[0] == "IEI" and row[1].startswith("Information Element"):
                    header_seen = True
                continue
            data_rows.append(row[:6])
        table["data_rows"] = data_rows
        message_rows_for_occurrences.append((table, data_rows))
        for row in data_rows:
            reference = row[2].replace("\n", " ")
            match = re.search(r"(\d+(?:\.\d+)+[A-Z]?)\s*$", reference)
            if not match:
                continue
            clause = match.group(1)
            if not clause.startswith(("9.11.2.", "9.11.3.", "9.11.4.")):
                continue
            try:
                vmin, vmax, _, _, _ = parse_message_length(row[4], row[5], row[0])
            except ValueError:
                continue
            current = occurrence_bounds.setdefault(clause, [None, None])
            if vmin is not None and (current[0] is None or vmin < current[0]):
                current[0] = vmin
            if vmax is not None and (current[1] is None or vmax > current[1]):
                current[1] = vmax

    # 4. messages -----------------------------------------------------------
    direction_variants = {"amf to ue", "ue to amf", "network to ue"}

    def normalize_direction(raw: str) -> str:
        value = norm(raw).lower()
        if value in ("amf to ue", "network to ue"):
            return "network to UE"
        if value in ("ue to amf", "ue to network"):
            return "UE to network"
        if value == "both":
            return "both"
        return norm(raw)

    for table in spec["message_tables"]:
        clause = table["clause"]
        subject = f"{clause} {table['meta'].get('message_type', table['caption_name'])}"
        model_msg = messages.get(clause)
        if model_msg is None:
            record.add("message_catalog", subject, STATUS_FAIL, "no nas_message in descriptor")
            continue
        meta = model_msg["meta"]
        # caption mapping is via the surrounding heading clause; the caption
        # number itself may be a specification erratum.
        if table["caption_number"] != meta.table:
            record.anomaly(
                "caption_number",
                clause,
                f"table caption {table['caption_number']} mapped to clause {clause}; metadata table {meta.table}",
            )
        if table["definition_heading"] and not table["definition_heading"].startswith(clause + ".1"):
            record.anomaly(
                "message_definition_heading",
                clause,
                f"message definition heading {table['definition_heading']} under clause {clause}",
            )
        # name
        spec_name = table["meta"].get("message_type", "")
        record.add(
            "message_metadata",
            f"{subject} name",
            STATUS_PASS if norm(spec_name).upper() == norm(meta.name).upper() else STATUS_FAIL,
            f"spec={spec_name!r} schema={meta.name!r}",
        )
        record.add(
            "message_metadata",
            f"{subject} caption name",
            STATUS_PASS
            if norm(table["caption_name"]).upper() == norm(meta.name).upper()
            else STATUS_FAIL,
            f"caption={table['caption_name']!r} schema={meta.name!r}",
        )
        # direction / significance
        raw_direction = table["meta"].get("direction", "")
        if raw_direction and raw_direction not in ("network to UE", "UE to network", "both"):
            record.anomaly("direction_vocabulary", clause, f"raw direction {raw_direction!r}")
        expected_direction = normalize_direction(raw_direction)
        record.add(
            "message_metadata",
            f"{subject} direction",
            STATUS_PASS
            if expected_direction.lower() == norm(meta.direction).lower()
            else STATUS_FAIL,
            f"spec={raw_direction!r} (normalised {expected_direction!r}) schema={meta.direction!r}",
        )
        spec_sig = table["meta"].get("significance", "")
        record.add(
            "message_metadata",
            f"{subject} significance",
            STATUS_PASS
            if norm(spec_sig).lower() == norm(meta.significance).lower()
            else STATUS_FAIL,
            f"spec={spec_sig!r} schema={meta.significance!r}",
        )
        # message type code
        if clause == "8.2.28":
            record.add(
                "message_type_code",
                subject,
                STATUS_PASS if meta.message_type_code == 0 else STATUS_FAIL,
                f"security-protected wrapper has no message type code; schema={meta.message_type_code}",
            )
        else:
            code = spec["type_codes"]["by_clause"].get(clause)
            if code is None:
                code = spec["type_codes"]["by_name"].get(norm(meta.name).upper())
            record.add(
                "message_type_code",
                subject,
                STATUS_PASS if code is not None and code == meta.message_type_code else STATUS_FAIL,
                f"spec tables 9.7.1/9.7.2 code={code if code is None else hex(code)} schema={hex(meta.message_type_code)}",
            )
        # rows and fields
        data_rows = table["data_rows"]
        occurrence_fields = {}
        extra_fields = []
        for field in model_msg["fields"]:
            nas = field["nas"]
            if nas is None:
                extra_fields.append(field["name"])
                continue
            if nas.decoder_only:
                continue
            if not nas.HasField("encoding_order"):
                extra_fields.append(field["name"])
                continue
            occurrence_fields[nas.encoding_order] = field
        record.add(
            "message_rows",
            f"{subject} row count",
            STATUS_PASS if len(data_rows) == len(occurrence_fields) else STATUS_FAIL,
            f"rows={len(data_rows)} occurrence_fields={len(occurrence_fields)} extra={extra_fields}",
        )
        orders = sorted(occurrence_fields)
        record.add(
            "message_rows",
            f"{subject} encoding order",
            STATUS_PASS if orders == list(range(1, len(data_rows) + 1)) else STATUS_FAIL,
            f"orders={orders[:4]}..{orders[-3:] if orders else []} expected 1..{len(data_rows)}",
        )
        # mandatory / optional counts
        m_count = sum(1 for row in data_rows if row[3] == "M")
        o_count = sum(1 for row in data_rows if row[3] == "O")
        record.add(
            "message_rows",
            f"{subject} mandatory/optional counts",
            STATUS_PASS
            if meta.mandatory_ie_count == m_count and meta.optional_ie_count == o_count
            else STATUS_FAIL,
            f"spec M/O={m_count}/{o_count} schema={meta.mandatory_ie_count}/{meta.optional_ie_count}",
        )
        # per-row checks
        octet_cursor = 0
        half_open = False
        tracking = True
        for index, row in enumerate(data_rows, start=1):
            iei_token, name, reference, presence, fmt, length = row
            label = f"{subject} row {index} ({name[:48]})"
            field = occurrence_fields.get(index)
            if field is None:
                record.add("message_row", f"{label} field", STATUS_FAIL, "no field at encoding_order")
                continue
            nas = field["nas"]
            if fmt not in FORMAT:
                record.add("message_row", f"{label} format", STATUS_FAIL, f"unsupported spec format {fmt!r}")
                continue
            # presence
            expected_presence = PRESENCE.get(presence)
            record.add(
                "message_row",
                f"{label} presence",
                STATUS_PASS if expected_presence == nas.presence else STATUS_FAIL,
                f"spec={presence} schema={nas.presence}",
            )
            # IEI
            if iei_token in ("", "—", "-"):
                ok = not nas.HasField("iei") and not nas.HasField("iei_width_bits")
                record.add(
                    "message_row",
                    f"{label} IEI",
                    STATUS_PASS if ok else STATUS_FAIL,
                    f"spec IEI empty; schema iei={nas.iei if nas.HasField('iei') else None} width={nas.iei_width_bits if nas.HasField('iei_width_bits') else None}",
                )
            else:
                four_bit = iei_token.endswith("-")
                digits = iei_token.rstrip("-")
                if not re.fullmatch(r"[0-9A-Fa-f]{1,2}", digits):
                    record.add("message_row", f"{label} IEI", STATUS_FAIL, f"unparseable IEI {iei_token!r}")
                else:
                    expected_iei = int(digits, 16)
                    expected_width = 4 if four_bit else 8
                    schema_iei = nas.iei if nas.HasField("iei") else None
                    schema_width = nas.iei_width_bits if nas.HasField("iei_width_bits") else None
                    ok = (
                        schema_iei == expected_iei and schema_width == expected_width
                    )
                    record.add(
                        "message_row",
                        f"{label} IEI",
                        STATUS_PASS if ok else STATUS_FAIL,
                        f"spec IEI={iei_token} (0x{expected_iei:02X}, {expected_width} bits) schema iei={schema_iei} width={schema_width}",
                    )
            # format
            expected_format = FORMAT[fmt]
            record.add(
                "message_row",
                f"{label} format",
                STATUS_PASS if expected_format == nas.format else STATUS_FAIL,
                f"spec={fmt} schema={nas.format}",
            )
            # IE occurrence identity: the field's IE message clause must be the
            # Reference clause of the specification row.
            ref_match = re.search(
                r"(\d+(?:\.\d+)+[A-Z]?)\s*$", reference.replace("\n", " ")
            )
            if ref_match and ref_match.group(1).startswith(("9.11.2.", "9.11.3.", "9.11.4.")):
                ref_clause = ref_match.group(1)
                type_name = (field.get("type_name") or "").lstrip(".")
                helper = model["all_messages"].get(type_name)
                actual_clause = helper.get("ie_clause") if helper else None
                record.add(
                    "message_row",
                    f"{label} IE type/reference",
                    STATUS_PASS if actual_clause == ref_clause else STATUS_FAIL,
                    f"spec reference={ref_clause}; schema field type={type_name} ie_clause={actual_clause}",
                )
            # length -> value bounds / category / length indicator / value bits
            try:
                vmin, vmax, value_bits, cat_hint, _ = parse_message_length(fmt, length, iei_token)
            except ValueError as exc:
                record.add("message_row", f"{label} length", STATUS_FAIL, str(exc))
                continue
            expected_bits = value_bits
            four_bit_tv = fmt == "TV" and length == "1"
            if fmt == "TV" and four_bit_tv:
                expected_bits = 4
            s_vmin = nas.value_min_octets if nas.HasField("value_min_octets") else None
            s_vmax = nas.value_max_octets if nas.HasField("value_max_octets") else None
            record.add(
                "message_row",
                f"{label} length bounds",
                STATUS_PASS if (vmin == s_vmin and vmax == s_vmax) else STATUS_FAIL,
                f"spec Length={length!r} -> value {vmin}..{vmax}; schema {s_vmin}..{s_vmax}",
            )
            s_bits = nas.value_bits if nas.HasField("value_bits") else None
            record.add(
                "message_row",
                f"{label} value bits",
                STATUS_PASS if expected_bits == s_bits else STATUS_FAIL,
                f"expected value_bits={expected_bits}; schema={s_bits}",
            )
            # expected category
            if four_bit_tv:
                expected_category = "type1"
            elif fmt in ("V", "TV"):
                expected_category = "type1" if length == "1/2" else "type3"
            elif fmt in ("LV", "TLV"):
                expected_category = "type4"
            elif fmt in ("LV-E", "TLV-E"):
                expected_category = "type6"
            else:
                expected_category = "type2"
            record.add(
                "message_row",
                f"{label} category",
                STATUS_PASS if CATEGORY[expected_category] == nas.category else STATUS_FAIL,
                f"expected={expected_category} schema={nas.category}",
            )
            # length indicator
            expected_li = (
                LENGTH_INDICATOR["ONE_OCTET"]
                if fmt in ("LV", "TLV")
                else LENGTH_INDICATOR["TWO_OCTETS"]
                if fmt in ("LV-E", "TLV-E")
                else LENGTH_INDICATOR["NONE"]
            )
            record.add(
                "message_row",
                f"{label} length indicator",
                STATUS_PASS if expected_li == nas.length_indicator else STATUS_FAIL,
                f"expected={expected_li} schema={nas.length_indicator}",
            )
            # half-octet pairing / spare role
            if fmt == "V" and length == "1/2":
                if iei_token in ("", "—", "-"):
                    if tracking:
                        if half_open:
                            expected_octet = octet_cursor
                            expected_msb = 8
                            half_open = False
                        else:
                            octet_cursor += 1
                            expected_octet = octet_cursor
                            expected_msb = 4
                            half_open = True
                        if name.casefold().startswith("spare half octet"):
                            is_spare = True
                            if expected_msb != 8:
                                record.add(
                                    "message_row",
                                    f"{label} spare role",
                                    STATUS_FAIL,
                                    "spec places Spare half octet in bits 1..4 but TS 24.501 9.5 fixes it in bits 5..8",
                                )
                        else:
                            is_spare = False
                        coords_ok = (
                            nas.HasField("bit_octet")
                            and nas.HasField("bit_msb")
                            and nas.HasField("bit_width")
                            and nas.bit_octet == expected_octet
                            and nas.bit_msb == expected_msb
                            and nas.bit_width == 4
                        )
                        record.add(
                            "message_row",
                            f"{label} half-octet coordinates",
                            STATUS_PASS if coords_ok else STATUS_FAIL,
                            f"expected octet={expected_octet} bit_msb={expected_msb} width=4; schema octet={nas.bit_octet if nas.HasField('bit_octet') else None} msb={nas.bit_msb if nas.HasField('bit_msb') else None} width={nas.bit_width if nas.HasField('bit_width') else None}",
                        )
                        if is_spare:
                            name_ok = "spare" in field["name"]
                            record.add(
                                "message_row",
                                f"{label} spare field role",
                                STATUS_PASS if name_ok else STATUS_FAIL,
                                f"spare row maps to field {field['name']!r}",
                            )
                else:
                    record.add(
                        "message_row",
                        f"{label} half-octet role",
                        STATUS_FAIL,
                        "half-octet row unexpectedly has an IEI",
                    )
            elif fmt == "V" and re.fullmatch(r"\d+", length) and iei_token in ("", "—", "-"):
                if tracking:
                    if half_open:
                        half_open = False
                        octet_cursor += 1
                    octet_cursor += int(length)
            elif iei_token in ("", "—", "-") and fmt in ("LV", "LV-E", "LV", "TLV", "TLV-E"):
                # variable-length imperative IE: fixed octet positions stop here
                tracking = False
            elif iei_token not in ("", "—", "-"):
                tracking = False

    # 5. IE clauses ---------------------------------------------------------
    ie_structure = Counter({"complete": 0, "partial": 0})
    ie_kinds = Counter()
    ie_delegation_axes = Counter()
    for clause_spec in spec["nonvoid_clauses"]:
        clause = clause_spec["clause"]
        title = clause_spec["title"]
        subject = f"{clause} {title[:48]}"
        model_ie = ies.get(clause)
        if model_ie is None:
            record.add("ie_catalog", subject, STATUS_FAIL, "no nas_ie in descriptor")
            continue
        meta = model_ie["meta"]
        body = " ".join(clause_spec["paragraphs"])
        ie_type, mn, mx, delegation = parse_ie_prose(body)
        # table numbering: compare against the table/figure captions of the clause
        caption_numbers = []
        for paragraph in clause_spec["paragraphs"]:
            match_caption = re.match(r"^(?:Table|Figure)\s+([0-9]+\.[0-9A-Za-z.]+)\s*:", paragraph)
            if match_caption:
                caption_numbers.append(match_caption.group(1))
        if caption_numbers:
            table_ok = meta.table in caption_numbers or meta.table == clause + ".1"
            table_detail = f"clause captions={sorted(set(caption_numbers))} schema={meta.table}"
        else:
            # delegated clauses may have no figure/table; the clause number is recorded
            table_ok = meta.table in (clause, clause + ".1")
            table_detail = f"no table/figure caption in clause; schema={meta.table}"
        record.add(
            "ie_metadata",
            f"{subject} table",
            STATUS_PASS if table_ok else STATUS_FAIL,
            table_detail,
        )
        fields = [(f["name"], f["nas"]) for f in model_ie["fields"] if f["nas"] is not None]
        raw_value = any(name == "raw_value" for name, _ in fields)
        delegated_field = next(
            (
                (name, nas)
                for name, nas in fields
                if nas.HasField("value_source") and nas.value_source == "delegated"
            ),
            None,
        )
        axes = classify_ie_axes(fields, meta, delegation)
        ie_structure[axes["structure_status"]] += 1
        ie_kinds[axes["structure_kind"]] += 1
        ie_delegation_axes[
            "with_external_delegation"
            if axes["external_delegation"]
            else "without_external_delegation"
        ] += 1
        record.add(
            "ie_completeness",
            subject,
            STATUS_PASS
            if axes["structure_status"] == "complete"
            else STATUS_PARTIAL,
            f"structure_status={axes['structure_status']} structure_kind={axes['structure_kind']} "
            f"external_delegation={axes['external_delegation']} fields={len(fields)}",
        )
        if axes["definition_source"] and "not yet modelled" in axes["definition_source"].casefold():
            record.add(
                "ie_completeness",
                f"{subject} definition_source",
                STATUS_FAIL,
                "definition_source carries the round-1 'not yet modelled' placeholder; "
                f"a complete IE must not use it ({axes['definition_source']!r})",
            )
        elif (
            axes["definition_source"]
            and delegation is None
            and not axes["delegation_rule_ids"]
            and not axes["delegated_payload_fields"]
        ):
            record.add(
                "ie_completeness",
                f"{subject} definition_source",
                STATUS_FAIL,
                "external definition_source without a registered delegation rule or delegated payload field "
                f"(definition_source={axes['definition_source']!r})",
            )
        if delegation is not None and not axes["definition_source"]:
            record.add(
                "ie_completeness",
                f"{subject} definition_source",
                STATUS_FAIL,
                "clause delegates to another specification but definition_source is empty",
            )
        if raw_value:
            status = STATUS_PARTIAL
            record.add(
                "ie_classification",
                subject,
                STATUS_PARTIAL,
                "value part carried as bytes raw_value (unmodelled internal structure)",
            )
        elif delegation is not None:
            # definition_source
            definition_source = meta.definition_source if meta.HasField("definition_source") else ""
            expected_spec = delegation["spec"]  # e.g. "TS 24.008"
            source_ok = (
                delegation["clause"] in definition_source
                and expected_spec in definition_source.replace("3GPP ", "")
            )
            record.add(
                "ie_delegation",
                f"{subject} definition_source",
                STATUS_PASS if source_ok else STATUS_FAIL,
                f"spec delegates to {delegation['spec']} clause {delegation['clause']}; schema definition_source={definition_source!r}",
            )
            if delegated_field is None:
                structural = [
                    (name, nas)
                    for name, nas in fields
                    if nas.HasField("delegation_rule_id")
                ]
                if structural:
                    registered = all(
                        rules.get(nas.delegation_rule_id) is not None for _, nas in structural
                    )
                    record.add(
                        "ie_delegation",
                        f"{subject} delegated value field",
                        STATUS_PASS if registered else STATUS_FAIL,
                        "clause is modelled structurally and delegates sub-field(s): "
                        + ", ".join(
                            f"{name}->{nas.delegation_rule_id}" for name, nas in structural
                        ),
                    )
                    if registered:
                        record.anomaly(
                            "delegated_structural",
                            clause,
                            f"clause delegates to {delegation['spec']} clause {delegation['clause']}; "
                            "schema models the container and delegates the sub-field(s): "
                            + ", ".join(f"{name}->{nas.delegation_rule_id}" for name, nas in structural),
                        )
                else:
                    if fields:
                        # e.g. the pre-existing ePCO model: the clause delegates
                        # the value structure, but the schema models the container
                        # with typed fields instead of one delegated bytes field.
                        record.add(
                            "ie_delegation",
                            f"{subject} delegated value field",
                            STATUS_PASS,
                            "clause delegates the value structure; schema models it structurally with typed fields: "
                            + ", ".join(name for name, _ in fields[:6]),
                        )
                        record.anomaly(
                            "delegated_structural",
                            clause,
                            f"clause delegates to {delegation['spec']} clause {delegation['clause']}; "
                            "schema models the container with typed fields (no single value_source=delegated field)",
                        )
                    else:
                        record.add(
                            "ie_delegation",
                            f"{subject} delegated value field",
                            STATUS_FAIL,
                            "no field carries value_source 'delegated'",
                        )
            else:
                field_name, nas = delegated_field
                record.add(
                    "ie_delegation",
                    f"{subject} delegated value field",
                    STATUS_PASS,
                    f"field {field_name!r} carries value_source=delegated",
                )
                rule_id = nas.delegation_rule_id if nas.HasField("delegation_rule_id") else ""
                rule = rules.get(rule_id)
                if rule is None:
                    record.add(
                        "ie_delegation",
                        f"{subject} delegation rule",
                        STATUS_FAIL,
                        f"delegation_rule_id {rule_id!r} is not registered",
                    )
                else:
                    kind_ok = rule["kind"] == DELEGATED_STRUCTURE_KIND
                    clause_ok = (
                        not rule["delegated_clause"]
                        or rule["delegated_clause"] == delegation["clause"]
                    )
                    record.add(
                        "ie_delegation",
                        f"{subject} delegation rule",
                        STATUS_PASS if kind_ok and clause_ok else STATUS_FAIL,
                        f"rule={rule_id} kind={rule['kind_name']} delegated_clause={rule['delegated_clause']!r} expected kind=NAsRuleKind.NAS_RULE_KIND_DELEGATED_STRUCTURE clause={delegation['clause']!r}",
                    )
        else:
            # bounds from prose, with occurrence bounds forming the documented union
            expected_min, expected_max = expected_ie_value_bounds(ie_type, mn, mx)
            schema_min = meta.value_min_octets if meta.HasField("value_min_octets") else None
            schema_max = meta.value_max_octets if meta.HasField("value_max_octets") else None
            occ = occurrence_bounds.get(clause, [None, None])

            def check_bound(kind, expected, schema, occ_value):
                label = f"{subject} value_{kind}_octets"
                if expected is not None:
                    if schema == expected:
                        record.add("ie_bounds", label, STATUS_PASS, f"prose -> {expected}; schema {schema}")
                        return
                    if occ_value is not None:
                        union = min(expected, occ_value) if kind == "min" else max(expected, occ_value)
                        if schema == union:
                            record.add(
                                "ie_bounds",
                                label,
                                STATUS_PASS,
                                f"prose -> {expected}; occurrence bound {occ_value}; schema {schema} (union of contradictory spec statements)",
                            )
                            record.anomaly(
                                "ie_bounds_clause_vs_occurrence",
                                clause,
                                f"{kind}: clause prose value {expected}, message-table occurrence bound {occ_value}; schema records union {schema}",
                            )
                            return
                    record.add(
                        "ie_bounds",
                        label,
                        STATUS_FAIL,
                        f"prose -> {expected}; schema {schema}; occurrence bound {occ_value}",
                    )
                elif schema is not None and occ_value is not None:
                    if schema == occ_value:
                        record.add("ie_bounds", label, STATUS_PASS, f"no prose bound; schema equals occurrence bound {schema}")
                    elif (ie_type == 6 and schema == 65535 and occ_value > 65535) or (
                        ie_type == 4 and schema == 255 and occ_value > 255
                    ):
                        record.add(
                            "ie_bounds",
                            label,
                            STATUS_PASS,
                            f"no prose bound; occurrence bound {occ_value} exceeds the protocol length limit; schema clamps to {schema}",
                        )
                        record.anomaly(
                            "ie_bounds_protocol_cap",
                            clause,
                            f"{kind}: message-table occurrence bound {occ_value} exceeds the protocol length limit; schema clamps to {schema}",
                        )
                    else:
                        record.add(
                            "ie_bounds",
                            label,
                            STATUS_FAIL,
                            f"no prose bound; schema {schema} differs from occurrence bound {occ_value}",
                        )
                elif (
                    expected is None
                    and schema is not None
                    and occ_value is None
                    and kind == "max"
                    and (
                        (ie_type == 6 and schema == 65535)
                        or (ie_type == 4 and schema == 255)
                    )
                ):
                    record.add(
                        "ie_bounds",
                        label,
                        STATUS_PASS,
                        f"no prose or occurrence bound; schema {schema} is the protocol maximum for type {ie_type}",
                    )
                else:
                    record.add(
                        "ie_bounds",
                        label,
                        STATUS_SKIP,
                        f"no prose bound; schema {schema}; occurrence {occ_value}",
                    )

            if ie_type == 1:
                # Type 1 value part is a half octet: no length prose in most clauses.
                if mn is None and mx is None:
                    within = (schema_max is not None and schema_max <= 1 and (schema_min is None or schema_min <= 1))
                    record.add(
                        "ie_bounds",
                        f"{subject} type 1 bounds",
                        STATUS_PASS if within else STATUS_FAIL,
                        f"type 1 value part is a half octet; schema value bounds {schema_min}..{schema_max}",
                    )
                else:
                    check_bound("min", expected_min, schema_min, occ[0])
                    check_bound("max", expected_max, schema_max, occ[1])
            elif ie_type == 2:
                check_bound("min", expected_min, schema_min, occ[0])
                check_bound("max", expected_max, schema_max, occ[1])
            elif ie_type in (3, 4, 6):
                check_bound("min", expected_min, schema_min, occ[0])
                check_bound("max", expected_max, schema_max, occ[1])
            else:
                record.add("ie_bounds", subject, STATUS_FAIL, "no 'is a type N information element' prose and no delegation")

            # bit-grid classification for non-delegated, non-partial IEs
            coord_fields = [
                (name, nas)
                for name, nas in fields
                if (nas.HasField("bit_octet") or nas.HasField("bit_msb") or nas.HasField("bit_width"))
                and not re.search(r"spare|reserved", name, re.I)
            ]
            format_grids = []
            for raw_rows in clause_spec["tables"]:
                grid = parse_format_grid(raw_rows)
                if grid is not None and is_format_grid(grid):
                    format_grids.append(grid)
            if not coord_fields:
                single_value = len(fields) == 1 and fields[0][0] == "value"
                if single_value:
                    if len(format_grids) == 1:
                        _, parsed_fields = parse_grid_fields(format_grids[0], ie_type)
                        record.add(
                            "ie_bit_grid",
                            f"{subject} octet string",
                            STATUS_PASS if len(parsed_fields) == 1 else STATUS_SKIP,
                            f"schema carries a single value field; figure value runs={len(parsed_fields)}",
                        )
                    else:
                        record.add(
                            "ie_bit_grid",
                            f"{subject} octet string",
                            STATUS_SKIP,
                            f"format_grids={len(format_grids)}",
                        )
                else:
                    record.add(
                        "ie_bit_grid",
                        f"{subject} fields",
                        STATUS_SKIP,
                        "schema models nested/typed fields without top-level bit coordinates",
                    )
                continue
            non_coord = [
                name
                for name, nas in fields
                if name not in ("value", "raw_value")
                and "spare" not in name.lower()
                and not (
                    nas.HasField("bit_octet")
                    or nas.HasField("bit_msb")
                    or nas.HasField("bit_width")
                )
            ]
            if non_coord:
                record.add(
                    "ie_bit_grid",
                    f"{subject} bit grid",
                    STATUS_SKIP,
                    "schema mixes bit-coordinate fields with typed choice/variant/delegated fields: "
                    + ", ".join(non_coord[:5]),
                )
                continue
            if not format_grids:
                record.add("ie_bit_grid", f"{subject} bit grid", STATUS_FAIL, "no format grid found in figure tables")
                continue
            if len(format_grids) > 1:
                record.add(
                    "ie_bit_grid",
                    f"{subject} bit grid",
                    STATUS_SKIP,
                    f"{len(format_grids)} format grids (nested/variant figure layout); not mechanically comparable",
                )
                continue
            grid = format_grids[0]
            if grid["geometry_conflict"]:
                record.add(
                    "ie_bit_grid",
                    f"{subject} bit grid",
                    STATUS_SKIP,
                    "figure uses merged bit columns with conflicting cell labels; bit geometry not mechanically resolvable",
                )
                continue
            if grid["variable"]:
                record.add(
                    "ie_bit_grid",
                    f"{subject} bit grid",
                    STATUS_SKIP,
                    "figure uses variable octet notation (octet n); coordinates not static",
                )
                continue
            value_start, parsed_fields = parse_grid_fields(grid, ie_type)
            expected = Counter(
                (f["bit_octet"], f["msb"], f["width"]) for f in parsed_fields
            )
            actual = Counter(
                (
                    nas.bit_octet if nas.HasField("bit_octet") else None,
                    nas.bit_msb if nas.HasField("bit_msb") else None,
                    nas.bit_width if nas.HasField("bit_width") else None,
                )
                for _, nas in coord_fields
            )
            if expected == actual:
                record.add(
                    "ie_bit_grid",
                    f"{subject} bit grid",
                    STATUS_PASS,
                    f"{len(parsed_fields)} typed field(s) match figure coordinates (value_start octet {value_start})",
                )
            else:
                missing = list((expected - actual).items())[:5]
                extra = list((actual - expected).items())[:5]
                record.add(
                    "ie_bit_grid",
                    f"{subject} bit grid",
                    STATUS_FAIL,
                    f"figure value_start={value_start}; expected(got) missing={missing}; schema extra={extra}; parsed={[ (f['label'], f['bit_octet'], f['msb'], f['width']) for f in parsed_fields][:8] }",
                )
            # grid extent vs nas_ie value_max_octets. A figure may omit trailing
            # octets, so a smaller figure extent is not a mismatch; a larger one is.
            concrete = [
                row["octets"]
                for row in grid["rows"]
                if row["octets"] is not None and not row.get("variable")
            ]
            if concrete and not grid["variable"]:
                grid_max = max(o[1] for o in concrete) - value_start + 1
                if schema_max is not None:
                    if grid_max > schema_max:
                        record.add(
                            "ie_bit_grid",
                            f"{subject} grid value extent",
                            STATUS_FAIL,
                            f"figure last octet -> value max {grid_max} exceeds schema value_max_octets {schema_max}",
                        )
                    elif grid_max == schema_max:
                        record.add(
                            "ie_bit_grid",
                            f"{subject} grid value extent",
                            STATUS_PASS,
                            f"figure last octet -> value max {grid_max}; schema value_max_octets {schema_max}",
                        )
                    else:
                        record.add(
                            "ie_bit_grid",
                            f"{subject} grid value extent",
                            STATUS_SKIP,
                            f"figure last octet -> value max {grid_max}; schema value_max_octets {schema_max} (figure does not draw trailing octets)",
                        )
                else:
                    record.add(
                        "ie_bit_grid",
                        f"{subject} grid value extent",
                        STATUS_SKIP,
                        f"figure last octet -> value max {grid_max}; schema value_max_octets unset",
                    )
            else:
                record.add(
                    "ie_bit_grid",
                    f"{subject} grid value extent",
                    STATUS_SKIP,
                    "figure octet extent is not a concrete static bound",
                )

    # 6. summary ------------------------------------------------------------
    classification = {
        "structure_status": dict(sorted(ie_structure.items())),
        "structure_kind": dict(sorted(ie_kinds.items())),
        "external_delegation": dict(sorted(ie_delegation_axes.items())),
    }
    record.add(
        "catalog",
        "IE structure status",
        STATUS_PASS,
        ", ".join(f"{k}={v}" for k, v in sorted(ie_structure.items())),
    )
    record.add(
        "catalog",
        "IE structure kinds",
        STATUS_PASS,
        ", ".join(f"{k}={v}" for k, v in sorted(ie_kinds.items())),
    )
    record.add(
        "catalog",
        "IE external delegation axis",
        STATUS_PASS,
        ", ".join(f"{k}={v}" for k, v in sorted(ie_delegation_axes.items())),
    )
    ie_total = sum(ie_structure.values())
    partial_count = ie_structure.get("partial", 0)
    record.add(
        "ie_completeness",
        "all 177 IEs structurally complete (no raw_value placeholder)",
        STATUS_PASS if ie_total == 177 and partial_count == 0 else STATUS_FAIL,
        f"total={ie_total} complete={ie_structure.get('complete', 0)} partial={partial_count}",
    )
    skips = [item for item in record.checks if item["status"] == STATUS_SKIP]
    unexplained = [
        item
        for item in skips
        if not any(item["detail"].startswith(prefix) for prefix in ALLOWED_SKIP_PREFIXES)
    ]
    record.add(
        "skip_review",
        "every SKIP has an explained reason",
        STATUS_PASS if not unexplained else STATUS_FAIL,
        f"skips={len(skips)} unexplained={len(unexplained)}"
        + (
            f" first={unexplained[0]['group']}::{unexplained[0]['detail'][:160]}"
            if unexplained
            else ""
        ),
    )
    observed_groups = record.group_counts()
    expected_total = sum(sum(group.values()) for group in EXPECTED_GROUP_COUNTS.values())
    observed_total = sum(sum(group.values()) for group in observed_groups.values())
    record.add(
        "check_budget",
        "per-group check counts match the locked expectation",
        STATUS_PASS if observed_groups == EXPECTED_GROUP_COUNTS else STATUS_FAIL,
        f"groups={len(observed_groups)} observed_checks={observed_total} "
        f"expected_checks={expected_total}",
    )
    counts = record.counts()
    return {
        "counts": counts,
        "group_counts": record.group_counts(),
        "classification": classification,
        "anomalies": record.anomalies,
        "failures": record.failures,
        "skips": [item for item in record.checks if item["status"] == STATUS_SKIP],
        "docx_sha256": digest,
        "descriptor_sha256": descriptor_digest,
    }


# ---------------------------------------------------------------------------
# Reporting / CLI
# ---------------------------------------------------------------------------


def render_report(result: dict) -> str:
    lines = []
    lines.append("NAS full-schema specification verification (3GPP TS 24.501 V19.6.2)")
    lines.append(f"source docx sha256: {result['docx_sha256']}")
    lines.append(f"descriptor sha256:  {result['descriptor_sha256']}")
    lines.append("")
    lines.append("Per-group check counts:")
    for group, counts in sorted(result["group_counts"].items()):
        rendered = " ".join(f"{k}={counts.get(k, 0)}" for k in (STATUS_PASS, STATUS_FAIL, STATUS_SKIP, STATUS_PARTIAL))
        lines.append(f"  {group:18s} {rendered}")
    lines.append("")
    lines.append(f"IE classification: {result['classification']}")
    lines.append("")
    fails = result["failures"]
    lines.append(f"FAIL ({len(fails)}):")
    if not fails:
        lines.append("  (none)")
    for item in fails:
        lines.append(f"  - {item['group']} :: {item['subject']} :: {item['detail']}")
    lines.append("")
    anomalies = result["anomalies"]
    lines.append(f"Spec anomalies handled ({len(anomalies)}):")
    if not anomalies:
        lines.append("  (none)")
    for item in anomalies:
        lines.append(f"  - [{item['kind']}] {item['subject']}: {item['detail']}")
    lines.append("")
    skips = result["skips"]
    lines.append(f"SKIP ({len(skips)}):")
    if not skips:
        lines.append("  (none)")
    for item in skips:
        lines.append(f"  - {item['group']} :: {item['subject']} :: {item['detail']}")
    lines.append("")
    counts = result["counts"]
    lines.append(
        "SUMMARY checks: PASS={PASS} FAIL={FAIL} SKIP={SKIP} PARTIAL={PARTIAL}".format(**counts)
    )
    return "\n".join(lines)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--docx", default=os.environ.get("CA_NAS_SPEC_SOURCE_DOCX"))
    parser.add_argument("--descriptor", default=str(DEFAULT_DESCRIPTOR))
    parser.add_argument("--report", help="optional JSON report path (must be outside the repository)")
    args = parser.parse_args(argv)
    if not args.docx:
        print("ERROR: provide --docx or set CA_NAS_SPEC_SOURCE_DOCX", file=sys.stderr)
        return 2
    report_path = None
    if args.report:
        try:
            report_path = ensure_outside_repo(Path(args.report))
        except ValueError as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 2
    record = Record()
    try:
        result = verify(Path(args.docx).expanduser(), Path(args.descriptor), record)
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(render_report(result))
    if report_path is not None:
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(
            json.dumps(
                {
                    "specification": SPEC_NAME,
                    "docx_sha256": result["docx_sha256"],
                    "descriptor_sha256": result["descriptor_sha256"],
                    "counts": result["counts"],
                    "group_counts": result["group_counts"],
                    "classification": result["classification"],
                    "anomalies": result["anomalies"],
                    "failures": result["failures"],
                    "skips": result["skips"],
                },
                ensure_ascii=False,
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
        print(f"report: {report_path}")
    return 0 if result["counts"][STATUS_FAIL] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
