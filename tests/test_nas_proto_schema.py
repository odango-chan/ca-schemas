"""Validation gates for the CA NAS ProtoBuf schema (PDU Session Modification Request).

The package under test lives at:
    packages/ca/protocol/nas/v1

These tests verify exactly the ProtoBuf side of the validation:

1. schema compilation with the official protoc compiler;
2. descriptor shape and inventory consistency for all 21 information-element occurrences; the independent table-backed comparison is local-only;
3. proto3 optional presence and repeated absent / present-empty semantics;
4. oneof mutual exclusion;
5. enum wire values and open-enum forward compatibility;
6. custom-option readability and IEI / encoding metadata completeness;
7. generated Python code, .pyi stubs and an IDE-style typed example;
8. the distinction between ProtoBuf serialization and a NAS binary codec.

No test in this file claims that a 5GS NAS encoder or decoder exists.
"""

from __future__ import annotations

import hashlib
import json
import os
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
INVENTORY = json.loads((PKG / "ie-inventory.json").read_text(encoding="utf-8"))
MAPPING = json.loads((PKG / "free5gc-mapping.json").read_text(encoding="utf-8"))
RULES = json.loads((PKG / "conditional-rules.json").read_text(encoding="utf-8"))
SPEC_EXPECTATIONS = json.loads((PKG / "evidence/spec-bit-expectations.json").read_text(encoding="utf-8"))
SPEC_SOURCE_ENV = "CA_NAS_SPEC_SOURCE_DOCX"

if str(GEN) not in sys.path:
    sys.path.insert(0, str(GEN))

import nas_5gsm_common_pb2 as common  # noqa: E402
import nas_5gsm_ies_pb2 as ies  # noqa: E402
import nas_5gsm_pb2 as message_pb2  # noqa: E402
import nas_5gmm_ies_pb2 as gmm_ies  # noqa: E402
from nascodec.v1 import nas_options_pb2 as options  # noqa: E402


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


def committed_file_metadata(proto_name: str = RULE_REGISTRY_PROTO):
    for file_proto in committed_file_descriptor_set().file:
        if file_proto.name == proto_name:
            return file_proto.options.Extensions[options.nas_file]
    raise AssertionError(f"{proto_name} not found in committed descriptor set")


def registry_rules():
    return {rule.id: rule for rule in committed_file_metadata().rules}


RULE_KIND_TO_JSON = {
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
                f"--proto_path={ROOT / 'contracts'}",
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
                    f"--proto_path={ROOT / 'contracts'}",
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
        options_stub = (GEN / "nascodec/v1/nas_options_pb2.pyi").read_text(encoding="utf-8")
        self.assertIn("class NasRuleDefinition", options_stub)
        self.assertIn("length_width_rule_id", options_stub)
        self.assertIn("alternate_iei", options_stub)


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


class MobileIdentityExplicitPresenceTests(unittest.TestCase):
    """FiveGsMobileIdentity conditional zero values must not look absent."""

    OPTIONAL_FIELDS = (
        "identity_digit_1",
        "odd_even_indication",
        "supi_format",
        "suci_spare_bit8",
        "suci_spare_bit4",
        "mauri",
        "mac_spare_bits",
        "no_identity_spare_bits",
        "eui64_spare_bits",
    )

    def test_conditional_zero_capable_fields_declare_explicit_presence(self):
        descriptor = gmm_ies.FiveGsMobileIdentity.DESCRIPTOR
        for name in self.OPTIONAL_FIELDS:
            with self.subTest(field=name):
                field = descriptor.fields_by_name[name]
                self.assertTrue(field.has_presence)
                self.assertTrue(field.containing_oneof.name.startswith("_"))
                meta = field_option(field)
                self.assertEqual(meta.presence, options.NAS_IE_PRESENCE_CONDITIONAL)
                self.assertEqual(
                    meta.condition_rule_id, "R-5GMM-MOBILE-IDENTITY-OCTET1-BITS"
                )
        # A field whose only legal value is non-zero does not need explicit
        # presence and must not be changed mechanically.
        self.assertFalse(
            descriptor.fields_by_name["guti_or_stmsi_fixed_bits"].has_presence
        )

    def test_synthetic_oneofs_are_not_business_oneofs(self):
        descriptor = gmm_ies.FiveGsMobileIdentity.DESCRIPTOR
        business = [oneof for oneof in descriptor.oneofs if not oneof.name.startswith("_")]
        self.assertEqual([oneof.name for oneof in business], ["identity"])
        self.assertEqual(
            {field.name for field in business[0].fields},
            {
                "five_g_guti",
                "imei_or_imeisv",
                "suci",
                "five_g_s_tmsi",
                "mac_address",
                "eui64",
                "no_identity",
            },
        )

    def test_zero_false_enum_and_absent_survive_pb_marshal(self):
        msg = gmm_ies.FiveGsMobileIdentity()
        for name in self.OPTIONAL_FIELDS:
            self.assertFalse(msg.HasField(name), name)
        msg.supi_format = 0
        msg.odd_even_indication = False
        msg.eui64_spare_bits = 0
        msg.identity_digit_1 = 0
        msg.suci_spare_bit8 = 0
        msg.suci_spare_bit4 = 0
        msg.mauri = False
        msg.mac_spare_bits = 0
        msg.no_identity_spare_bits = 0
        for name in self.OPTIONAL_FIELDS:
            self.assertTrue(msg.HasField(name), name)

        parsed = gmm_ies.FiveGsMobileIdentity()
        parsed.ParseFromString(msg.SerializeToString())
        for name in self.OPTIONAL_FIELDS:
            self.assertTrue(parsed.HasField(name), name)
        self.assertEqual(parsed.supi_format, 0)
        self.assertFalse(parsed.odd_even_indication)
        self.assertEqual(parsed.eui64_spare_bits, 0)

        absent = gmm_ies.FiveGsMobileIdentity()
        absent.type_of_identity = gmm_ies.FIVE_GS_MOBILE_IDENTITY_TYPE_SUCI
        decoded = gmm_ies.FiveGsMobileIdentity()
        decoded.ParseFromString(absent.SerializeToString())
        self.assertEqual(
            decoded.type_of_identity, gmm_ies.FIVE_GS_MOBILE_IDENTITY_TYPE_SUCI
        )
        self.assertFalse(decoded.HasField("supi_format"))

    def test_business_oneof_selection_is_unaffected(self):
        msg = gmm_ies.FiveGsMobileIdentity()
        msg.suci.SetInParent()
        msg.supi_format = 0
        self.assertEqual(msg.WhichOneof("identity"), "suci")
        parsed = gmm_ies.FiveGsMobileIdentity()
        parsed.ParseFromString(msg.SerializeToString())
        self.assertEqual(parsed.WhichOneof("identity"), "suci")
        self.assertTrue(parsed.HasField("supi_format"))
        self.assertEqual(parsed.supi_format, 0)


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
        identifiers = rule.packet_filter_identifiers.identifiers
        identifiers.add().identifier = 1
        identifiers.add().identifier = 2
        self.assertEqual(rule.WhichOneof("packet_filter_list"), "packet_filter_identifiers")
        rule.packet_filters.packet_filters.add().identifier = 3
        self.assertEqual(rule.WhichOneof("packet_filter_list"), "packet_filters")

    def test_additional_parameter_container_oneof(self):
        parameter = ies.AdditionalParameter()
        parameter.container_identifier = 0x0023
        parameter.qos_rules_two_octet_length_support.SetInParent()
        self.assertEqual(parameter.WhichOneof("value"), "qos_rules_two_octet_length_support")
        parameter.unknown.contents = b"\x01"
        self.assertEqual(parameter.WhichOneof("value"), "unknown")

    def test_epco_two_octet_length_containers_are_ms_to_network_support_indicators(self):
        # TS 24.008 clause 10.5.6.3A, table 10.5.6.3A.1: in the MS-to-network
        # direction (this message's direction) container IDs 0023H/0024H are
        # empty support indicators with length zero; they do not carry QoS
        # rules / QoS flow descriptions values.
        cases = (
            (0x0023, "qos_rules_two_octet_length_support"),
            (0x0024, "qos_flow_descriptions_two_octet_length_support"),
        )
        for container_identifier, member in cases:
            with self.subTest(container_identifier=hex(container_identifier)):
                parameter = ies.AdditionalParameter()
                parameter.container_identifier = container_identifier
                getattr(parameter, member).SetInParent()
                self.assertEqual(parameter.WhichOneof("value"), member)
                self.assertEqual(parameter.length, 0)
                self.assertEqual(getattr(parameter, member).SerializeToString(), b"")
                # The network-to-MS value form is deliberately not declared for
                # this UE-to-network message; an unsupported form is preserved
                # by the unknown fallback rather than mis-typed.
                self.assertFalse(parameter.DESCRIPTOR.fields_by_name.get("qos_rules"))
                self.assertFalse(parameter.DESCRIPTOR.fields_by_name.get("qos_flow_descriptions"))

    def test_non3gpp_ipv6_address_or_prefix_is_exclusive(self):
        information = ies.Ipv6ConnectionInformation()
        information.ipv6_address = bytes(range(16))
        self.assertEqual(information.WhichOneof("ipv6_address_or_prefix"), "ipv6_address")
        information.ipv6_prefix.ipv6_address = bytes(range(16))
        information.ipv6_prefix.prefix_length = 64
        self.assertEqual(information.WhichOneof("ipv6_address_or_prefix"), "ipv6_prefix")
        self.assertFalse(information.HasField("ipv6_address"))
        parsed = ies.Ipv6ConnectionInformation()
        parsed.ParseFromString(information.SerializeToString())
        self.assertEqual(parsed.WhichOneof("ipv6_address_or_prefix"), "ipv6_prefix")
        self.assertEqual(parsed.ipv6_prefix.prefix_length, 64)

    def test_non3gpp_ipv4v6_ipv6_address_or_prefix_is_exclusive(self):
        information = ies.Ipv4v6ConnectionInformation()
        information.ipv6_address = bytes([1] * 16)
        self.assertEqual(information.WhichOneof("ipv6_address_or_prefix"), "ipv6_address")
        information.ipv6_prefix.ipv6_address = bytes([2] * 16)
        information.ipv6_prefix.prefix_length = 48
        self.assertEqual(information.WhichOneof("ipv6_address_or_prefix"), "ipv6_prefix")
        self.assertFalse(information.HasField("ipv6_address"))

    def test_service_level_aa_and_mbs_oneofs(self):
        parameter = ies.ServiceLevelAaParameter()
        parameter.parameter_type = common.SERVICE_LEVEL_AA_PARAMETER_TYPE_SERVICE_LEVEL_DEVICE_ID
        parameter.service_level_device_id.device_id = "device-1"
        self.assertEqual(parameter.WhichOneof("value"), "service_level_device_id")
        session = ies.MulticastMbsSessionInformation()
        session.tmgi.length_of_tmgi_contents = 6
        session.tmgi.mbms_service_id = b"\x01\x02\x03"
        session.tmgi.mcc_mnc = b"\x04\x05\x06"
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
        self.assertEqual(file_meta.schema_version, "2.4.0")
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
                # An OPTIONAL occurrence may be genuinely optional. If the
                # occurrence does carry a condition rule (most do), it must be
                # registered and cite the message-defining clause.
                if meta.HasField("condition_rule_id"):
                    self.assertIn(meta.condition_rule_id, registry)
                    self.assertTrue(meta.condition_spec_ref.startswith("TS 24.501 8.3.7."))
                if meta.format in (options.NAS_IE_FORMAT_TLV, options.NAS_IE_FORMAT_TLV_E, options.NAS_IE_FORMAT_LV, options.NAS_IE_FORMAT_LV_E):
                    expected_li = options.NAS_LENGTH_INDICATOR_TWO_OCTETS if meta.format in (options.NAS_IE_FORMAT_TLV_E, options.NAS_IE_FORMAT_LV_E) else options.NAS_LENGTH_INDICATOR_ONE_OCTET
                    self.assertEqual(meta.length_indicator, expected_li)
                else:
                    self.assertEqual(meta.length_indicator, options.NAS_LENGTH_INDICATOR_NONE)

    def test_all_rule_ids_are_registered(self):
        registry = registry_rules()
        referenced = set()

        def collect_rule_ids_from_message(value):
            """Collect every string field whose name ends in _rule_id."""
            descriptor = value.DESCRIPTOR
            for field in descriptor.fields:
                field_value = getattr(value, field.name)
                if field.name.endswith("_rule_id") and field_value:
                    referenced.add(field_value)
                if field.type == field.TYPE_MESSAGE and not field.is_repeated:
                    if value.HasField(field.name):
                        collect_rule_ids_from_message(field_value)
                elif field.type == field.TYPE_MESSAGE and field.is_repeated:
                    for item in field_value:
                        collect_rule_ids_from_message(item)

        # Every typed option reference on a field or message.
        for proto in PROTO_FILES:
            text = (PKG / proto).read_text(encoding="utf-8")
            for pattern in (
                "condition_rule_id",
                "element_layout_rule_id",
                "placement_rule_id",
                "length_width_rule_id",
                "count_rule_id",
                "length_derivation_rule_id",
                "delegation_rule_id",
                "consistency_rule_id",
                "value_layout_rule_id",
                "layout_rule_id",
            ):
                referenced.update(re.findall(pattern + r':\s*"([^"]+)"', text))
        # Rule references that only exist inside another rule payload are part
        # of the same executable graph and must also be registered.
        for rule in registry.values():
            collect_rule_ids_from_message(rule)
        self.assertTrue(referenced)
        self.assertEqual(referenced - set(registry), set(), "unregistered rule identifier")
        # The embedded registry is authoritative: every declared rule must be
        # reachable from a typed option or another rule payload, so no dead rule
        # can accumulate.
        unused = set(registry) - referenced
        self.assertEqual(unused, set(), "registered rule is not referenced by any typed option")
        # The legacy IEI rule is now referenced from (nas).alternate_iei, which
        # is a typed option field rather than a free-form note.
        self.assertIn("R-MAPPED-EPS-LEGACY-IEI-7F", referenced)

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
            ies.AdditionalParameter.DESCRIPTOR,
            ies.QosRule.DESCRIPTOR,
            ies.ServiceLevelAaServerAddress.DESCRIPTOR,
            ies.Ipv6ConnectionInformation.DESCRIPTOR,
            ies.Ipv4v6ConnectionInformation.DESCRIPTOR,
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
    """Independent specification comparisons.

    Bit/enum expectations remain in the reviewed CA expectation file and run in CI.
    The two table-backed comparisons require the hash-pinned external DOCX source;
    they generate a temporary fixture outside the repository and are skipped in CI
    when CA_NAS_SPEC_SOURCE_DOCX is not provisioned.
    """

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.spec_rows_data = None
        cls._spec_fixture_tempdir = None
        source = os.environ.get(SPEC_SOURCE_ENV)
        if source:
            cls._spec_fixture_tempdir = tempfile.TemporaryDirectory(prefix="ca-nas-spec-")
            output = Path(cls._spec_fixture_tempdir.name) / "nas-spec-fixture.json"
            subprocess.run(
                [sys.executable, str(ROOT / "scripts/generate_nas_spec_fixture.py"),
                 "--source-docx", source, "--output", str(output)],
                check=True,
            )
            cls.spec_rows_data = json.loads(output.read_text(encoding="utf-8"))["rows"]

    @classmethod
    def tearDownClass(cls):
        if cls._spec_fixture_tempdir is not None:
            cls._spec_fixture_tempdir.cleanup()
        super().tearDownClass()

    def spec_rows(self):
        return self.spec_rows_data or []

    @unittest.skipUnless(os.environ.get(SPEC_SOURCE_ENV),
        "requires CA_NAS_SPEC_SOURCE_DOCX pointing to the hash-pinned external TS 24.501 DOCX")
    def test_spec_table_fixture_matches_descriptor(self):
        rows = self.spec_rows()
        self.assertEqual(len(rows), 21)
        self.assertEqual(sum(1 for row in rows if row["presence"] == "M"), 4)
        self.assertEqual(sum(1 for row in rows if row["presence"] == "O"), 17)
        by_field = {entry["proto_field"]: entry for entry in INVENTORY["entries"]}
        descriptor = message_pb2.PduSessionModificationRequest.DESCRIPTOR
        for index, row in enumerate(rows, start=1):
            iei_token, name, presence, fmt, length = row["iei"], row["name"], row["presence"], row["format"], row["length"]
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

    # The reference type name in table 8.3.7.1.1 is the specification's type
    # name; it differs from the ProtoBuf IE message name for three rows. The
    # mapping is explicit so a wrong IE/clause pairing cannot pass silently.
    REFERENCE_TYPE_ALIASES = {
        "QoS rules": "Requested QoS rules",
        "QoS flow descriptions": "Requested QoS flow descriptions",
        "Header compression configuration": "IP header compression configuration",
    }

    @unittest.skipUnless(os.environ.get(SPEC_SOURCE_ENV),
        "requires CA_NAS_SPEC_SOURCE_DOCX pointing to the hash-pinned external TS 24.501 DOCX")
    def test_type_reference_column_maps_to_schema_clause(self):
        rows = self.spec_rows()
        self.assertEqual(len(rows), 21)
        by_field = {entry["proto_field"]: entry for entry in INVENTORY["entries"]}
        descriptor = message_pb2.PduSessionModificationRequest.DESCRIPTOR
        for index, row in enumerate(rows, start=1):
            iei_token, name, reference = row["iei"], row["name"], row["reference"]
            with self.subTest(row=name):
                match = re.match(r"^(?P<type>.+?)\s+(?P<clause>\d+(?:\.\d+)+)$", reference)
                self.assertIsNotNone(match, reference)
                reference_type = match.group("type")
                clause = match.group("clause")
                field = [f for f in descriptor.fields if f.number == index][0]
                entry = by_field[field.name]
                meta = field_option(field)
                # The schema clause recorded for the occurrence must be the
                # clause given by the table's Type/Reference column.
                self.assertEqual(entry["spec_clause_ie"], clause)
                if entry["iei"] is None:
                    self.assertEqual(meta.spec_clause, f"TS 24.501 {clause}")
                    self.assertIsNone(entry["proto_message"])
                else:
                    self.assertEqual(meta.spec_table, "8.3.7.1.1")
                    ie_meta = message_ie_option(field.message_type)
                    self.assertEqual(ie_meta.clause, clause)
                    expected_type = self.REFERENCE_TYPE_ALIASES.get(reference_type, reference_type)
                    self.assertEqual(ie_meta.name, expected_type)
                    self.assertTrue(ie_meta.table, "the IE message must name its defining table/figure")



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

    def test_max_packet_filters_records_both_decode_and_encode_defects(self):
        entry = next(item for item in MAPPING["entries"] if item["order"] == 7)
        self.assertEqual(entry["name"], "Maximum number of supported packet filters")
        defects = {defect["direction"]: defect["detail"] for defect in entry["defects"]}
        self.assertEqual(set(defects), {"DECODE", "ENCODE"})
        self.assertIn("second value octet", defects["DECODE"].lower())
        self.assertIn("marshalbinary", defects["ENCODE"].lower())
        self.assertIn("one value octet", defects["ENCODE"].lower())
        self.assertIn("two value octets", defects["ENCODE"].lower())


class EmbeddedRuleRegistryTests(unittest.TestCase):
    """The rule registry is part of the schema, carried by the descriptor set."""

    def test_descriptor_carries_the_authoritative_registry(self):
        meta = committed_file_metadata()
        self.assertEqual(meta.schema_version, "2.4.0")
        self.assertEqual(meta.rules_registry_version, 8)
        self.assertTrue(meta.rules_registry_description)
        ids = [rule.id for rule in meta.rules]
        self.assertEqual(len(ids), len(set(ids)), "duplicate rule id")
        self.assertGreaterEqual(len(ids), 50)
        self.assertEqual(ids, [rule["id"] for rule in RULES["rules"]],
                         "conditional-rules.json is a projection of (nas_file).rules")

    def test_projection_matches_the_descriptor(self):
        meta = committed_file_metadata()
        projection = {rule["id"]: rule for rule in RULES["rules"]}
        self.assertEqual(RULES["registry_version"], meta.rules_registry_version)
        self.assertEqual(RULES["schema_version"], meta.schema_version)
        self.assertIn("nas_rules.proto", RULES["authoritative_source"])
        for rule in meta.rules:
            entry = projection[rule.id]
            with self.subTest(rule=rule.id):
                self.assertEqual(entry["kind"], RULE_KIND_TO_JSON[options.NasRuleKind.Name(rule.kind)])
                self.assertEqual(entry["spec_ref"], rule.spec_ref)
                self.assertEqual(entry["summary"], rule.summary)
                self.assertEqual(rule.HasField("length_width"), "length_width" in entry)
                self.assertEqual(rule.HasField("alternate_iei"), "alternate_iei" in entry)
                if rule.HasField("length_width"):
                    payload = entry["length_width"]
                    self.assertEqual(
                        payload["default_width"],
                        WIDTH_TO_JSON[options.NasLengthIndicator.Name(rule.length_width.default_width)],
                    )
                    self.assertEqual(len(payload["cases"]), len(rule.length_width.cases))
                    for json_case, case in zip(payload["cases"], rule.length_width.cases):
                        self.assertEqual(json_case["discriminator_field"], case.discriminator_field)
                        self.assertEqual(json_case["when_value"], case.when_value)
                        self.assertEqual(
                            json_case["width"],
                            WIDTH_TO_JSON[options.NasLengthIndicator.Name(case.width)],
                        )
                        self.assertEqual(
                            json_case["direction"],
                            DIRECTION_TO_JSON[options.NasMessageDirection.Name(case.direction)],
                        )
                if rule.HasField("alternate_iei"):
                    payload = entry["alternate_iei"]
                    self.assertEqual(payload["primary_iei"], rule.alternate_iei.primary_iei)
                    self.assertEqual(payload["alternate_iei"], rule.alternate_iei.alternate_iei)
                    self.assertEqual(payload["iei_width_bits"], rule.alternate_iei.iei_width_bits)
                    self.assertEqual(payload["message_type_code"], rule.alternate_iei.message_type_code)
                    self.assertEqual(payload["message_name"], rule.alternate_iei.message_name)

    def test_structured_rule_kinds_carry_their_payload(self):
        rules = registry_rules()
        for rule in rules.values():
            kind = options.NasRuleKind.Name(rule.kind)
            if kind == "NAS_RULE_KIND_LENGTH_WIDTH":
                self.assertTrue(rule.HasField("length_width"), rule.id)
                self.assertNotEqual(rule.length_width.default_width, options.NAS_LENGTH_INDICATOR_NONE)
                for case in rule.length_width.cases:
                    self.assertTrue(case.discriminator_field, rule.id)
            elif kind == "NAS_RULE_KIND_ALTERNATE_IEI":
                self.assertTrue(rule.HasField("alternate_iei"), rule.id)
            else:
                self.assertFalse(rule.HasField("length_width"), rule.id)
                self.assertFalse(rule.HasField("alternate_iei"), rule.id)


class AlternateIeiTests(unittest.TestCase):
    def test_legacy_iei_7f_is_structured_on_the_mapped_eps_field(self):
        descriptor = message_pb2.PduSessionModificationRequest.DESCRIPTOR
        meta = field_option(descriptor.fields_by_name["mapped_eps_bearer_contexts"])
        self.assertEqual(meta.iei, 0x75)
        alternates = list(meta.alternate_iei)
        self.assertEqual(len(alternates), 1)
        alternate = alternates[0]
        self.assertEqual(alternate.iei, 0x7F)
        self.assertEqual(alternate.iei_width_bits, 8)
        self.assertEqual(alternate.condition_rule_id, "R-MAPPED-EPS-LEGACY-IEI-7F")
        self.assertIn("8.3.7.1.1", alternate.spec_ref)
        rule = registry_rules()[alternate.condition_rule_id]
        self.assertEqual(options.NasRuleKind.Name(rule.kind), "NAS_RULE_KIND_ALTERNATE_IEI")
        self.assertEqual(rule.alternate_iei.primary_iei, meta.iei)
        self.assertEqual(rule.alternate_iei.alternate_iei, alternate.iei)
        self.assertEqual(rule.alternate_iei.iei_width_bits, alternate.iei_width_bits)
        self.assertEqual(rule.alternate_iei.message_type_code, 0xC9)
        self.assertEqual(rule.alternate_iei.message_name, "PDU SESSION MODIFICATION REQUEST")

    def test_only_the_mapped_eps_occurrence_declares_an_alternate_iei(self):
        for field in message_pb2.PduSessionModificationRequest.DESCRIPTOR.fields:
            meta = field_option(field)
            if field.name == "mapped_eps_bearer_contexts":
                continue
            self.assertEqual(len(meta.alternate_iei), 0, field.name)


class DiscriminatorSourceTests(unittest.TestCase):
    @staticmethod
    def oneof_members(descriptor):
        for oneof in descriptor.oneofs:
            # proto3 optional scalars create synthetic single-member oneofs
            # named with a leading underscore; they are not discriminator
            # oneofs.
            if oneof.name.startswith("_"):
                continue
            for field in oneof.fields:
                yield oneof.name, field, field_option(field)

    def test_every_oneof_member_declares_a_discriminator_source(self):
        for descriptor in (
            ies.PacketFilterComponent.DESCRIPTOR,
            ies.QosFlowParameter.DESCRIPTOR,
            ies.AdditionalParameter.DESCRIPTOR,
            ies.ServiceLevelAaParameter.DESCRIPTOR,
            ies.MulticastMbsSessionInformation.DESCRIPTOR,
            ies.Non3gppDevice.DESCRIPTOR,
            ies.QosRule.DESCRIPTOR,
            ies.ServiceLevelAaServerAddress.DESCRIPTOR,
            ies.Ipv6ConnectionInformation.DESCRIPTOR,
            ies.Ipv4v6ConnectionInformation.DESCRIPTOR,
        ):
            for oneof_name, field, meta in self.oneof_members(descriptor):
                with self.subTest(message=descriptor.name, oneof=oneof_name, field=field.name):
                    self.assertIsNotNone(meta)
                    self.assertNotEqual(
                        meta.discriminator_source_kind,
                        options.NAS_DISCRIMINATOR_SOURCE_KIND_UNSPECIFIED,
                    )

    def test_sibling_and_ancestor_sources_name_their_field_and_message(self):
        cases = [
            (ies.QosFlowParameter.DESCRIPTOR, "NAS_DISCRIMINATOR_SOURCE_KIND_SIBLING_FIELD",
             "identifier", "ca.protocol.nas.v1.QosFlowParameter"),
            (ies.AdditionalParameter.DESCRIPTOR, "NAS_DISCRIMINATOR_SOURCE_KIND_SIBLING_FIELD",
             "container_identifier", "ca.protocol.nas.v1.AdditionalParameter"),
            (ies.ServiceLevelAaParameter.DESCRIPTOR, "NAS_DISCRIMINATOR_SOURCE_KIND_SIBLING_FIELD",
             "parameter_type", "ca.protocol.nas.v1.ServiceLevelAaParameter"),
            (ies.MulticastMbsSessionInformation.DESCRIPTOR, "NAS_DISCRIMINATOR_SOURCE_KIND_SIBLING_FIELD",
             "type_of_multicast_mbs_session_id", "ca.protocol.nas.v1.MulticastMbsSessionInformation"),
            (ies.Non3gppDevice.DESCRIPTOR, "NAS_DISCRIMINATOR_SOURCE_KIND_ANCESTOR_FIELD",
             "pdu_session_type", "ca.protocol.nas.v1.Non3gppDeviceInformation"),
            (ies.QosRule.DESCRIPTOR, "NAS_DISCRIMINATOR_SOURCE_KIND_SIBLING_FIELD",
             "rule_operation_code", "ca.protocol.nas.v1.QosRule"),
            (ies.Ipv6ConnectionInformation.DESCRIPTOR, "NAS_DISCRIMINATOR_SOURCE_KIND_SIBLING_FIELD",
             "ipv6_prefix_present", "ca.protocol.nas.v1.Ipv6ConnectionInformation"),
            (ies.Ipv4v6ConnectionInformation.DESCRIPTOR, "NAS_DISCRIMINATOR_SOURCE_KIND_SIBLING_FIELD",
             "ipv6_address_or_prefix_presence", "ca.protocol.nas.v1.Ipv4v6ConnectionInformation"),
        ]
        for descriptor, expected_kind, source_field, source_message in cases:
            for oneof_name, field, meta in self.oneof_members(descriptor):
                with self.subTest(message=descriptor.name, oneof=oneof_name, field=field.name):
                    self.assertEqual(options.NasDiscriminatorSourceKind.Name(meta.discriminator_source_kind), expected_kind)
                    self.assertEqual(meta.discriminator_source_field, source_field)
                    self.assertEqual(meta.discriminator_source_message, source_message)

    def test_service_level_aa_server_address_is_selected_by_address_type(self):
        descriptor = ies.ServiceLevelAaServerAddress.DESCRIPTOR
        address_type = field_option(descriptor.fields_by_name["address_type"])
        self.assertEqual(address_type.value_source, "wire")
        members = list(self.oneof_members(descriptor))
        self.assertEqual(len(members), 4)
        for oneof_name, field, meta in members:
            with self.subTest(field=field.name):
                self.assertEqual(oneof_name, "address")
                self.assertTrue(meta.HasField("discriminator"))
                self.assertEqual(
                    options.NasDiscriminatorKind.Name(meta.discriminator_kind),
                    "NAS_DISCRIMINATOR_KIND_SERVICE_LEVEL_AA_SERVER_ADDRESS_TYPE",
                )
                self.assertEqual(
                    options.NasDiscriminatorSourceKind.Name(meta.discriminator_source_kind),
                    "NAS_DISCRIMINATOR_SOURCE_KIND_SIBLING_FIELD",
                )
                self.assertEqual(meta.discriminator_source_field, "address_type")
                self.assertEqual(
                    meta.discriminator_source_message,
                    "ca.protocol.nas.v1.ServiceLevelAaServerAddress",
                )

    def test_wire_type_discriminator_has_no_separate_source_field(self):
        for oneof_name, field, meta in self.oneof_members(ies.PacketFilterComponent.DESCRIPTOR):
            with self.subTest(field=field.name):
                self.assertEqual(
                    options.NasDiscriminatorSourceKind.Name(meta.discriminator_source_kind),
                    "NAS_DISCRIMINATOR_SOURCE_KIND_WIRE_TYPE_OCTET",
                )
                self.assertFalse(meta.HasField("discriminator_source_field"))
                self.assertFalse(meta.HasField("discriminator_source_message"))


class LengthWidthRuleTests(unittest.TestCase):
    def test_length_width_ids_are_independent_metadata(self):
        rules = registry_rules()
        expectations = [
            (ies.ProtocolConfigurationOption.DESCRIPTOR, "length", "R-EPCO-PROTOCOL-OPTION-LENGTH-WIDTH"),
            (ies.AdditionalParameter.DESCRIPTOR, "length", "R-EPCO-CONTAINER-LENGTH-WIDTH"),
            (ies.ServiceLevelAaParameter.DESCRIPTOR, "length", "R-SERVICE-LEVEL-AA-PARAMETER-LENGTH-WIDTH"),
        ]
        for descriptor, field_name, rule_id in expectations:
            meta = field_option(descriptor.fields_by_name[field_name])
            with self.subTest(message=descriptor.name, field=field_name):
                self.assertEqual(meta.length_width_rule_id, rule_id)
                self.assertEqual(
                    options.NasRuleKind.Name(rules[rule_id].kind),
                    "NAS_RULE_KIND_LENGTH_WIDTH",
                )
                # A length width is never expressed through a presence rule,
                # except for the Service-level-AA parameter whose embedded type
                # decides whether a length field exists at all.
                if descriptor.name != "ServiceLevelAaParameter":
                    self.assertFalse(meta.HasField("condition_rule_id"))
                else:
                    self.assertEqual(
                        meta.condition_rule_id,
                        "R-SERVICE-LEVEL-AA-PARAMETER-LENGTH-PRESENCE",
                    )
        # The untyped ePCO container is framed by the enclosing
        # AdditionalParameter length field, so it carries no length field of
        # its own any more.
        unknown_fields = {field.name for field in ies.UnknownAdditionalParameter.DESCRIPTOR.fields}
        self.assertEqual(unknown_fields, {"contents"})

    def test_epco_inner_length_width_cases(self):
        rules = registry_rules()
        rule = rules["R-EPCO-CONTAINER-LENGTH-WIDTH"]
        self.assertEqual(
            WIDTH_TO_JSON[options.NasLengthIndicator.Name(rule.length_width.default_width)],
            "one-octet",
        )
        cases = {
            (
                case.discriminator_field,
                case.when_value,
                DIRECTION_TO_JSON[options.NasMessageDirection.Name(case.direction)],
            ): WIDTH_TO_JSON[options.NasLengthIndicator.Name(case.width)]
            for case in rule.length_width.cases
        }
        self.assertEqual(len(cases), 16)
        for value in (0x0023, 0x0024, 0x0030, 0x0031, 0x0032, 0x0041, 0x0051, 0x0056):
            self.assertEqual(cases[("container_identifier", value, "network-to-ms")], "two-octets")
        for value in (0x0023, 0x0024, 0x0030, 0x0031, 0x0032):
            self.assertEqual(cases[("container_identifier", value, "ms-to-network")], "one-octet")
        for value in (0x0041, 0x0051, 0x0056):
            self.assertEqual(cases[("container_identifier", value, "ms-to-network")], "two-octets")
        unit = rules["R-EPCO-PROTOCOL-OPTION-LENGTH-WIDTH"]
        self.assertEqual(
            WIDTH_TO_JSON[options.NasLengthIndicator.Name(unit.length_width.default_width)],
            "one-octet",
        )
        self.assertEqual(len(unit.length_width.cases), 0)

    def test_service_level_aa_parameter_length_width_cases(self):
        rule = registry_rules()["R-SERVICE-LEVEL-AA-PARAMETER-LENGTH-WIDTH"]
        self.assertEqual(
            WIDTH_TO_JSON[options.NasLengthIndicator.Name(rule.length_width.default_width)],
            "one-octet",
        )
        cases = {
            case.when_value: (
                case.discriminator_field,
                WIDTH_TO_JSON[options.NasLengthIndicator.Name(case.width)],
                DIRECTION_TO_JSON[options.NasMessageDirection.Name(case.direction)],
            )
            for case in rule.length_width.cases
        }
        for value in (0x10, 0x20, 0x30, 0x40, 0x50):
            self.assertEqual(cases[value], ("parameter_type", "one-octet", "unspecified"))
        self.assertEqual(cases[0x70], ("parameter_type", "two-octets", "unspecified"))
        self.assertEqual(cases[0x0A], ("parameter_type", "none", "unspecified"))


class SpecConflictTests(unittest.TestCase):
    def test_non_3gpp_delay_budget_conflict_is_structured(self):
        meta = message_ie_option(ies.Non3gppDelayBudget.DESCRIPTOR)
        conflicts = list(meta.spec_conflicts)
        self.assertEqual(len(conflicts), 2)
        conflict = next(
            item for item in conflicts if item.id == "C-NON-3GPP-DELAY-BUDGET-MIN-LENGTH"
        )
        self.assertIn("8 octets", conflict.clause_assertion)
        self.assertIn("6", conflict.table_assertion)
        self.assertIn("value_min_octets 3", conflict.schema_resolution)
        self.assertEqual(meta.value_min_octets, 3)
        self.assertEqual(
            options.NasSpecConflictTreatment.Name(conflict.validator_treatment),
            "NAS_SPEC_CONFLICT_TREATMENT_DO_NOT_ENFORCE_PENDING_REVIEW",
        )
        # The second recorded conflict is the packet filter list boundary.
        boundary_conflict = next(
            item
            for item in conflicts
            if item.id == "C-NON-3GPP-DELAY-BUDGET-PF-LIST-BOUNDARY"
        )
        self.assertEqual(
            options.NasSpecConflictTreatment.Name(boundary_conflict.validator_treatment),
            "NAS_SPEC_CONFLICT_TREATMENT_DO_NOT_ENFORCE_PENDING_REVIEW",
        )
        self.assertEqual(
            set(boundary_conflict.rule_ids),
            {
                "R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT",
                "R-PACKET-FILTER-LIST-LAYOUT",
            },
        )
        # A strict validator must not report the disputed minimum as an
        # unconditional normative conclusion.
        self.assertNotEqual(
            conflict.validator_treatment,
            options.NAS_SPEC_CONFLICT_TREATMENT_ENFORCE,
        )
        field = message_pb2.PduSessionModificationRequest.DESCRIPTOR.fields_by_name[
            "non_3gpp_delay_budget"
        ]
        self.assertEqual(field_option(field).value_min_octets, 3)

    def test_conflicts_are_recorded_only_where_they_are_modelled(self):
        expected = {
            "Non3gppDelayBudget": 2,
            "RequestedQosRules": 2,
            "ServiceLevelAaContainer": 2,
            "RemoteUeContextList": 1,
            "EcsAddress": 1,
        }
        for message in ies.DESCRIPTOR.message_types_by_name.values():
            options_value = message.GetOptions()
            if not options_value.HasExtension(options.nas_ie):
                continue
            conflicts = options_value.Extensions[options.nas_ie].spec_conflicts
            self.assertEqual(len(conflicts), expected.get(message.name, 0), message.name)
        # The former TMGI width conflict was wrong and must not come back: the
        # embedded TMGI carries the TS 24.008 length octet, so its boundary is
        # derivable.
        self.assertNotIn(
            "C-MBS-TMGI-LENGTH",
            {
                conflict.id
                for message in ies.DESCRIPTOR.message_types_by_name.values()
                for conflict in message.GetOptions().Extensions[options.nas_ie].spec_conflicts
                if message.GetOptions().HasExtension(options.nas_ie)
            },
        )


class MandatoryHeaderPresenceTests(unittest.TestCase):
    HEADER_FIELDS = (
        "extended_protocol_discriminator",
        "pdu_session_identity",
        "procedure_transaction_identity",
        "message_type",
    )

    def test_policy_is_declared(self):
        descriptor = message_pb2.PduSessionModificationRequest.DESCRIPTOR
        policy = descriptor.GetOptions().Extensions[options.nas_message].mandatory_header_presence_policy
        self.assertTrue(policy)
        lowered = policy.lower()
        self.assertIn("implicit presence", lowered)
        self.assertIn("always present", lowered)
        self.assertIn("must never", lowered)

    def test_header_fields_have_no_protobuf_presence_but_are_metadata_mandatory(self):
        descriptor = message_pb2.PduSessionModificationRequest.DESCRIPTOR
        for name in self.HEADER_FIELDS:
            field = descriptor.fields_by_name[name]
            meta = field_option(field)
            with self.subTest(field=name):
                self.assertFalse(field.has_presence, "header fields are plain proto3 scalars")
                self.assertEqual(meta.presence, options.NAS_IE_PRESENCE_MANDATORY)
                self.assertEqual(meta.format, options.NAS_IE_FORMAT_V)
                self.assertFalse(meta.HasField("iei"))
                self.assertEqual(meta.value_min_octets, 1)
                self.assertEqual(meta.value_max_octets, 1)
                message = message_pb2.PduSessionModificationRequest()
                with self.assertRaises(ValueError):
                    message.HasField(name)

    def test_mandatory_value_part_fields_declare_mandatory_metadata(self):
        # The integrity protection maximum data rate value part is always two
        # octets and each rate octet is mandatory. proto3 optional presence is
        # used only to keep "unset" distinguishable from the enum zero value
        # during authoring; the schema metadata must still say MANDATORY.
        descriptor = ies.IntegrityProtectionMaximumDataRate.DESCRIPTOR
        for name in ("uplink", "downlink"):
            field = descriptor.fields_by_name[name]
            meta = field_option(field)
            with self.subTest(field=name):
                self.assertTrue(field.has_presence)
                self.assertEqual(meta.presence, options.NAS_IE_PRESENCE_MANDATORY)
                self.assertEqual(meta.bit_width, 8)

    def test_default_zero_is_not_a_valid_encoded_header_value(self):
        descriptor = message_pb2.PduSessionModificationRequest.DESCRIPTOR
        epd_values = {value.number for value in common.ExtendedProtocolDiscriminator.DESCRIPTOR.values}
        message_type_values = {value.number for value in common.NasMessageType.DESCRIPTOR.values}
        self.assertNotIn(0, epd_values - {0})
        self.assertNotIn(0, message_type_values - {0})
        header_types = {
            "extended_protocol_discriminator": common.ExtendedProtocolDiscriminator,
            "message_type": common.NasMessageType,
        }
        for name, enum in header_types.items():
            field = descriptor.fields_by_name[name]
            self.assertEqual(field.enum_type, enum.DESCRIPTOR)
            self.assertNotIn(0, {value.number for value in enum.DESCRIPTOR.values} - {0})


class QosFlowBitRateMandatoryTests(unittest.TestCase):
    """P1 closure: TS 24.501 9.11.4.12, figure 9.11.4.12.4 / table 9.11.4.12.1.

    A GFBR/MFBR parameter contains one unit octet followed by a 16-bit value.
    Both parts are mandatory, so the parameter contents are exactly three
    octets. A DescriptorSet-driven decoder can only reject shortened contents
    when the schema declares this; an implicit-presence scalar that starts
    beyond the received contents would otherwise be skipped.

    Unit coding 0 is a receive/transmit split: table 9.11.4.12.1 marks it as not
    used for sending, but NOTE 2 of the current Release says a receiver must
    interpret a received 0 as a 1 Kbps unit. A generic value_min rejects in both
    directions, so the schema must not carry one on unit; the raw 0 stays in the
    ProtoBuf message and the 1 Kbps interpretation is a consumer concern.
    """

    def test_unit_is_mandatory_and_receives_coding_zero(self):
        field = ies.QosFlowBitRate.DESCRIPTOR.fields_by_name["unit"]
        meta = field_option(field)
        self.assertIsNotNone(meta)
        self.assertEqual(meta.presence, options.NAS_IE_PRESENCE_MANDATORY)
        # No value range: the same metadata is used by Decode and Encode, so a
        # value_min would also reject a full three-octet unit=0 receive
        # parameter that NOTE 2 requires the receiver to interpret as 1 Kbps.
        self.assertFalse(meta.HasField("value_min"))
        self.assertFalse(meta.HasField("value_max"))
        # Round 2: the unit is a discrete code-point domain and is now a
        # ProtoBuf enum; field number and cardinality are unchanged.
        self.assertEqual(field.number, 1)
        self.assertEqual(field.type, descriptor_pb2.FieldDescriptorProto.TYPE_ENUM)
        self.assertFalse(field.has_presence, "unit must stay a plain proto3 scalar")
        self.assertIn("NOTE 2", meta.notes)
        self.assertIn("1 Kbps", meta.notes)

    def test_value_is_mandatory_16_bit_and_zero_is_legal(self):
        field = ies.QosFlowBitRate.DESCRIPTOR.fields_by_name["value"]
        meta = field_option(field)
        self.assertIsNotNone(meta)
        self.assertEqual(meta.presence, options.NAS_IE_PRESENCE_MANDATORY)
        # value 0 is a legal bit rate; the unit coding is a separate field.
        self.assertFalse(meta.HasField("value_min"))
        self.assertFalse(meta.HasField("value_max"))
        self.assertEqual(field.number, 2)
        self.assertEqual(field.type, descriptor_pb2.FieldDescriptorProto.TYPE_UINT32)
        self.assertFalse(field.has_presence, "value must stay a plain proto3 scalar")

    def test_contents_are_exactly_three_contiguous_octets(self):
        unit = field_option(ies.QosFlowBitRate.DESCRIPTOR.fields_by_name["unit"])
        value = field_option(ies.QosFlowBitRate.DESCRIPTOR.fields_by_name["value"])
        self.assertEqual((unit.bit_octet, unit.bit_msb, unit.bit_width), (1, 8, 8))
        self.assertEqual((value.bit_octet, value.bit_msb, value.bit_width), (2, 8, 16))
        self.assertEqual(unit.bit_width + value.bit_width, 24)
        # The two fields are adjacent: unit covers bits 0..7, value bits 8..23.
        self.assertEqual((value.bit_octet - 1) * 8, unit.bit_width)


class RightsProvenanceTests(unittest.TestCase):
    def test_rights_status_stays_review_required(self):
        self.assertFalse((PKG / "evidence/spec-table-8.3.7.1.1.txt").exists())
        conformance = json.loads((PKG / "evidence/conformance.json").read_text(encoding="utf-8"))
        self.assertTrue(conformance["rights_status"].startswith("review-required"))
        readme = (PKG / "README.md").read_text(encoding="utf-8")
        self.assertIn("review-required", readme)
        rights_doc = ROOT / "docs/nas-rights-risk.md"
        self.assertTrue(rights_doc.is_file(), "the rights risk document must exist")
        self.assertIn("review-required", rights_doc.read_text(encoding="utf-8"))
        # Within the NAS package no artefact may record an approved rights
        # state; the release gate value is described only in the repository
        # rights policy, not claimed for this package.
        for path in PKG.rglob("*"):
            if not path.is_file() or "generated" in path.parts or "__pycache__" in path.parts:
                continue
            try:
                text = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            self.assertNotIn("rights_status: approved", text, path)
            self.assertNotIn('"rights_status": "approved"', text, path)

    def test_local_spec_fixture_policy_is_hash_pinned_and_local_only(self):
        toolchain = json.loads((PKG / "evidence/toolchain.json").read_text(encoding="utf-8"))
        spec = toolchain["source_specifications"]["3GPP TS 24.501"]
        local = toolchain["local_spec_fixture"]
        self.assertEqual(local["source_sha256"], spec["internal_snapshot"]["sha256"])
        self.assertEqual(local["source_environment_variable"], SPEC_SOURCE_ENV)
        self.assertEqual(local["expected_total_rows"], 21)
        self.assertEqual(local["expected_mandatory_rows"], 4)
        self.assertEqual(local["expected_optional_ie_rows"], 17)
        self.assertIn("8.3.7.1.1", local["table_caption"])
        self.assertIn("outside the repository", local["output_policy"])
        self.assertIn("skip", local["ci_policy"])

    def test_public_contract_is_pinned_to_a_commit_and_byte_digest(self):
        toolchain = json.loads((PKG / "evidence/toolchain.json").read_text(encoding="utf-8"))
        contracts = toolchain["public_contracts"]["contracts"]
        record = contracts["nascodec/v1/nas_options.proto"]
        self.assertEqual(record["repository"], "odango-chan/nas-codec")
        self.assertEqual(record["path"], "contracts/nascodec/v1/nas_options.proto")
        self.assertRegex(record["commit"], r"^[a-f0-9]{40}$")
        self.assertRegex(record["sha256"], r"^[a-f0-9]{64}$")
        vendored = ROOT / record["vendored_at"].split(" (")[0]
        self.assertTrue(vendored.is_file(), "the pinned public contract must be vendored")
        self.assertEqual(
            hashlib.sha256(vendored.read_bytes()).hexdigest(), record["sha256"]
        )
        self.assertEqual(vendored.stat().st_size, record["bytes"])
        # No local duplicate of the option declarations may remain in the package.
        self.assertFalse((PKG / "nas_options.proto").exists())
        self.assertEqual(sorted(p.name for p in PKG.glob("nas_*.proto")),
                         sorted(["nas_5gsm.proto", "nas_5gsm_common.proto", "nas_5gsm_ies.proto",
                                 "nas_5gmm.proto", "nas_5gmm_common.proto", "nas_5gmm_ies.proto",
                                 "nas_common_ies.proto", "nas_rules.proto"]))

    def test_official_version_date_and_internal_snapshot_are_recorded_separately(self):
        toolchain = json.loads((PKG / "evidence/toolchain.json").read_text(encoding="utf-8"))
        ts24_501 = toolchain["source_specifications"]["3GPP TS 24.501"]
        self.assertEqual(ts24_501["official_version"], "V19.6.2")
        self.assertRegex(ts24_501["official_version_date"], r"^\d{4}-\d{2}-\d{2}$")
        self.assertRegex(ts24_501["official_archive"]["sha256"], r"^[a-f0-9]{64}$")
        snapshot = ts24_501["internal_snapshot"]
        self.assertRegex(snapshot["imported_at"], r"^\d{4}-\d{2}-\d{2}T")
        self.assertRegex(snapshot["sha256"], r"^[a-f0-9]{64}$")
        self.assertNotEqual(
            ts24_501["official_version_date"],
            snapshot["imported_at"][:10],
            "the official version date and the internal snapshot date are distinct facts",
        )
        self.assertNotEqual(snapshot["sha256"], ts24_501["official_archive"]["docx_sha256"])
        self.assertIn("3GPP FTP", ts24_501["official_version_date_source"])
        self.assertIn("env-openamsm", snapshot["imported_at_source"])


class CiProvisioningTests(unittest.TestCase):
    def test_ci_provisions_protoc_and_runs_the_drift_gate(self):
        workflow = (ROOT / ".github/workflows/validate.yml").read_text(encoding="utf-8")
        self.assertIn('proto_version="37.0"', workflow)
        self.assertIn("linux-x86_64.zip", workflow)
        self.assertIn("sha256sum --check", workflow)
        self.assertIn("afa8f4004b4c8f446c03359258f6819d57bf061e6a92d5d52b42949a28c6ba88", workflow)
        self.assertIn("generate_nas_proto.py --check", workflow)
        self.assertIn("tests.test_nas_proto_schema", workflow)
        self.assertIn("tests.test_nas_spec_fixture", workflow)
        self.assertIn("CA_NAS_SPEC_SOURCE_DOCX", workflow)
        self.assertIn("NAS_PROTOC", workflow)

    def test_pyright_is_documented_as_not_part_of_ci(self):
        conformance = json.loads((PKG / "evidence/conformance.json").read_text(encoding="utf-8"))
        self.assertFalse(conformance["runtime_scope"]["ci_environment"]["pyright_in_ci"])
        report = json.loads((PKG / "evidence/pyright-report.json").read_text(encoding="utf-8"))
        self.assertIn("local", report["interpretation"].lower())


class VersionConsistencyTests(unittest.TestCase):
    def test_all_schema_files_declare_the_same_version(self):
        for proto in PROTO_FILES:
            meta = committed_file_metadata(proto)
            self.assertEqual(meta.schema_version, "2.4.0", proto)
        self.assertEqual(INVENTORY["schema_version"], "2.4.0")
        conformance = json.loads((PKG / "evidence/conformance.json").read_text(encoding="utf-8"))
        self.assertEqual(conformance["schema_version"], "2.4.0")
        self.assertEqual(RULES["schema_version"], "2.4.0")

    def test_all_nas_messages_declare_the_file_schema_version(self):
        for file_proto in committed_file_descriptor_set().file:
            file_meta = (
                file_proto.options.Extensions[options.nas_file]
                if file_proto.options.HasExtension(options.nas_file)
                else None
            )
            if file_meta is None:
                continue
            for msg in file_proto.message_type:
                if not msg.options.HasExtension(options.nas_message):
                    continue
                meta = msg.options.Extensions[options.nas_message]
                self.assertEqual(
                    meta.schema_version,
                    file_meta.schema_version,
                    f"{file_proto.name}:{msg.name}",
                )

    def test_registry_version_is_recorded_and_projected(self):
        meta = committed_file_metadata()
        self.assertEqual(meta.rules_registry_version, 8)
        self.assertEqual(RULES["registry_version"], meta.rules_registry_version)


class Phase2BLoaderMetadataTests(unittest.TestCase):
    """D-03/D-07 metadata checks for the complete 5GS NAS schema."""

    def _messages(self):
        for file_proto in committed_file_descriptor_set().file:
            if file_proto.name not in ("nas_5gmm.proto", "nas_5gsm.proto"):
                continue
            for msg in file_proto.message_type:
                yield file_proto, msg

    def test_wire_role_classification_counts(self):
        counts = {
            "HEADER": 0,
            "SPARE_HALF_OCTET": 0,
            "MANDATORY_IE": 0,
            "OPTIONAL_IE": 0,
        }
        total = 0
        decoder_only = 0
        for _, msg in self._messages():
            if not msg.options.HasExtension(options.nas_message):
                continue
            for field in msg.field:
                self.assertTrue(
                    field.options.HasExtension(options.nas),
                    f"{msg.name}.{field.name} has no (nas) metadata",
                )
                meta = field.options.Extensions[options.nas]
                total += 1
                if meta.decoder_only:
                    decoder_only += 1
                    self.assertEqual(
                        meta.wire_role,
                        options.NAS_WIRE_ROLE_UNSPECIFIED,
                        f"decoder_only field {msg.name}.{field.name} must not have a wire role",
                    )
                    continue
                self.assertNotEqual(
                    meta.wire_role,
                    options.NAS_WIRE_ROLE_UNSPECIFIED,
                    f"{msg.name}.{field.name} has no wire role",
                )
                role = options.NasWireRole.Name(meta.wire_role).removeprefix("NAS_WIRE_ROLE_")
                self.assertIn(role, counts, f"unexpected wire role {role} on {msg.name}.{field.name}")
                counts[role] += 1
        self.assertEqual(total, 670)
        self.assertEqual(decoder_only, 1)
        self.assertEqual(counts, {
            "HEADER": 195,
            "SPARE_HALF_OCTET": 46,
            "MANDATORY_IE": 63,
            "OPTIONAL_IE": 365,
        })

    def test_wire_role_only_on_top_level_nas_message_fields(self):
        for file_proto in committed_file_descriptor_set().file:
            if not file_proto.name.startswith("nas_"):
                continue
            for msg in file_proto.message_type:
                top_level = msg.options.HasExtension(options.nas_message)
                for field in msg.field:
                    if not field.options.HasExtension(options.nas):
                        continue
                    meta = field.options.Extensions[options.nas]
                    if not top_level:
                        self.assertEqual(
                            meta.wire_role,
                            options.NAS_WIRE_ROLE_UNSPECIFIED,
                            f"{msg.name}.{field.name} declares a wire_role outside a nas_message",
                        )

    def test_security_protected_message_has_generic_envelope_metadata(self):
        envelope = None
        for _, msg in self._messages():
            if msg.name == "SecurityProtected5gsNasMessage":
                envelope = msg
                break
        self.assertIsNotNone(envelope)
        self.assertEqual(envelope.options.Extensions[options.nas_message].message_type_code, 0)
        self.assertTrue(envelope.options.HasExtension(options.nas_envelope))
        meta = envelope.options.Extensions[options.nas_envelope]
        self.assertEqual(meta.role, options.NAS_ENVELOPE_ROLE_SECURITY_PROTECTED)
        self.assertEqual(len(meta.selector), 2)
        self.assertEqual(meta.selector[0].field.field, "extended_protocol_discriminator")
        self.assertEqual(list(meta.selector[0].enum_values), ["EXTENDED_PROTOCOL_DISCRIMINATOR_5GMM"])
        self.assertEqual(meta.selector[1].field.field, "security_header_type")
        self.assertEqual(
            list(meta.selector[1].enum_values),
            [
                "SECURITY_HEADER_TYPE_INTEGRITY_PROTECTED",
                "SECURITY_HEADER_TYPE_INTEGRITY_PROTECTED_AND_CIPHERED",
                "SECURITY_HEADER_TYPE_INTEGRITY_PROTECTED_WITH_NEW_5G_NAS_SECURITY_CONTEXT",
                "SECURITY_HEADER_TYPE_INTEGRITY_PROTECTED_AND_CIPHERED_WITH_NEW_5G_NAS_SECURITY_CONTEXT",
            ],
        )
        self.assertEqual(meta.opaque_payload.field, "plain_5gs_nas_message")
        self.assertEqual(meta.opaque_payload_min_octets, 2)
        self.assertEqual(meta.opaque_payload_max_octets, 65535)
        self.assertEqual(meta.opaque_payload_boundary, options.NAS_ENVELOPE_PAYLOAD_BOUNDARY_TO_ENVELOPE_END)
        payload = next(field for field in envelope.field if field.name == "plain_5gs_nas_message")
        payload_meta = payload.options.Extensions[options.nas]
        self.assertEqual(payload_meta.value_min_octets, 2)
        self.assertEqual(payload_meta.value_max_octets, 65535)
        self.assertEqual(payload_meta.format, options.NAS_IE_FORMAT_V)
        self.assertEqual(payload_meta.presence, options.NAS_IE_PRESENCE_MANDATORY)
        self.assertFalse(payload_meta.HasField("iei"))
        self.assertEqual(payload_meta.wire_role, options.NAS_WIRE_ROLE_MANDATORY_IE)


class NasFieldDictionaryTests(unittest.TestCase):
    def test_field_contract_and_external_paths(self):
        import csv
        import keyword
        root = ROOT / "docs" / "nas-fields"
        with (root / "dictionary.tsv").open(encoding="utf-8") as stream:
            rows = list(csv.DictReader(stream, delimiter="\t"))
        expected = {(r["message"], r["field"]): r for r in rows}
        self.assertEqual(len(rows), len(expected))
        actual = {}
        for file in committed_file_descriptor_set().file:
            if file.name not in {"nas_" + n + ".proto" for n in
                                 ("5gmm", "5gsm", "5gmm_ies", "5gsm_ies", "common_ies")}:
                continue
            for msg in file.message_type:
                for f in msg.field:
                    key = (msg.name, f.name)
                    actual[key] = f
                    row = expected[key]
                    typ = f.type_name.split(".")[-1] or f.Type.Name(f.type)[5:].lower()
                    self.assertEqual((file.name, f.number, typ, f.label == f.LABEL_REPEATED),
                                     ("nas_" + row["source"] + ".proto", int(row["number"]),
                                      row["type"].split(".")[-1], row["label"] == "repeated"), key)
                    self.assertRegex(f.name, r"^[a-z][a-z0-9_]*$")
                    if keyword.iskeyword(f.name):
                        self.assertEqual(key, ("FiveGsRegistrationType", "for"))
        self.assertEqual(set(expected), set(actual))
        mapping = json.loads((root / "wireshark.json").read_text(encoding="utf-8"))
        with (root / "external.tsv").open(encoding="utf-8") as stream:
            labels = list(csv.DictReader(stream, delimiter="\t"))
        self.assertCountEqual(
            [(row["message"], row["wireshark_key"], row["path"]) for row in labels],
            [(msg, "nas-5gs." + key, path) for msg, paths in mapping.items()
             for key, path in paths.items()],
        )
        self.assertTrue(all(row["wireshark_label"].strip() for row in labels))
        for owner, paths in mapping.items():
            self.assertEqual(len(set(paths.values())), len(paths))
            for path in paths.values():
                current = owner
                for part in path.split("."):
                    f = actual[current, part.removesuffix("[]")]
                    self.assertEqual(part.endswith("[]"), f.label == f.LABEL_REPEATED, path)
                    current = f.type_name.split(".")[-1]
                self.assertNotEqual(f.type, f.TYPE_MESSAGE, path)


if __name__ == "__main__":
    unittest.main()
