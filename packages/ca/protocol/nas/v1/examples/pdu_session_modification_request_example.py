"""Typed example: build a PDU SESSION MODIFICATION REQUEST structure.

This module exists to exercise the generated Python type stubs (``.pyi``) with
Pyright. It demonstrates field completion, nested message types and oneof
member access. It does NOT encode a 5GS NAS message: the object serialized here
is the ProtoBuf representation of the decoded structure, not N1 wire bytes.

Run:
    python examples/pdu_session_modification_request_example.py
Type check:
    pyright -p .   (from packages/ca/protocol/nas/v1)
"""

from __future__ import annotations

import sys
from pathlib import Path

GENERATED = Path(__file__).resolve().parents[1] / "generated" / "python"
if str(GENERATED) not in sys.path:
    sys.path.insert(0, str(GENERATED))

from nas_5gsm_common_pb2 import (  # noqa: E402
    AtsssLlSupport,
    AtsssSteering,
    EpsBearerOperationCode,
    EpsParameterIdentifier,
    EthernetHeaderCompressionCidLength,
    ExtendedProtocolDiscriminator,
    FiveGsmCauseValue,
    IntegrityProtectionDataRate,
    MbsOperation,
    MulticastMbsSessionIdType,
    NasMessageType,
    Non3gppPduSessionType,
    PacketFilterDirection,
    QosFlowOperationCode,
    QosRuleOperationCode,
)
from nas_5gsm_ies_pb2 import (  # noqa: E402
    AveragingWindow,
    EpsParameter,
    EthernetHeaderCompressionConfiguration,
    ExtendedProtocolConfigurationOptions,
    FiveGsmCapability,
    FiveGsmCause,
    FiveQi,
    Ipv4AddressAndMask,
    MaxNumberOfSupportedPacketFilters,
    MulticastMbsSessionInformation,
    Non3gppDevice,
    Non3gppDeviceInformation,
    PacketFilter,
    PacketFilterComponent,
    PacketFilterList,
    QosFlowBitRate,
    QosFlowDescription,
    QosRule,
    RequestedMbsContainer,
    RequestedQosFlowDescriptions,
    RequestedQosRules,
    Tmgi,
)
from nas_5gsm_pb2 import PduSessionModificationRequest  # noqa: E402


def build_example() -> PduSessionModificationRequest:
    message = PduSessionModificationRequest()
    message.extended_protocol_discriminator = ExtendedProtocolDiscriminator.EXTENDED_PROTOCOL_DISCRIMINATOR_5GSM
    message.pdu_session_identity = 5
    message.procedure_transaction_identity = 1
    message.message_type = NasMessageType.NAS_MESSAGE_TYPE_PDU_SESSION_MODIFICATION_REQUEST

    capability: FiveGsmCapability = message.five_gsm_capability
    capability.reflective_qos = True
    capability.multi_homed_ipv6_pdu_session = True
    capability.atsss_steering = AtsssSteering.ATSSS_STEERING_MPTCP_ANY_STEERING_MODE_AND_ATSSS_LL_ANY_STEERING_MODE
    capability.atsss_ll_support = AtsssLlSupport.ATSSS_LL_SUPPORT_ANY_STEERING_MODE_ALLOWED_FOR_ATSSS_LL

    cause: FiveGsmCause = message.five_gsm_cause
    cause.cause = FiveGsmCauseValue.FIVE_GSM_CAUSE_REGULAR_DEACTIVATION

    filters: MaxNumberOfSupportedPacketFilters = message.maximum_number_of_supported_packet_filters
    filters.maximum_number_of_supported_packet_filters = 64

    rates = message.integrity_protection_maximum_data_rate
    rates.uplink = IntegrityProtectionDataRate.INTEGRITY_PROTECTION_DATA_RATE_FULL
    rates.downlink = IntegrityProtectionDataRate.INTEGRITY_PROTECTION_DATA_RATE_FULL

    rules: RequestedQosRules = message.requested_qos_rules
    rule: QosRule = rules.qos_rules.add()
    rule.qos_rule_identifier = 1
    rule.rule_operation_code = QosRuleOperationCode.QOS_RULE_OPERATION_CODE_CREATE_NEW_QOS_RULE
    rule.dqr = True
    rule.qos_rule_precedence = 20
    rule.segregation = True
    rule.qos_flow_identifier = 6

    packet_filter_list: PacketFilterList = rule.packet_filters
    packet_filter: PacketFilter = packet_filter_list.packet_filters.add()
    packet_filter.direction = PacketFilterDirection.PACKET_FILTER_DIRECTION_UPLINK_ONLY
    packet_filter.identifier = 1

    component: PacketFilterComponent = packet_filter.components.add()
    address: Ipv4AddressAndMask = component.ipv4_remote_address
    address.ipv4_address = bytes([192, 0, 2, 0])
    address.ipv4_address_mask = bytes([255, 255, 255, 0])

    flow_descriptions: RequestedQosFlowDescriptions = message.requested_qos_flow_descriptions
    flow: QosFlowDescription = flow_descriptions.qos_flow_descriptions.add()
    flow.qos_flow_identifier = 6
    flow.operation_code = QosFlowOperationCode.QOS_FLOW_OPERATION_CODE_CREATE_NEW_QOS_FLOW_DESCRIPTION
    flow.e_bit = True
    parameter = flow.parameters.add()
    five_qi: FiveQi = parameter.five_qi
    five_qi.value = 9
    gfbr: QosFlowBitRate = flow.parameters.add().gfbr_uplink
    gfbr.unit = 1
    gfbr.value = 100
    window: AveragingWindow = flow.parameters.add().averaging_window
    window.milliseconds = 2000
    # NOTE: the EPS bearer identity parameter is forbidden in mobile originated
    # 5GSM messages (TS 24.501 table 9.11.4.12.1); this UE-to-network example
    # therefore does not use QosFlowParameter.eps_bearer_identity.

    mapped = message.mapped_eps_bearer_contexts
    context = mapped.contexts.add()
    context.eps_bearer_identity = 5
    context.operation_code = EpsBearerOperationCode.EPS_BEARER_OPERATION_CODE_MODIFY_EXISTING_EPS_BEARER
    context.e_bit = True
    eps_parameter: EpsParameter = context.eps_parameters.add()
    eps_parameter.identifier = EpsParameterIdentifier.EPS_PARAMETER_IDENTIFIER_MAPPED_EPS_QOS_PARAMETERS

    epco: ExtendedProtocolConfigurationOptions = message.extended_protocol_configuration_options
    epco.configuration_protocol = 0
    option = epco.protocol_options.add()
    option.protocol_identifier = 0xC021
    option.contents = b"\x01\x01\x00\x04"

    eth: EthernetHeaderCompressionConfiguration = message.ethernet_header_compression_configuration
    eth.cid_length = EthernetHeaderCompressionCidLength.ETHERNET_HEADER_COMPRESSION_CID_LENGTH_7_BITS

    mbs: RequestedMbsContainer = message.requested_mbs_container
    session: MulticastMbsSessionInformation = mbs.multicast_mbs_session_information.add()
    session.mbs_operation = MbsOperation.MBS_OPERATION_JOIN_MULTICAST_MBS_SESSION
    session.type_of_multicast_mbs_session_id = MulticastMbsSessionIdType.MULTICAST_MBS_SESSION_ID_TYPE_TMGI
    tmgi: Tmgi = session.tmgi
    tmgi.length_of_tmgi_contents = 6
    tmgi.mbms_service_id = bytes([0x11, 0x22, 0x33])
    tmgi.mcc_mnc = bytes([0x00, 0xF1, 0x10])

    devices = message.non_3gpp_device_information
    devices.pdu_session_type = Non3gppPduSessionType.NON_3GPP_PDU_SESSION_TYPE_IPV4
    device: Non3gppDevice = devices.devices.add()
    device.length_of_non_3gpp_device_identifier = 4
    device.non_3gpp_device_identifier = b"dev1"

    return message


def main() -> int:
    message = build_example()
    raw = message.SerializeToString()
    parsed = PduSessionModificationRequest()
    parsed.ParseFromString(raw)
    if parsed != message:
        raise SystemExit("ProtoBuf round trip mismatch")
    if message.requested_qos_rules.qos_rules[0].WhichOneof("packet_filter_list") != "packet_filters":
        raise SystemExit("unexpected oneof member")
    print(f"proto bytes: {len(raw)}")
    print("ProtoBuf round trip OK; this is not a 5GS NAS encoding.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
