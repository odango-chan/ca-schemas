"""Validation gates for the CA NAS ProtoBuf schema (PDU Session Modification Request).

The package under test lives at:
    packages/ca/protocol/nas/v1

These tests verify exactly the ProtoBuf side of the validation:

1. schema compilation with the official protoc compiler;
2. descriptor shape for all 21 information elements of TS 24.501 table 8.3.7.1.1;
3. proto3 optional presence and repeated absent / present-empty semantics;
4. oneof mutual exclusion;
5. enum wire values and open-enum forward compatibility;
6. custom-option readability and IEI / encoding metadata completeness;
7. generated Python code, .pyi stubs and an IDE-style typed example;
8. the distinction between ProtoBuf serialization and a NAS binary codec.

No test in this file claims that a 5GS NAS encoder or decoder exists.
"""

from __future__ import annotations

import json
import re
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
    "nas_options.proto",
    "nas_5gsm_common.proto",
    "nas_5gsm_ies.proto",
    "nas_5gsm.proto",
]
INVENTORY = json.loads((PKG / "ie-inventory.json").read_text(encoding="utf-8"))
MAPPING = json.loads((PKG / "free5gc-mapping.json").read_text(encoding="utf-8"))
RULES = json.loads((PKG / "conditional-rules.json").read_text(encoding="utf-8"))
SPEC_EXPECTATIONS = json.loads((PKG / "evidence/spec-bit-expectations.json").read_text(encoding="utf-8"))
SPEC_TABLE = (PKG / "evidence/spec-table-8.3.7.1.1.txt").read_text(encoding="utf-8")

if str(GEN) not in sys.path:
    sys.path.insert(0, str(GEN))

import nas_5gsm_common_pb2 as common  # noqa: E402
import nas_5gsm_ies_pb2 as ies  # noqa: E402
import nas_5gsm_pb2 as message_pb2  # noqa: E402
import nas_options_pb2 as options  # noqa: E402


def field_option(field):
    opts = field.GetOptions()
    return opts.Extensions[options.nas] if opts.HasExtension(options.nas) else None


def message_ie_option(descriptor):
    opts = descriptor.GetOptions()
    return opts.Extensions[options.nas_ie] if opts.HasExtension(options.nas_ie) else None


def ie_fields():
    return [field for field in message_pb2.PduSessionModificationRequest.DESCRIPTOR.fields if field_option(field) and field_option(field).HasField("iei")]


def protoc_path():
    env = __import__("os").environ.get("NAS_PROTOC")
    if env and Path(env).is_file():
        return Path(env)
    found = shutil.which("protoc")
    return Path(found) if found else None


def committed_file_descriptor_set():
    descriptor_set = descriptor_pb2.FileDescriptorSet()
    descriptor_set.ParseFromString((PKG / "evidence/nas_schema.descriptor.pb").read_bytes())
    return descriptor_set


def committed_message_proto(message_name: str):
    for file_proto in committed_file_descriptor_set().file:
        for message_proto in file_proto.message_type:
            if message_proto.name == message_name and file_proto.name == "nas_5gsm.proto":
                return message_proto
    raise AssertionError(f"message {message_name} not found in committed descriptor set")


class SchemaCompilationTests(unittest.TestCase):
    def test_protos_compile_with_official_protoc(self):
        protoc = protoc_path()
        if protoc is None:
            self.skipTest("protoc not found; set NAS_PROTOC to the pinned official compiler")
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            include = protoc.parent.parent / "include"
            command = [
                str(protoc),
                f"--proto_path={PKG}",
                f"--proto_path={include}",
                f"--descriptor_set_out={tmp_path / 'fresh.descriptor.pb'}",
                "--include_imports",
                f"--python_out={tmp_path}",
                f"--pyi_out={tmp_path}",
                *PROTO_FILES,
            ]
            result = subprocess.run(command, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            for proto in PROTO_FILES:
                stem = proto.removesuffix(".proto")
                self.assertTrue((tmp_path / f"{stem}_pb2.py").is_file(), proto)
                self.assertTrue((tmp_path / f"{stem}_pb2.pyi").is_file(), proto)

            # Drift gate: the committed generated code and descriptor set must be
            # byte-identical to what the pinned protoc produces from the sources.
            for proto in PROTO_FILES:
                stem = proto.removesuffix(".proto")
                for suffix in (".py", ".pyi"):
                    name = f"{stem}_pb2{suffix}"
                    with self.subTest(file=name):
                        self.assertEqual(
                            (tmp_path / name).read_bytes(),
                            (GEN / name).read_bytes(),
                            f"committed {name} is stale; run scripts/generate_nas_proto.py",
                        )
            self.assertEqual(
                (tmp_path / "fresh.descriptor.pb").read_bytes(),
                (PKG / "evidence/nas_schema.descriptor.pb").read_bytes(),
                "committed descriptor set is stale; run scripts/generate_nas_proto.py",
            )

    def test_reserved_field_numbers_reject_reuse(self):
        protoc = protoc_path()
        if protoc is None:
            self.skipTest("protoc not found; set NAS_PROTOC to the pinned official compiler")
        with tempfile.TemporaryDirectory() as tmp:
            probe = Path(tmp) / "proto"
            shutil.copytree(PKG, probe, ignore=shutil.ignore_patterns("generated", "evidence", "docs", "__pycache__"))
            source = (probe / "nas_5gsm.proto").read_text(encoding="utf-8")
            needle = "  reserved 22 to 99;"
            self.assertIn(needle, source)
            (probe / "nas_5gsm.proto").write_text(
                source.replace(needle, "  uint32 future_information_element = 23;\n" + needle, 1),
                encoding="utf-8",
            )
            include = protoc.parent.parent / "include"
            result = subprocess.run(
                [
                    str(protoc),
                    f"--proto_path={probe}",
                    f"--proto_path={include}",
                    f"--descriptor_set_out={Path(tmp) / 'probe.pb'}",
                    "nas_5gsm.proto",
                ],
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(result.returncode, 0, "protoc accepted a reserved field number")
            self.assertIn("reserved", result.stderr.lower())

    def test_committed_descriptor_set_is_a_parseable_binary_blob(self):
        attributes = (ROOT / ".gitattributes").read_text(encoding="utf-8")
        self.assertIn("packages/ca/protocol/nas/v1/**/*.pb binary", attributes)
        raw = (PKG / "evidence/nas_schema.descriptor.pb").read_bytes()
        descriptor_set = descriptor_pb2.FileDescriptorSet()
        descriptor_set.ParseFromString(raw)
        self.assertGreater(len(descriptor_set.file), 0)

    def test_descriptor_set_records_all_schema_files(self):
        descriptor_set = descriptor_pb2.FileDescriptorSet()
        descriptor_set.ParseFromString((PKG / "evidence/nas_schema.descriptor.pb").read_bytes())
        names = {item.name for item in descriptor_set.file}
        for proto in PROTO_FILES:
            self.assertIn(proto, names)
        self.assertIn("google/protobuf/descriptor.proto", names)

    def test_generated_modules_import(self):
        self.assertEqual(message_pb2.PduSessionModificationRequest.DESCRIPTOR.full_name, "ca.protocol.nas.v1.PduSessionModificationRequest")
        self.assertEqual(ies.FiveGsmCapability.DESCRIPTOR.full_name, "ca.protocol.nas.v1.FiveGsmCapability")
        self.assertEqual(common.NasMessageType.NAS_MESSAGE_TYPE_PDU_SESSION_MODIFICATION_REQUEST, 201)

    def test_pyi_stubs_declare_generated_classes(self):
        stub = (GEN / "nas_5gsm_pb2.pyi").read_text(encoding="utf-8")
        self.assertIn("class PduSessionModificationRequest", stub)
        self.assertRegex(stub, r"five_gsm_capability: _nas_5gsm_ies_pb2\.FiveGsmCapability")
        self.assertIn("def __init__(self, extended_protocol_discriminator:", stub)
        self.assertIn("_message.Message", stub)
        self.assertIn("class UnknownInformationElements", stub)


class DescriptorShapeTests(unittest.TestCase):
    def test_message_has_21_information_elements(self):
        descriptor = message_pb2.PduSessionModificationRequest.DESCRIPTOR
        self.assertEqual(len(descriptor.fields), 22, "21 table IEs plus the forward-compatibility collection")
        self.assertEqual(len(ie_fields()), 17)
        header = {
            "extended_protocol_discriminator",
            "pdu_session_identity",
            "procedure_transaction_identity",
            "message_type",
        }
        self.assertEqual({field.name for field in descriptor.fields if not field_option(field).HasField("iei")} - {"unknown_information_elements"}, header)
        meta = descriptor.GetOptions().Extensions[options.nas_message]
        self.assertEqual(meta.name, "PDU SESSION MODIFICATION REQUEST")
        self.assertEqual(meta.message_type_code, 0xC9)
        self.assertEqual(meta.mandatory_ie_count, 4)
        self.assertEqual(meta.optional_ie_count, 17)

    def test_field_numbers_are_not_ieis(self):
        for field in ie_fields():
            meta = field_option(field)
            self.assertNotEqual(
                field.number,
                meta.iei,
                f"{field.name}: ProtoBuf field number must not be derived from the NAS IEI",
            )

    def test_field_numbers_are_unique_and_reserved_ahead(self):
        descriptor = message_pb2.PduSessionModificationRequest.DESCRIPTOR
        numbers = [field.number for field in descriptor.fields]
        self.assertEqual(len(numbers), len(set(numbers)))
        proto = committed_message_proto("PduSessionModificationRequest")
        reserved_ranges = {(item.start, item.end) for item in proto.reserved_range}
        self.assertIn((22, 100), reserved_ranges)
        self.assertIn((101, 200), reserved_ranges)
        self.assertIn("unknown_information_elements", descriptor.fields_by_name)

    def test_every_ie_message_declares_nas_ie_metadata(self):
        for field in ie_fields():
            meta = message_ie_option(field.message_type)
            self.assertIsNotNone(meta, f"{field.name}: missing (nas_ie) message option")
            self.assertTrue(meta.name)
            self.assertTrue(meta.specification.startswith("3GPP TS 24.501"))
            self.assertTrue(meta.clause)

    def test_forward_compatibility_collection_is_outside_the_21_ies(self):
        descriptor = message_pb2.PduSessionModificationRequest.DESCRIPTOR
        unknown = descriptor.fields_by_name["unknown_information_elements"]
        meta = field_option(unknown)
        self.assertIsNotNone(meta)
        self.assertFalse(meta.HasField("iei"))
        self.assertEqual(unknown.message_type.name, "UnknownInformationElements")


class OptionalPresenceTests(unittest.TestCase):
    def test_optional_ie_presence_is_distinguishable(self):
        message = message_pb2.PduSessionModificationRequest()
        self.assertFalse(message.HasField("five_gsm_capability"))
        message.five_gsm_capability.SetInParent()
        self.assertTrue(message.HasField("five_gsm_capability"))
        raw = message.SerializeToString()
        parsed = message_pb2.PduSessionModificationRequest()
        parsed.ParseFromString(raw)
        self.assertTrue(parsed.HasField("five_gsm_capability"))

    def test_descriptor_declares_presence_for_optional_ies(self):
        for field in ie_fields():
            self.assertTrue(field.has_presence, f"{field.name} lacks proto3 optional presence")
        # scalar fields inside IE messages that need absence also declare presence
        rates = ies.IntegrityProtectionMaximumDataRate.DESCRIPTOR
        self.assertTrue(rates.fields_by_name["uplink"].has_presence)
        self.assertTrue(rates.fields_by_name["downlink"].has_presence)

    def test_mandatory_header_fields_are_metadata_mandatory(self):
        descriptor = message_pb2.PduSessionModificationRequest.DESCRIPTOR
        for name in (
            "extended_protocol_discriminator",
            "pdu_session_identity",
            "procedure_transaction_identity",
            "message_type",
        ):
            meta = field_option(descriptor.fields_by_name[name])
            self.assertEqual(meta.presence, options.NAS_IE_PRESENCE_MANDATORY)
            self.assertFalse(meta.HasField("iei"))


class RepeatedPresenceTests(unittest.TestCase):
    def test_bare_repeated_field_cannot_distinguish_absent_from_present_empty(self):
        absent = ies.RequestedQosRules()
        present_empty = ies.RequestedQosRules()
        self.assertEqual(len(present_empty.qos_rules), 0)
        self.assertEqual(absent.SerializeToString(), present_empty.SerializeToString())
        parsed = ies.RequestedQosRules()
        parsed.ParseFromString(present_empty.SerializeToString())
        self.assertEqual(len(parsed.qos_rules), 0)

    def test_enclosing_optional_message_preserves_ie_presence(self):
        message = message_pb2.PduSessionModificationRequest()
        message.requested_qos_rules.SetInParent()
        raw = message.SerializeToString()
        parsed = message_pb2.PduSessionModificationRequest()
        parsed.ParseFromString(raw)
        self.assertTrue(parsed.HasField("requested_qos_rules"))
        self.assertEqual(len(parsed.requested_qos_rules.qos_rules), 0)

    def test_repeated_order_and_items_are_preserved(self):
        rules = ies.RequestedQosRules()
        for identifier in (3, 1, 2):
            rule = rules.qos_rules.add()
            rule.qos_rule_identifier = identifier
        parsed = ies.RequestedQosRules()
        parsed.ParseFromString(rules.SerializeToString())
        self.assertEqual([rule.qos_rule_identifier for rule in parsed.qos_rules], [3, 1, 2])


class OneofTests(unittest.TestCase):
    def test_packet_filter_component_oneof_is_exclusive(self):
        component = ies.PacketFilterComponent()
        component.match_all.SetInParent()
        self.assertEqual(component.WhichOneof("component"), "match_all")
        component.ipv4_remote_address.ipv4_address = bytes([10, 0, 0, 1])
        self.assertEqual(component.WhichOneof("component"), "ipv4_remote_address")
        self.assertFalse(component.HasField("match_all"))
        parsed = ies.PacketFilterComponent()
        parsed.ParseFromString(component.SerializeToString())
        self.assertEqual(parsed.WhichOneof("component"), "ipv4_remote_address")
        self.assertFalse(parsed.HasField("match_all"))

    def test_oneof_round_trip_keeps_exactly_one_member(self):
        component = ies.PacketFilterComponent()
        component.flow_label.flow_label = 0x12345
        parsed = ies.PacketFilterComponent()
        parsed.ParseFromString(component.SerializeToString())
        self.assertEqual(parsed.WhichOneof("component"), "flow_label")
        self.assertEqual(parsed.flow_label.flow_label, 0x12345)

    def test_qos_rule_packet_filter_list_is_exclusive(self):
        rule = ies.QosRule()
        rule.packet_filter_identifiers.identifiers.extend([1, 2])
        self.assertEqual(rule.WhichOneof("packet_filter_list"), "packet_filter_identifiers")
        rule.packet_filters.packet_filters.add().identifier = 3
        self.assertEqual(rule.WhichOneof("packet_filter_list"), "packet_filters")

    def test_additional_parameter_container_oneof(self):
        parameter = ies.AdditionalParameter()
        parameter.container_identifier = 0x0023
        parameter.qos_rules.qos_rules.add().qos_rule_identifier = 7
        self.assertEqual(parameter.WhichOneof("value"), "qos_rules")
        parameter.unknown.contents = b"\x01"
        self.assertEqual(parameter.WhichOneof("value"), "unknown")

    def test_service_level_aa_and_mbs_oneofs(self):
        parameter = ies.ServiceLevelAaParameter()
        parameter.parameter_type = common.SERVICE_LEVEL_AA_PARAMETER_TYPE_SERVICE_LEVEL_DEVICE_ID
        parameter.service_level_device_id.device_id = "device-1"
        self.assertEqual(parameter.WhichOneof("value"), "service_level_device_id")
        session = ies.MulticastMbsSessionInformation()
        session.tmgi.tmgi = b"\x01\x02"
        self.assertEqual(session.WhichOneof("multicast_mbs_session_id"), "tmgi")
        session.source_specific_ip_multicast_address_ipv4.source_ipv4_address = bytes([1, 2, 3, 4])
        self.assertEqual(session.WhichOneof("multicast_mbs_session_id"), "source_specific_ip_multicast_address_ipv4")

    def test_device_connection_information_oneof(self):
        device = ies.Non3gppDevice()
        device.ipv4_connection_information.ipv4_address_present = True
        self.assertEqual(device.WhichOneof("connection_information"), "ipv4_connection_information")
        device.ethernet_connection_information.mac_address = bytes([0, 1, 2, 3, 4, 5])
        self.assertEqual(device.WhichOneof("connection_information"), "ethernet_connection_information")


class EnumTests(unittest.TestCase):
    def test_wire_enum_values(self):
        self.assertEqual(common.NasMessageType.NAS_MESSAGE_TYPE_PDU_SESSION_MODIFICATION_REQUEST, 0xC9)
        self.assertEqual(common.ExtendedProtocolDiscriminator.EXTENDED_PROTOCOL_DISCRIMINATOR_5GSM, 0x2E)
        self.assertEqual(common.PacketFilterComponentType.PACKET_FILTER_COMPONENT_TYPE_IPV4_REMOTE_ADDRESS, 0x10)
        self.assertEqual(common.PacketFilterComponentType.PACKET_FILTER_COMPONENT_TYPE_S_RTP_MULTIPLEXED_MEDIA_IDENTIFICATION_INFORMATION, 0x91)
        self.assertEqual(common.FiveGsmCauseValue.FIVE_GSM_CAUSE_REGULAR_DEACTIVATION, 0x24)
        self.assertEqual(common.QosRuleOperationCode.QOS_RULE_OPERATION_CODE_MODIFY_EXISTING_QOS_RULE_WITHOUT_MODIFYING_PACKET_FILTERS, 6)
        self.assertEqual(common.QosFlowParameterIdentifier.QOS_FLOW_PARAMETER_IDENTIFIER_EPS_BEARER_IDENTITY, 0x07)

    def test_open_enum_preserves_unknown_cause_value(self):
        cause = ies.FiveGsmCause()
        cause.cause = 0x7A  # not enumerated in V19.6.2
        raw = cause.SerializeToString()
        parsed = ies.FiveGsmCause()
        parsed.ParseFromString(raw)
        self.assertEqual(int(parsed.cause), 0x7A)

    def test_enum_descriptor_names_are_normative(self):
        names = {value.name for value in common.FiveGsmCauseValue.DESCRIPTOR.values}
        self.assertIn("FIVE_GSM_CAUSE_SEMANTIC_ERROR_IN_THE_QOS_OPERATION", names)
        # 46 cause values of table 9.11.4.2.1 plus the enum zero placeholder.
        self.assertEqual(len(names), 47)

    def test_duplicate_enum_numbers_are_rejected_by_construction(self):
        for enum in common.DESCRIPTOR.enum_types_by_name.values():
            numbers = [value.number for value in enum.values]
            self.assertEqual(len(numbers), len(set(numbers)), enum.full_name)


class CustomOptionTests(unittest.TestCase):
    def test_message_and_file_options_are_readable(self):
        descriptor = message_pb2.PduSessionModificationRequest.DESCRIPTOR
        meta = descriptor.GetOptions().Extensions[options.nas_message]
        self.assertEqual(meta.table, "8.3.7.1.1")
        self.assertEqual(meta.direction, "UE to network")
        file_meta = message_pb2.DESCRIPTOR.GetOptions().Extensions[options.nas_file]
        self.assertEqual(file_meta.schema_version, "1.0.0")
        self.assertIn("never", file_meta.field_number_policy)

    def test_every_ie_occurrence_has_complete_metadata(self):
        registry = {rule["id"] for rule in RULES["rules"]}
        for field in ie_fields():
            meta = field_option(field)
            with self.subTest(field=field.name):
                self.assertTrue(meta.HasField("iei"))
                self.assertIn(meta.iei_width_bits, (4, 8))
                self.assertNotEqual(meta.format, options.NAS_IE_FORMAT_UNSPECIFIED)
                self.assertNotEqual(meta.category, options.NAS_IE_CATEGORY_UNSPECIFIED)
                self.assertEqual(meta.presence, options.NAS_IE_PRESENCE_OPTIONAL)
                self.assertTrue(meta.encoding_order)
                self.assertTrue(meta.value_min_octets <= meta.value_max_octets)
                self.assertTrue(meta.spec_clause)
                self.assertTrue(meta.spec_table)
                self.assertEqual(meta.repetition, options.NAS_IE_REPETITION_NOT_REPEATED)
                # 3GPP table 8.3.7.1.1 marks all 17 optional IEs as "O", but the
                # message-defining clauses add conditional inclusion rules; every
                # occurrence must name one so a validator can enforce it.
                self.assertTrue(meta.HasField("condition_rule_id"), f"{field.name} lacks a message-level condition rule")
                self.assertIn(meta.condition_rule_id, registry)
                self.assertTrue(meta.condition_spec_ref.startswith("TS 24.501 8.3.7."))
                if meta.format in (options.NAS_IE_FORMAT_TLV, options.NAS_IE_FORMAT_TLV_E, options.NAS_IE_FORMAT_LV, options.NAS_IE_FORMAT_LV_E):
                    expected_li = options.NAS_LENGTH_INDICATOR_TWO_OCTETS if meta.format in (options.NAS_IE_FORMAT_TLV_E, options.NAS_IE_FORMAT_LV_E) else options.NAS_LENGTH_INDICATOR_ONE_OCTET
                    self.assertEqual(meta.length_indicator, expected_li)
                else:
                    self.assertEqual(meta.length_indicator, options.NAS_LENGTH_INDICATOR_NONE)

    def test_all_rule_ids_are_registered(self):
        registry = {rule["id"] for rule in RULES["rules"]}
        referenced = set()
        for proto in PROTO_FILES:
            text = (PKG / proto).read_text(encoding="utf-8")
            for pattern in ("condition_rule_id", "element_layout_rule_id", "placement_rule_id"):
                referenced.update(re.findall(pattern + r':\s*"([^"]+)"', text))
        self.assertTrue(referenced)
        self.assertEqual(referenced - registry, set(), "unregistered rule identifier")
        declared = {rule["id"] for rule in RULES["rules"]}
        unused = declared - referenced
        # R-MAPPED-EPS-LEGACY-IEI-7F is referenced from the message metadata note,
        # not from a field option; it must nevertheless exist and be referenced.
        self.assertEqual(unused, {"R-MAPPED-EPS-LEGACY-IEI-7F"})
        message_text = (PKG / "nas_5gsm.proto").read_text(encoding="utf-8")
        self.assertIn("R-MAPPED-EPS-LEGACY-IEI-7F", message_text)

    def test_bit_metadata_is_sane(self):
        def walk(message_descriptor):
            for field in message_descriptor.fields:
                meta = field_option(field)
                if meta and meta.HasField("bit_width"):
                    with self.subTest(message=message_descriptor.full_name, field=field.name):
                        self.assertGreaterEqual(meta.bit_width, 1)
                        if meta.HasField("bit_msb"):
                            self.assertTrue(1 <= meta.bit_msb <= 8)
                if field.message_type is not None and field.message_type.file.name == "nas_5gsm_ies.proto":
                    walk(field.message_type)

        for message in ies.DESCRIPTOR.message_types_by_name.values():
            walk(message)

    def test_discriminators_are_unique_within_each_oneof(self):
        for descriptor in (
            ies.PacketFilterComponent.DESCRIPTOR,
            ies.QosFlowParameter.DESCRIPTOR,
            ies.ServiceLevelAaParameter.DESCRIPTOR,
            ies.MulticastMbsSessionInformation.DESCRIPTOR,
            ies.Non3gppDevice.DESCRIPTOR,
        ):
            for oneof in descriptor.oneofs:
                values = []
                for field in oneof.fields:
                    meta = field_option(field)
                    if meta and meta.HasField("discriminator"):
                        values.append(meta.discriminator)
                with self.subTest(message=descriptor.name, oneof=oneof.name):
                    self.assertEqual(len(values), len(set(values)))


class IeiCompletenessTests(unittest.TestCase):
    def test_inventory_matches_descriptor(self):
        expected = {entry["proto_field"]: entry for entry in INVENTORY["entries"]}
        descriptor = message_pb2.PduSessionModificationRequest.DESCRIPTOR
        schema_fields = {field.name for field in descriptor.fields} - {"unknown_information_elements"}
        self.assertEqual(set(expected), schema_fields)
        for field in descriptor.fields:
            if field.name == "unknown_information_elements":
                continue
            entry = expected[field.name]
            meta = field_option(field)
            with self.subTest(field=field.name):
                self.assertEqual(meta.encoding_order, entry["order"])
                if entry["iei"] is None:
                    self.assertFalse(meta.HasField("iei"))
                else:
                    self.assertEqual(meta.iei, entry["iei"])
                    self.assertEqual(meta.iei_width_bits, entry["iei_width_bits"])
                self.assertEqual(options.NasIeFormat.Name(meta.format), entry["format"])
                self.assertEqual(options.NasIeCategory.Name(meta.category), entry["category"])
                self.assertEqual(options.NasIePresence.Name(meta.presence), entry["presence"])
                self.assertEqual(options.NasLengthIndicator.Name(meta.length_indicator), entry["length_indicator"])
                self.assertEqual(meta.value_min_octets, entry["value_min_octets"])
                self.assertEqual(meta.value_max_octets, entry["value_max_octets"])
                if entry["proto_message"] is not None:
                    self.assertEqual(field.message_type.name, entry["proto_message"])
                    ie_meta = message_ie_option(field.message_type)
                    self.assertEqual(ie_meta.name, entry["name"])
                    self.assertEqual(ie_meta.clause, entry["spec_clause_ie"])

    def test_counts_and_iei_set_match_ts_24_501_table(self):
        self.assertEqual(INVENTORY["counts"], {"total_information_elements": 21, "mandatory": 4, "optional": 17, "conditional": 0})
        self.assertEqual(len(INVENTORY["entries"]), 21)
        ieis = sorted(entry["iei"] for entry in INVENTORY["entries"] if entry["iei"] is not None)
        self.assertEqual(
            ieis,
            [11, 19, 31, 40, 54, 85, 89, 102, 112, 114, 115, 116, 117, 121, 122, 123, 124],
        )
        rel19 = {0x73, 0x36, 0x7C}
        self.assertTrue(rel19.issubset(set(ieis)), "Rel-19 information elements are missing from the inventory")

    def test_total_length_arithmetic(self):
        for entry in INVENTORY["entries"]:
            if entry["format"] == "NAS_IE_FORMAT_TV" and entry["iei_width_bits"] == 4:
                overhead = 0  # type 1 IE: IEI and value share one octet
            elif entry["format"] == "NAS_IE_FORMAT_TLV":
                overhead = 2
            elif entry["format"] == "NAS_IE_FORMAT_TLV_E":
                overhead = 3
            elif entry["format"] == "NAS_IE_FORMAT_TV":
                overhead = 1
            elif entry["format"] == "NAS_IE_FORMAT_V":
                overhead = 0
            else:  # pragma: no cover - inventory is schema-checked
                self.fail(f"unexpected format {entry['format']}")
            with self.subTest(entry=entry["name"]):
                self.assertEqual(entry["total_min_octets"], entry["value_min_octets"] + overhead)
                self.assertEqual(entry["total_max_octets"], entry["value_max_octets"] + overhead)
                if entry["format"] == "NAS_IE_FORMAT_TV" and entry["iei_width_bits"] == 4:
                    self.assertEqual(entry["total_min_octets"], 1, "type 1 IE shares one octet")

    def test_ie_message_value_bounds_are_declared(self):
        for entry in INVENTORY["entries"]:
            if entry["proto_message"] is None:
                continue
            descriptor = getattr(ies, entry["proto_message"]).DESCRIPTOR
            meta = message_ie_option(descriptor)
            with self.subTest(entry=entry["name"]):
                self.assertEqual(meta.value_min_octets, entry["value_min_octets"])
                self.assertEqual(meta.value_max_octets, entry["value_max_octets"])


class PythonTypeTests(unittest.TestCase):
    def test_example_module_builds_and_round_trips(self):
        sys.path.insert(0, str(PKG / "examples"))
        try:
            import pdu_session_modification_request_example as example  # noqa: PLC0415
        finally:
            sys.path.pop(0)
        message = example.build_example()
        parsed = message_pb2.PduSessionModificationRequest()
        parsed.ParseFromString(message.SerializeToString())
        self.assertEqual(parsed, message)
        self.assertTrue(parsed.HasField("requested_qos_rules"))
        self.assertEqual(len(parsed.requested_qos_rules.qos_rules[0].packet_filters.packet_filters), 1)

    def test_pyright_config_is_present(self):
        config = json.loads((PKG / "pyrightconfig.json").read_text(encoding="utf-8"))
        self.assertIn("examples", config["include"])
        self.assertIn("generated/python", config["extraPaths"])

    def test_pyright_evidence_records_zero_errors(self):
        report = json.loads((PKG / "evidence/pyright-report.json").read_text(encoding="utf-8"))
        self.assertEqual(report["summary"]["errors"], 0)
        raw = json.loads((PKG / "evidence/pyright-raw.json").read_text(encoding="utf-8"))
        self.assertEqual(raw["summary"]["errorCount"], 0)
        self.assertEqual(raw["summary"]["warningCount"], 0)
        self.assertIn("local", report["interpretation"].lower())


class NasCodecBoundaryTests(unittest.TestCase):
    def test_conformance_declares_nas_codec_not_implemented(self):
        conformance = json.loads((PKG / "evidence/conformance.json").read_text(encoding="utf-8"))
        scope = conformance["validation_scope"]
        self.assertTrue(scope["nas_binary_encoding"].startswith("NOT_IMPLEMENTED"))
        self.assertTrue(scope["nas_binary_decoding"].startswith("NOT_IMPLEMENTED"))
        self.assertEqual(scope["nas_codec_round_trip"], "NOT_CLAIMED")
        self.assertTrue(scope["protobuf_serialization"].startswith("VERIFIED"))

    def test_protobuf_bytes_are_not_nas_wire_bytes(self):
        message = message_pb2.PduSessionModificationRequest()
        message.extended_protocol_discriminator = common.ExtendedProtocolDiscriminator.EXTENDED_PROTOCOL_DISCRIMINATOR_5GSM
        message.pdu_session_identity = 5
        message.procedure_transaction_identity = 1
        message.message_type = common.NasMessageType.NAS_MESSAGE_TYPE_PDU_SESSION_MODIFICATION_REQUEST
        raw = message.SerializeToString()
        # NAS 5GSM typing starts with EPD 0x2E then PDU session identity; ProtoBuf
        # starts with field tags (0x08...). The two encodings are unrelated.
        self.assertNotEqual(raw[0], 0x2E)
        self.assertNotEqual(raw[:4], bytes([0x2E, 5, 1, 0xC9]))

    def test_no_nas_encoder_or_decoder_symbol_exists(self):
        forbidden = re.compile(r"def\s+(encode_nas|decode_nas|nas_encode|nas_decode)\b|class\s+Nas(Codec|Encoder|Decoder)\b")
        for path in PKG.rglob("*.py"):
            if "generated" in path.parts:
                continue
            self.assertIsNone(forbidden.search(path.read_text(encoding="utf-8")), path)


class SpecDerivedComparisonTests(unittest.TestCase):
    """Compare the schema against a spec-derived fixture, independent of ie-inventory.json.

    The fixture is a literal excerpt of table 8.3.7.1.1 plus bit/enum expectations
    read from the TS 24.501 figures and TS 24.007/24.008 rules. These tests do not
    read the ProtoBuf schema to build the expectation, so a shared misreading of
    the inventory cannot silently pass both sides.
    """

    @staticmethod
    def spec_rows():
        rows = []
        for line in SPEC_TABLE.splitlines():
            if not line or line.startswith("#") or line.startswith("IEI |"):
                continue
            cells = [cell.strip() for cell in line.split("|")]
            if len(cells) != 6:
                continue
            rows.append(cells)
        return rows

    def test_spec_table_fixture_matches_descriptor(self):
        rows = self.spec_rows()
        self.assertEqual(len(rows), 21)
        by_field = {entry["proto_field"]: entry for entry in INVENTORY["entries"]}
        descriptor = message_pb2.PduSessionModificationRequest.DESCRIPTOR
        for index, (iei_token, name, _reference, presence, fmt, length) in enumerate(rows, start=1):
            with self.subTest(row=name):
                field = [f for f in descriptor.fields if f.number == index][0]
                entry = by_field[field.name]
                self.assertEqual(entry["order"], index)
                self.assertEqual(entry["name"], name)
                self.assertEqual(entry["presence"], "NAS_IE_PRESENCE_MANDATORY" if presence == "M" else "NAS_IE_PRESENCE_OPTIONAL")
                expected_format = {"V": "NAS_IE_FORMAT_V", "TV": "NAS_IE_FORMAT_TV", "TLV": "NAS_IE_FORMAT_TLV", "TLV-E": "NAS_IE_FORMAT_TLV_E"}[fmt]
                self.assertEqual(entry["format"], expected_format)
                meta = field_option(field)
                if iei_token in ("", "—"):
                    self.assertFalse(meta.HasField("iei"))
                    self.assertEqual(entry["iei"], None)
                else:
                    expected_iei = int(iei_token.rstrip("-"), 16)
                    self.assertEqual(meta.iei, expected_iei)
                    self.assertEqual(entry["iei"], expected_iei)
                    if iei_token.endswith("-"):
                        self.assertEqual(meta.iei_width_bits, 4)
                    else:
                        self.assertEqual(meta.iei_width_bits, 8)
                if length.endswith("-n"):
                    total_min = int(length.split("-")[0])
                    total_max = None
                elif "-" in length and not length.startswith("-"):
                    low, high = length.split("-")
                    total_min, total_max = int(low), int(high)
                else:
                    total_min = total_max = int(length)
                self.assertEqual(entry["total_min_octets"], total_min)
                if total_max is not None:
                    self.assertEqual(entry["total_max_octets"], total_max)

    def test_expected_bit_fields_match_descriptor(self):
        for expected in SPEC_EXPECTATIONS["fields"]:
            with self.subTest(message=expected["message"], field=expected["field"]):
                message = getattr(ies, expected["message"])
                field = message.DESCRIPTOR.fields_by_name[expected["field"]]
                meta = field_option(field)
                self.assertEqual(meta.bit_octet, expected["bit_octet"])
                self.assertEqual(meta.bit_msb, expected["bit_msb"])
                self.assertEqual(meta.bit_width, expected["bit_width"])
                if "value_min" in expected:
                    self.assertEqual(meta.value_min, expected["value_min"])
                if "value_max" in expected:
                    self.assertEqual(meta.value_max, expected["value_max"])

    def test_expected_enum_values_match_descriptor(self):
        enums = {
            "Non3gppPduSessionType": common.Non3gppPduSessionType,
            "PacketFilterComponentType": common.PacketFilterComponentType,
        }
        for enum_name, expected_values in SPEC_EXPECTATIONS["enums"].items():
            enum = enums[enum_name]
            for value_name, number in expected_values.items():
                with self.subTest(enum=enum_name, value=value_name):
                    self.assertEqual(enum.Value(value_name), number)

    def test_expected_message_condition_rules_are_declared_and_used(self):
        registry = {rule["id"] for rule in RULES["rules"]}
        for rule_id in SPEC_EXPECTATIONS["message_level_condition_rules"]:
            self.assertIn(rule_id, registry)
        used = {field_option(field).condition_rule_id for field in ie_fields() if field_option(field).HasField("condition_rule_id")}
        self.assertEqual(set(SPEC_EXPECTATIONS["message_level_condition_rules"]), used)

    def test_structural_rule_semantics_are_recorded(self):
        registry = {rule["id"]: rule for rule in RULES["rules"]}
        for rule_id, expectation in SPEC_EXPECTATIONS["structural_rules"].items():
            with self.subTest(rule=rule_id):
                self.assertIn(rule_id, registry)
                summary = registry[rule_id]["summary"]
                for phrase in expectation["must_mention"]:
                    self.assertIn(phrase.lower(), summary.lower())

    def test_type_1_ie_value_width_is_declared(self):
        field = message_pb2.PduSessionModificationRequest.DESCRIPTOR.fields_by_name["always_on_pdu_session_requested"]
        meta = field_option(field)
        self.assertEqual(meta.iei_width_bits, 4)
        self.assertEqual(meta.value_bits, 4)
        pending = ies.ServiceLevelAaPendingIndication.DESCRIPTOR.fields_by_name["service_level_aa_procedure_to_be_performed"]
        self.assertEqual(field_option(pending).value_bits, 4)

    def test_rtp_mmii_entry_has_length_octet(self):
        descriptor = ies.RtpMultiplexedMediaIdentificationInformationEntry.DESCRIPTOR
        self.assertEqual(field_option(descriptor.fields_by_name["length_of_value_part"]).bit_octet, 1)
        self.assertEqual(field_option(descriptor.fields_by_name["ssrc_present"]).bit_octet, 2)


class Free5gcMappingTests(unittest.TestCase):
    def test_mapping_covers_all_optional_ies(self):
        entries = MAPPING["entries"]
        self.assertEqual(len(entries), 17)
        self.assertEqual({entry["order"] for entry in entries}, set(range(5, 22)))
        summary = MAPPING["summary"]
        self.assertEqual(
            summary["structural"] + summary["partial"] + summary["opaque"] + summary["not_implemented"] + summary["absent"],
            len(entries),
        )

    def test_missing_and_unimplemented_ies_are_explicit(self):
        absent = {entry["iei_hex"] for entry in MAPPING["entries"] if entry["coverage"] == "ABSENT"}
        self.assertEqual(absent, {"73", "36", "7C"})
        unimplemented = {entry["iei_hex"] for entry in MAPPING["entries"] if entry["coverage"] == "NOT_IMPLEMENTED"}
        self.assertEqual(unimplemented, {"1F", "70", "72"})
        opaque = {entry["iei_hex"] for entry in MAPPING["entries"] if entry["coverage"] == "OPAQUE"}
        self.assertEqual(opaque, {"75", "74"})
        self.assertEqual(MAPPING["observed_message_struct"]["declared_ie_fields"], 14)

    def test_mapping_does_not_invent_support(self):
        for entry in MAPPING["entries"]:
            if entry["coverage"] == "ABSENT":
                self.assertIsNone(entry["f5gc_field"])
                self.assertIsNone(entry["f5gc_type"])
            else:
                self.assertTrue(entry["f5gc_field"])


if __name__ == "__main__":
    unittest.main()
