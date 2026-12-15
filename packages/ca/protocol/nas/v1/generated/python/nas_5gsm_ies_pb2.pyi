from nascodec.v1 import nas_options_pb2 as _nas_options_pb2
import nas_5gsm_common_pb2 as _nas_5gsm_common_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import Any as _Any, ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class FiveGsmCapability(_message.Message):
    __slots__ = ("reflective_qos", "multi_homed_ipv6_pdu_session", "ethernet_pdn_type_in_s1_mode", "atsss_steering", "transfer_of_port_management_information_containers", "access_performance_measurements_per_qos_flow_rule", "sdn_aepc_undefined_in_r19_6_2", "srtp_multiplexed_media_identification_information", "atsss_ll_support", "mptcp_any_steering_mode", "mpquic_udp_any_steering_mode", "mpquic_ip_any_steering_mode", "mpquic_e_any_steering_mode", "extended_802_1q_pcp_dei", "spare_octets")
    REFLECTIVE_QOS_FIELD_NUMBER: _ClassVar[int]
    MULTI_HOMED_IPV6_PDU_SESSION_FIELD_NUMBER: _ClassVar[int]
    ETHERNET_PDN_TYPE_IN_S1_MODE_FIELD_NUMBER: _ClassVar[int]
    ATSSS_STEERING_FIELD_NUMBER: _ClassVar[int]
    TRANSFER_OF_PORT_MANAGEMENT_INFORMATION_CONTAINERS_FIELD_NUMBER: _ClassVar[int]
    ACCESS_PERFORMANCE_MEASUREMENTS_PER_QOS_FLOW_RULE_FIELD_NUMBER: _ClassVar[int]
    SDN_AEPC_UNDEFINED_IN_R19_6_2_FIELD_NUMBER: _ClassVar[int]
    SRTP_MULTIPLEXED_MEDIA_IDENTIFICATION_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    ATSSS_LL_SUPPORT_FIELD_NUMBER: _ClassVar[int]
    MPTCP_ANY_STEERING_MODE_FIELD_NUMBER: _ClassVar[int]
    MPQUIC_UDP_ANY_STEERING_MODE_FIELD_NUMBER: _ClassVar[int]
    MPQUIC_IP_ANY_STEERING_MODE_FIELD_NUMBER: _ClassVar[int]
    MPQUIC_E_ANY_STEERING_MODE_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_802_1Q_PCP_DEI_FIELD_NUMBER: _ClassVar[int]
    SPARE_OCTETS_FIELD_NUMBER: _ClassVar[int]
    reflective_qos: bool
    multi_homed_ipv6_pdu_session: bool
    ethernet_pdn_type_in_s1_mode: bool
    atsss_steering: _nas_5gsm_common_pb2.AtsssSteering
    transfer_of_port_management_information_containers: bool
    access_performance_measurements_per_qos_flow_rule: bool
    sdn_aepc_undefined_in_r19_6_2: bool
    srtp_multiplexed_media_identification_information: bool
    atsss_ll_support: _nas_5gsm_common_pb2.AtsssLlSupport
    mptcp_any_steering_mode: bool
    mpquic_udp_any_steering_mode: bool
    mpquic_ip_any_steering_mode: bool
    mpquic_e_any_steering_mode: bool
    extended_802_1q_pcp_dei: bool
    spare_octets: bytes
    def __init__(self, reflective_qos: _Optional[bool] = ..., multi_homed_ipv6_pdu_session: _Optional[bool] = ..., ethernet_pdn_type_in_s1_mode: _Optional[bool] = ..., atsss_steering: _Optional[_Union[_nas_5gsm_common_pb2.AtsssSteering, str]] = ..., transfer_of_port_management_information_containers: _Optional[bool] = ..., access_performance_measurements_per_qos_flow_rule: _Optional[bool] = ..., sdn_aepc_undefined_in_r19_6_2: _Optional[bool] = ..., srtp_multiplexed_media_identification_information: _Optional[bool] = ..., atsss_ll_support: _Optional[_Union[_nas_5gsm_common_pb2.AtsssLlSupport, str]] = ..., mptcp_any_steering_mode: _Optional[bool] = ..., mpquic_udp_any_steering_mode: _Optional[bool] = ..., mpquic_ip_any_steering_mode: _Optional[bool] = ..., mpquic_e_any_steering_mode: _Optional[bool] = ..., extended_802_1q_pcp_dei: _Optional[bool] = ..., spare_octets: _Optional[bytes] = ...) -> None: ...

class FiveGsmCause(_message.Message):
    __slots__ = ("cause",)
    CAUSE_FIELD_NUMBER: _ClassVar[int]
    cause: _nas_5gsm_common_pb2.FiveGsmCauseValue
    def __init__(self, cause: _Optional[_Union[_nas_5gsm_common_pb2.FiveGsmCauseValue, str]] = ...) -> None: ...

class MaxNumberOfSupportedPacketFilters(_message.Message):
    __slots__ = ("maximum_number_of_supported_packet_filters",)
    MAXIMUM_NUMBER_OF_SUPPORTED_PACKET_FILTERS_FIELD_NUMBER: _ClassVar[int]
    maximum_number_of_supported_packet_filters: int
    def __init__(self, maximum_number_of_supported_packet_filters: _Optional[int] = ...) -> None: ...

class AlwaysOnPduSessionRequested(_message.Message):
    __slots__ = ("always_on_pdu_session_requested",)
    ALWAYS_ON_PDU_SESSION_REQUESTED_FIELD_NUMBER: _ClassVar[int]
    always_on_pdu_session_requested: bool
    def __init__(self, always_on_pdu_session_requested: _Optional[bool] = ...) -> None: ...

class IntegrityProtectionMaximumDataRate(_message.Message):
    __slots__ = ("uplink", "downlink")
    UPLINK_FIELD_NUMBER: _ClassVar[int]
    DOWNLINK_FIELD_NUMBER: _ClassVar[int]
    uplink: _nas_5gsm_common_pb2.IntegrityProtectionDataRate
    downlink: _nas_5gsm_common_pb2.IntegrityProtectionDataRate
    def __init__(self, uplink: _Optional[_Union[_nas_5gsm_common_pb2.IntegrityProtectionDataRate, str]] = ..., downlink: _Optional[_Union[_nas_5gsm_common_pb2.IntegrityProtectionDataRate, str]] = ...) -> None: ...

class IpHeaderCompressionConfiguration(_message.Message):
    __slots__ = ("rohc_profile_0x0002_udp_ip", "rohc_profile_0x0003_esp_ip", "rohc_profile_0x0004_ip", "rohc_profile_0x0006_tcp_ip", "rohc_profile_0x0102_udp_ip", "rohc_profile_0x0103_esp_ip", "rohc_profile_0x0104_ip", "max_cid", "additional_context_parameters_type", "additional_context_parameters_container")
    ROHC_PROFILE_0X0002_UDP_IP_FIELD_NUMBER: _ClassVar[int]
    ROHC_PROFILE_0X0003_ESP_IP_FIELD_NUMBER: _ClassVar[int]
    ROHC_PROFILE_0X0004_IP_FIELD_NUMBER: _ClassVar[int]
    ROHC_PROFILE_0X0006_TCP_IP_FIELD_NUMBER: _ClassVar[int]
    ROHC_PROFILE_0X0102_UDP_IP_FIELD_NUMBER: _ClassVar[int]
    ROHC_PROFILE_0X0103_ESP_IP_FIELD_NUMBER: _ClassVar[int]
    ROHC_PROFILE_0X0104_IP_FIELD_NUMBER: _ClassVar[int]
    MAX_CID_FIELD_NUMBER: _ClassVar[int]
    ADDITIONAL_CONTEXT_PARAMETERS_TYPE_FIELD_NUMBER: _ClassVar[int]
    ADDITIONAL_CONTEXT_PARAMETERS_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    rohc_profile_0x0002_udp_ip: bool
    rohc_profile_0x0003_esp_ip: bool
    rohc_profile_0x0004_ip: bool
    rohc_profile_0x0006_tcp_ip: bool
    rohc_profile_0x0102_udp_ip: bool
    rohc_profile_0x0103_esp_ip: bool
    rohc_profile_0x0104_ip: bool
    max_cid: int
    additional_context_parameters_type: int
    additional_context_parameters_container: bytes
    def __init__(self, rohc_profile_0x0002_udp_ip: _Optional[bool] = ..., rohc_profile_0x0003_esp_ip: _Optional[bool] = ..., rohc_profile_0x0004_ip: _Optional[bool] = ..., rohc_profile_0x0006_tcp_ip: _Optional[bool] = ..., rohc_profile_0x0102_udp_ip: _Optional[bool] = ..., rohc_profile_0x0103_esp_ip: _Optional[bool] = ..., rohc_profile_0x0104_ip: _Optional[bool] = ..., max_cid: _Optional[int] = ..., additional_context_parameters_type: _Optional[int] = ..., additional_context_parameters_container: _Optional[bytes] = ...) -> None: ...

class EthernetHeaderCompressionConfiguration(_message.Message):
    __slots__ = ("cid_length",)
    CID_LENGTH_FIELD_NUMBER: _ClassVar[int]
    cid_length: _nas_5gsm_common_pb2.EthernetHeaderCompressionCidLength
    def __init__(self, cid_length: _Optional[_Union[_nas_5gsm_common_pb2.EthernetHeaderCompressionCidLength, str]] = ...) -> None: ...

class PortManagementInformationContainer(_message.Message):
    __slots__ = ("port_management_information_container",)
    PORT_MANAGEMENT_INFORMATION_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    port_management_information_container: bytes
    def __init__(self, port_management_information_container: _Optional[bytes] = ...) -> None: ...

class ExtendedProtocolConfigurationOptions(_message.Message):
    __slots__ = ("configuration_protocol", "protocol_options", "additional_parameters")
    CONFIGURATION_PROTOCOL_FIELD_NUMBER: _ClassVar[int]
    PROTOCOL_OPTIONS_FIELD_NUMBER: _ClassVar[int]
    ADDITIONAL_PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    configuration_protocol: int
    protocol_options: _containers.RepeatedCompositeFieldContainer[ProtocolConfigurationOption]
    additional_parameters: _containers.RepeatedCompositeFieldContainer[AdditionalParameter]
    def __init__(self, configuration_protocol: _Optional[int] = ..., protocol_options: _Optional[_Iterable[_Union[ProtocolConfigurationOption, _Mapping[_Any, _Any]]]] = ..., additional_parameters: _Optional[_Iterable[_Union[AdditionalParameter, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class ProtocolConfigurationOption(_message.Message):
    __slots__ = ("protocol_identifier", "length", "contents")
    PROTOCOL_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    CONTENTS_FIELD_NUMBER: _ClassVar[int]
    protocol_identifier: int
    length: int
    contents: bytes
    def __init__(self, protocol_identifier: _Optional[int] = ..., length: _Optional[int] = ..., contents: _Optional[bytes] = ...) -> None: ...

class AdditionalParameter(_message.Message):
    __slots__ = ("container_identifier", "length", "qos_rules_two_octet_length_support", "qos_flow_descriptions_two_octet_length_support", "service_level_aa_container", "unknown")
    CONTAINER_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    QOS_RULES_TWO_OCTET_LENGTH_SUPPORT_FIELD_NUMBER: _ClassVar[int]
    QOS_FLOW_DESCRIPTIONS_TWO_OCTET_LENGTH_SUPPORT_FIELD_NUMBER: _ClassVar[int]
    SERVICE_LEVEL_AA_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    UNKNOWN_FIELD_NUMBER: _ClassVar[int]
    container_identifier: int
    length: int
    qos_rules_two_octet_length_support: EpcoSupportIndicator
    qos_flow_descriptions_two_octet_length_support: EpcoSupportIndicator
    service_level_aa_container: ServiceLevelAaContainer
    unknown: UnknownAdditionalParameter
    def __init__(self, container_identifier: _Optional[int] = ..., length: _Optional[int] = ..., qos_rules_two_octet_length_support: _Optional[_Union[EpcoSupportIndicator, _Mapping[_Any, _Any]]] = ..., qos_flow_descriptions_two_octet_length_support: _Optional[_Union[EpcoSupportIndicator, _Mapping[_Any, _Any]]] = ..., service_level_aa_container: _Optional[_Union[ServiceLevelAaContainer, _Mapping[_Any, _Any]]] = ..., unknown: _Optional[_Union[UnknownAdditionalParameter, _Mapping[_Any, _Any]]] = ...) -> None: ...

class EpcoSupportIndicator(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class UnknownAdditionalParameter(_message.Message):
    __slots__ = ("contents",)
    CONTENTS_FIELD_NUMBER: _ClassVar[int]
    contents: bytes
    def __init__(self, contents: _Optional[bytes] = ...) -> None: ...

class MappedEpsBearerContexts(_message.Message):
    __slots__ = ("contexts",)
    CONTEXTS_FIELD_NUMBER: _ClassVar[int]
    contexts: _containers.RepeatedCompositeFieldContainer[MappedEpsBearerContext]
    def __init__(self, contexts: _Optional[_Iterable[_Union[MappedEpsBearerContext, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class MappedEpsBearerContext(_message.Message):
    __slots__ = ("eps_bearer_identity", "length", "operation_code", "e_bit", "number_of_eps_parameters", "eps_parameters")
    EPS_BEARER_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    OPERATION_CODE_FIELD_NUMBER: _ClassVar[int]
    E_BIT_FIELD_NUMBER: _ClassVar[int]
    NUMBER_OF_EPS_PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    EPS_PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    eps_bearer_identity: int
    length: int
    operation_code: _nas_5gsm_common_pb2.EpsBearerOperationCode
    e_bit: bool
    number_of_eps_parameters: int
    eps_parameters: _containers.RepeatedCompositeFieldContainer[EpsParameter]
    def __init__(self, eps_bearer_identity: _Optional[int] = ..., length: _Optional[int] = ..., operation_code: _Optional[_Union[_nas_5gsm_common_pb2.EpsBearerOperationCode, str]] = ..., e_bit: _Optional[bool] = ..., number_of_eps_parameters: _Optional[int] = ..., eps_parameters: _Optional[_Iterable[_Union[EpsParameter, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class EpsParameter(_message.Message):
    __slots__ = ("identifier", "length", "contents")
    IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    CONTENTS_FIELD_NUMBER: _ClassVar[int]
    identifier: _nas_5gsm_common_pb2.EpsParameterIdentifier
    length: int
    contents: bytes
    def __init__(self, identifier: _Optional[_Union[_nas_5gsm_common_pb2.EpsParameterIdentifier, str]] = ..., length: _Optional[int] = ..., contents: _Optional[bytes] = ...) -> None: ...

class RequestedQosRules(_message.Message):
    __slots__ = ("qos_rules",)
    QOS_RULES_FIELD_NUMBER: _ClassVar[int]
    qos_rules: _containers.RepeatedCompositeFieldContainer[QosRule]
    def __init__(self, qos_rules: _Optional[_Iterable[_Union[QosRule, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class QosRule(_message.Message):
    __slots__ = ("qos_rule_identifier", "length_of_qos_rule", "rule_operation_code", "dqr", "number_of_packet_filters", "packet_filter_identifiers", "packet_filters", "qos_rule_precedence", "segregation", "qos_flow_identifier")
    QOS_RULE_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    LENGTH_OF_QOS_RULE_FIELD_NUMBER: _ClassVar[int]
    RULE_OPERATION_CODE_FIELD_NUMBER: _ClassVar[int]
    DQR_FIELD_NUMBER: _ClassVar[int]
    NUMBER_OF_PACKET_FILTERS_FIELD_NUMBER: _ClassVar[int]
    PACKET_FILTER_IDENTIFIERS_FIELD_NUMBER: _ClassVar[int]
    PACKET_FILTERS_FIELD_NUMBER: _ClassVar[int]
    QOS_RULE_PRECEDENCE_FIELD_NUMBER: _ClassVar[int]
    SEGREGATION_FIELD_NUMBER: _ClassVar[int]
    QOS_FLOW_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    qos_rule_identifier: int
    length_of_qos_rule: int
    rule_operation_code: _nas_5gsm_common_pb2.QosRuleOperationCode
    dqr: bool
    number_of_packet_filters: int
    packet_filter_identifiers: PacketFilterIdentifiers
    packet_filters: PacketFilterList
    qos_rule_precedence: int
    segregation: bool
    qos_flow_identifier: int
    def __init__(self, qos_rule_identifier: _Optional[int] = ..., length_of_qos_rule: _Optional[int] = ..., rule_operation_code: _Optional[_Union[_nas_5gsm_common_pb2.QosRuleOperationCode, str]] = ..., dqr: _Optional[bool] = ..., number_of_packet_filters: _Optional[int] = ..., packet_filter_identifiers: _Optional[_Union[PacketFilterIdentifiers, _Mapping[_Any, _Any]]] = ..., packet_filters: _Optional[_Union[PacketFilterList, _Mapping[_Any, _Any]]] = ..., qos_rule_precedence: _Optional[int] = ..., segregation: _Optional[bool] = ..., qos_flow_identifier: _Optional[int] = ...) -> None: ...

class PacketFilterIdentifiers(_message.Message):
    __slots__ = ("identifiers",)
    IDENTIFIERS_FIELD_NUMBER: _ClassVar[int]
    identifiers: _containers.RepeatedCompositeFieldContainer[PacketFilterIdentifier]
    def __init__(self, identifiers: _Optional[_Iterable[_Union[PacketFilterIdentifier, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class PacketFilterIdentifier(_message.Message):
    __slots__ = ("identifier",)
    IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    identifier: int
    def __init__(self, identifier: _Optional[int] = ...) -> None: ...

class PacketFilterList(_message.Message):
    __slots__ = ("packet_filters",)
    PACKET_FILTERS_FIELD_NUMBER: _ClassVar[int]
    packet_filters: _containers.RepeatedCompositeFieldContainer[PacketFilter]
    def __init__(self, packet_filters: _Optional[_Iterable[_Union[PacketFilter, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class PacketFilter(_message.Message):
    __slots__ = ("direction", "identifier", "length_of_packet_filter_contents", "components")
    DIRECTION_FIELD_NUMBER: _ClassVar[int]
    IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    LENGTH_OF_PACKET_FILTER_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    COMPONENTS_FIELD_NUMBER: _ClassVar[int]
    direction: _nas_5gsm_common_pb2.PacketFilterDirection
    identifier: int
    length_of_packet_filter_contents: int
    components: _containers.RepeatedCompositeFieldContainer[PacketFilterComponent]
    def __init__(self, direction: _Optional[_Union[_nas_5gsm_common_pb2.PacketFilterDirection, str]] = ..., identifier: _Optional[int] = ..., length_of_packet_filter_contents: _Optional[int] = ..., components: _Optional[_Iterable[_Union[PacketFilterComponent, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class PacketFilterComponent(_message.Message):
    __slots__ = ("match_all", "ipv4_remote_address", "ipv4_local_address", "ipv6_remote_address_prefix", "ipv6_local_address_prefix", "protocol_identifier_next_header", "single_local_port", "local_port_range", "single_remote_port", "remote_port_range", "security_parameter_index", "type_of_service_traffic_class", "flow_label", "destination_mac_address", "source_mac_address", "c_tag_vid", "s_tag_vid", "c_tag_pcp_dei", "extended_c_tag_pcp_dei", "s_tag_pcp_dei", "extended_s_tag_pcp_dei", "ethertype", "destination_mac_address_range", "source_mac_address_range", "rtp_multiplexed_media_identification_information", "unknown")
    MATCH_ALL_FIELD_NUMBER: _ClassVar[int]
    IPV4_REMOTE_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    IPV4_LOCAL_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    IPV6_REMOTE_ADDRESS_PREFIX_FIELD_NUMBER: _ClassVar[int]
    IPV6_LOCAL_ADDRESS_PREFIX_FIELD_NUMBER: _ClassVar[int]
    PROTOCOL_IDENTIFIER_NEXT_HEADER_FIELD_NUMBER: _ClassVar[int]
    SINGLE_LOCAL_PORT_FIELD_NUMBER: _ClassVar[int]
    LOCAL_PORT_RANGE_FIELD_NUMBER: _ClassVar[int]
    SINGLE_REMOTE_PORT_FIELD_NUMBER: _ClassVar[int]
    REMOTE_PORT_RANGE_FIELD_NUMBER: _ClassVar[int]
    SECURITY_PARAMETER_INDEX_FIELD_NUMBER: _ClassVar[int]
    TYPE_OF_SERVICE_TRAFFIC_CLASS_FIELD_NUMBER: _ClassVar[int]
    FLOW_LABEL_FIELD_NUMBER: _ClassVar[int]
    DESTINATION_MAC_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    SOURCE_MAC_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    C_TAG_VID_FIELD_NUMBER: _ClassVar[int]
    S_TAG_VID_FIELD_NUMBER: _ClassVar[int]
    C_TAG_PCP_DEI_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_C_TAG_PCP_DEI_FIELD_NUMBER: _ClassVar[int]
    S_TAG_PCP_DEI_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_S_TAG_PCP_DEI_FIELD_NUMBER: _ClassVar[int]
    ETHERTYPE_FIELD_NUMBER: _ClassVar[int]
    DESTINATION_MAC_ADDRESS_RANGE_FIELD_NUMBER: _ClassVar[int]
    SOURCE_MAC_ADDRESS_RANGE_FIELD_NUMBER: _ClassVar[int]
    RTP_MULTIPLEXED_MEDIA_IDENTIFICATION_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    UNKNOWN_FIELD_NUMBER: _ClassVar[int]
    match_all: MatchAllComponent
    ipv4_remote_address: Ipv4AddressAndMask
    ipv4_local_address: Ipv4AddressAndMask
    ipv6_remote_address_prefix: Ipv6AddressAndPrefixLength
    ipv6_local_address_prefix: Ipv6AddressAndPrefixLength
    protocol_identifier_next_header: ProtocolIdentifierComponent
    single_local_port: SinglePortComponent
    local_port_range: PortRangeComponent
    single_remote_port: SinglePortComponent
    remote_port_range: PortRangeComponent
    security_parameter_index: SecurityParameterIndexComponent
    type_of_service_traffic_class: TypeOfServiceAndMask
    flow_label: FlowLabelComponent
    destination_mac_address: MacAddressComponent
    source_mac_address: MacAddressComponent
    c_tag_vid: VlanIdentifierComponent
    s_tag_vid: VlanIdentifierComponent
    c_tag_pcp_dei: VlanPcpDeiComponent
    extended_c_tag_pcp_dei: ExtendedVlanPcpDeiComponent
    s_tag_pcp_dei: VlanPcpDeiComponent
    extended_s_tag_pcp_dei: ExtendedVlanPcpDeiComponent
    ethertype: EthertypeComponent
    destination_mac_address_range: MacAddressRangeComponent
    source_mac_address_range: MacAddressRangeComponent
    rtp_multiplexed_media_identification_information: RtpMultiplexedMediaIdentificationInformation
    unknown: UnknownPacketFilterComponent
    def __init__(self, match_all: _Optional[_Union[MatchAllComponent, _Mapping[_Any, _Any]]] = ..., ipv4_remote_address: _Optional[_Union[Ipv4AddressAndMask, _Mapping[_Any, _Any]]] = ..., ipv4_local_address: _Optional[_Union[Ipv4AddressAndMask, _Mapping[_Any, _Any]]] = ..., ipv6_remote_address_prefix: _Optional[_Union[Ipv6AddressAndPrefixLength, _Mapping[_Any, _Any]]] = ..., ipv6_local_address_prefix: _Optional[_Union[Ipv6AddressAndPrefixLength, _Mapping[_Any, _Any]]] = ..., protocol_identifier_next_header: _Optional[_Union[ProtocolIdentifierComponent, _Mapping[_Any, _Any]]] = ..., single_local_port: _Optional[_Union[SinglePortComponent, _Mapping[_Any, _Any]]] = ..., local_port_range: _Optional[_Union[PortRangeComponent, _Mapping[_Any, _Any]]] = ..., single_remote_port: _Optional[_Union[SinglePortComponent, _Mapping[_Any, _Any]]] = ..., remote_port_range: _Optional[_Union[PortRangeComponent, _Mapping[_Any, _Any]]] = ..., security_parameter_index: _Optional[_Union[SecurityParameterIndexComponent, _Mapping[_Any, _Any]]] = ..., type_of_service_traffic_class: _Optional[_Union[TypeOfServiceAndMask, _Mapping[_Any, _Any]]] = ..., flow_label: _Optional[_Union[FlowLabelComponent, _Mapping[_Any, _Any]]] = ..., destination_mac_address: _Optional[_Union[MacAddressComponent, _Mapping[_Any, _Any]]] = ..., source_mac_address: _Optional[_Union[MacAddressComponent, _Mapping[_Any, _Any]]] = ..., c_tag_vid: _Optional[_Union[VlanIdentifierComponent, _Mapping[_Any, _Any]]] = ..., s_tag_vid: _Optional[_Union[VlanIdentifierComponent, _Mapping[_Any, _Any]]] = ..., c_tag_pcp_dei: _Optional[_Union[VlanPcpDeiComponent, _Mapping[_Any, _Any]]] = ..., extended_c_tag_pcp_dei: _Optional[_Union[ExtendedVlanPcpDeiComponent, _Mapping[_Any, _Any]]] = ..., s_tag_pcp_dei: _Optional[_Union[VlanPcpDeiComponent, _Mapping[_Any, _Any]]] = ..., extended_s_tag_pcp_dei: _Optional[_Union[ExtendedVlanPcpDeiComponent, _Mapping[_Any, _Any]]] = ..., ethertype: _Optional[_Union[EthertypeComponent, _Mapping[_Any, _Any]]] = ..., destination_mac_address_range: _Optional[_Union[MacAddressRangeComponent, _Mapping[_Any, _Any]]] = ..., source_mac_address_range: _Optional[_Union[MacAddressRangeComponent, _Mapping[_Any, _Any]]] = ..., rtp_multiplexed_media_identification_information: _Optional[_Union[RtpMultiplexedMediaIdentificationInformation, _Mapping[_Any, _Any]]] = ..., unknown: _Optional[_Union[UnknownPacketFilterComponent, _Mapping[_Any, _Any]]] = ...) -> None: ...

class MatchAllComponent(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class Ipv4AddressAndMask(_message.Message):
    __slots__ = ("ipv4_address", "ipv4_address_mask")
    IPV4_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    IPV4_ADDRESS_MASK_FIELD_NUMBER: _ClassVar[int]
    ipv4_address: bytes
    ipv4_address_mask: bytes
    def __init__(self, ipv4_address: _Optional[bytes] = ..., ipv4_address_mask: _Optional[bytes] = ...) -> None: ...

class Ipv6AddressAndPrefixLength(_message.Message):
    __slots__ = ("ipv6_address", "prefix_length")
    IPV6_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    PREFIX_LENGTH_FIELD_NUMBER: _ClassVar[int]
    ipv6_address: bytes
    prefix_length: int
    def __init__(self, ipv6_address: _Optional[bytes] = ..., prefix_length: _Optional[int] = ...) -> None: ...

class ProtocolIdentifierComponent(_message.Message):
    __slots__ = ("protocol_identifier_next_header",)
    PROTOCOL_IDENTIFIER_NEXT_HEADER_FIELD_NUMBER: _ClassVar[int]
    protocol_identifier_next_header: int
    def __init__(self, protocol_identifier_next_header: _Optional[int] = ...) -> None: ...

class SinglePortComponent(_message.Message):
    __slots__ = ("port",)
    PORT_FIELD_NUMBER: _ClassVar[int]
    port: int
    def __init__(self, port: _Optional[int] = ...) -> None: ...

class PortRangeComponent(_message.Message):
    __slots__ = ("port_range_low_limit", "port_range_high_limit")
    PORT_RANGE_LOW_LIMIT_FIELD_NUMBER: _ClassVar[int]
    PORT_RANGE_HIGH_LIMIT_FIELD_NUMBER: _ClassVar[int]
    port_range_low_limit: int
    port_range_high_limit: int
    def __init__(self, port_range_low_limit: _Optional[int] = ..., port_range_high_limit: _Optional[int] = ...) -> None: ...

class SecurityParameterIndexComponent(_message.Message):
    __slots__ = ("security_parameter_index",)
    SECURITY_PARAMETER_INDEX_FIELD_NUMBER: _ClassVar[int]
    security_parameter_index: int
    def __init__(self, security_parameter_index: _Optional[int] = ...) -> None: ...

class TypeOfServiceAndMask(_message.Message):
    __slots__ = ("type_of_service_traffic_class", "mask")
    TYPE_OF_SERVICE_TRAFFIC_CLASS_FIELD_NUMBER: _ClassVar[int]
    MASK_FIELD_NUMBER: _ClassVar[int]
    type_of_service_traffic_class: int
    mask: int
    def __init__(self, type_of_service_traffic_class: _Optional[int] = ..., mask: _Optional[int] = ...) -> None: ...

class FlowLabelComponent(_message.Message):
    __slots__ = ("flow_label",)
    FLOW_LABEL_FIELD_NUMBER: _ClassVar[int]
    flow_label: int
    def __init__(self, flow_label: _Optional[int] = ...) -> None: ...

class MacAddressComponent(_message.Message):
    __slots__ = ("mac_address",)
    MAC_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    mac_address: bytes
    def __init__(self, mac_address: _Optional[bytes] = ...) -> None: ...

class MacAddressRangeComponent(_message.Message):
    __slots__ = ("mac_address_range_low_limit", "mac_address_range_high_limit")
    MAC_ADDRESS_RANGE_LOW_LIMIT_FIELD_NUMBER: _ClassVar[int]
    MAC_ADDRESS_RANGE_HIGH_LIMIT_FIELD_NUMBER: _ClassVar[int]
    mac_address_range_low_limit: bytes
    mac_address_range_high_limit: bytes
    def __init__(self, mac_address_range_low_limit: _Optional[bytes] = ..., mac_address_range_high_limit: _Optional[bytes] = ...) -> None: ...

class VlanIdentifierComponent(_message.Message):
    __slots__ = ("vid",)
    VID_FIELD_NUMBER: _ClassVar[int]
    vid: int
    def __init__(self, vid: _Optional[int] = ...) -> None: ...

class VlanPcpDeiComponent(_message.Message):
    __slots__ = ("pcp", "dei")
    PCP_FIELD_NUMBER: _ClassVar[int]
    DEI_FIELD_NUMBER: _ClassVar[int]
    pcp: int
    dei: bool
    def __init__(self, pcp: _Optional[int] = ..., dei: _Optional[bool] = ...) -> None: ...

class ExtendedVlanPcpDeiComponent(_message.Message):
    __slots__ = ("pcp_present", "pcp", "dei_present", "dei")
    PCP_PRESENT_FIELD_NUMBER: _ClassVar[int]
    PCP_FIELD_NUMBER: _ClassVar[int]
    DEI_PRESENT_FIELD_NUMBER: _ClassVar[int]
    DEI_FIELD_NUMBER: _ClassVar[int]
    pcp_present: bool
    pcp: int
    dei_present: bool
    dei: bool
    def __init__(self, pcp_present: _Optional[bool] = ..., pcp: _Optional[int] = ..., dei_present: _Optional[bool] = ..., dei: _Optional[bool] = ...) -> None: ...

class EthertypeComponent(_message.Message):
    __slots__ = ("ethertype",)
    ETHERTYPE_FIELD_NUMBER: _ClassVar[int]
    ethertype: int
    def __init__(self, ethertype: _Optional[int] = ...) -> None: ...

class RtpMultiplexedMediaIdentificationInformation(_message.Message):
    __slots__ = ("number_of_entries", "entries")
    NUMBER_OF_ENTRIES_FIELD_NUMBER: _ClassVar[int]
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    number_of_entries: int
    entries: _containers.RepeatedCompositeFieldContainer[RtpMultiplexedMediaIdentificationInformationEntry]
    def __init__(self, number_of_entries: _Optional[int] = ..., entries: _Optional[_Iterable[_Union[RtpMultiplexedMediaIdentificationInformationEntry, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class RtpMultiplexedMediaIdentificationInformationEntry(_message.Message):
    __slots__ = ("length_of_value_part", "ssrc_present", "payload_type_present", "mid_identification_tag_present", "rtp_sdes_header_extension_id_for_mid_present", "rtcp_packet_type_present", "ssrc", "payload_type", "mid_identification_tag", "rtp_sdes_header_extension_id_for_mid", "rtcp_packet_type")
    LENGTH_OF_VALUE_PART_FIELD_NUMBER: _ClassVar[int]
    SSRC_PRESENT_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_TYPE_PRESENT_FIELD_NUMBER: _ClassVar[int]
    MID_IDENTIFICATION_TAG_PRESENT_FIELD_NUMBER: _ClassVar[int]
    RTP_SDES_HEADER_EXTENSION_ID_FOR_MID_PRESENT_FIELD_NUMBER: _ClassVar[int]
    RTCP_PACKET_TYPE_PRESENT_FIELD_NUMBER: _ClassVar[int]
    SSRC_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_TYPE_FIELD_NUMBER: _ClassVar[int]
    MID_IDENTIFICATION_TAG_FIELD_NUMBER: _ClassVar[int]
    RTP_SDES_HEADER_EXTENSION_ID_FOR_MID_FIELD_NUMBER: _ClassVar[int]
    RTCP_PACKET_TYPE_FIELD_NUMBER: _ClassVar[int]
    length_of_value_part: int
    ssrc_present: bool
    payload_type_present: bool
    mid_identification_tag_present: bool
    rtp_sdes_header_extension_id_for_mid_present: bool
    rtcp_packet_type_present: bool
    ssrc: int
    payload_type: int
    mid_identification_tag: MidIdentificationTag
    rtp_sdes_header_extension_id_for_mid: int
    rtcp_packet_type: int
    def __init__(self, length_of_value_part: _Optional[int] = ..., ssrc_present: _Optional[bool] = ..., payload_type_present: _Optional[bool] = ..., mid_identification_tag_present: _Optional[bool] = ..., rtp_sdes_header_extension_id_for_mid_present: _Optional[bool] = ..., rtcp_packet_type_present: _Optional[bool] = ..., ssrc: _Optional[int] = ..., payload_type: _Optional[int] = ..., mid_identification_tag: _Optional[_Union[MidIdentificationTag, _Mapping[_Any, _Any]]] = ..., rtp_sdes_header_extension_id_for_mid: _Optional[int] = ..., rtcp_packet_type: _Optional[int] = ...) -> None: ...

class MidIdentificationTag(_message.Message):
    __slots__ = ("length", "tag")
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    TAG_FIELD_NUMBER: _ClassVar[int]
    length: int
    tag: bytes
    def __init__(self, length: _Optional[int] = ..., tag: _Optional[bytes] = ...) -> None: ...

class UnknownPacketFilterComponent(_message.Message):
    __slots__ = ("type_identifier", "value")
    TYPE_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    type_identifier: int
    value: bytes
    def __init__(self, type_identifier: _Optional[int] = ..., value: _Optional[bytes] = ...) -> None: ...

class RequestedQosFlowDescriptions(_message.Message):
    __slots__ = ("qos_flow_descriptions",)
    QOS_FLOW_DESCRIPTIONS_FIELD_NUMBER: _ClassVar[int]
    qos_flow_descriptions: _containers.RepeatedCompositeFieldContainer[QosFlowDescription]
    def __init__(self, qos_flow_descriptions: _Optional[_Iterable[_Union[QosFlowDescription, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class QosFlowDescription(_message.Message):
    __slots__ = ("qos_flow_identifier", "operation_code", "e_bit", "number_of_parameters", "parameters")
    QOS_FLOW_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    OPERATION_CODE_FIELD_NUMBER: _ClassVar[int]
    E_BIT_FIELD_NUMBER: _ClassVar[int]
    NUMBER_OF_PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    qos_flow_identifier: int
    operation_code: _nas_5gsm_common_pb2.QosFlowOperationCode
    e_bit: bool
    number_of_parameters: int
    parameters: _containers.RepeatedCompositeFieldContainer[QosFlowParameter]
    def __init__(self, qos_flow_identifier: _Optional[int] = ..., operation_code: _Optional[_Union[_nas_5gsm_common_pb2.QosFlowOperationCode, str]] = ..., e_bit: _Optional[bool] = ..., number_of_parameters: _Optional[int] = ..., parameters: _Optional[_Iterable[_Union[QosFlowParameter, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class QosFlowParameter(_message.Message):
    __slots__ = ("identifier", "length", "five_qi", "gfbr_uplink", "gfbr_downlink", "mfbr_uplink", "mfbr_downlink", "averaging_window", "eps_bearer_identity", "unknown")
    IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    FIVE_QI_FIELD_NUMBER: _ClassVar[int]
    GFBR_UPLINK_FIELD_NUMBER: _ClassVar[int]
    GFBR_DOWNLINK_FIELD_NUMBER: _ClassVar[int]
    MFBR_UPLINK_FIELD_NUMBER: _ClassVar[int]
    MFBR_DOWNLINK_FIELD_NUMBER: _ClassVar[int]
    AVERAGING_WINDOW_FIELD_NUMBER: _ClassVar[int]
    EPS_BEARER_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    UNKNOWN_FIELD_NUMBER: _ClassVar[int]
    identifier: _nas_5gsm_common_pb2.QosFlowParameterIdentifier
    length: int
    five_qi: FiveQi
    gfbr_uplink: QosFlowBitRate
    gfbr_downlink: QosFlowBitRate
    mfbr_uplink: QosFlowBitRate
    mfbr_downlink: QosFlowBitRate
    averaging_window: AveragingWindow
    eps_bearer_identity: EpsBearerIdentityParameter
    unknown: UnknownQosFlowParameter
    def __init__(self, identifier: _Optional[_Union[_nas_5gsm_common_pb2.QosFlowParameterIdentifier, str]] = ..., length: _Optional[int] = ..., five_qi: _Optional[_Union[FiveQi, _Mapping[_Any, _Any]]] = ..., gfbr_uplink: _Optional[_Union[QosFlowBitRate, _Mapping[_Any, _Any]]] = ..., gfbr_downlink: _Optional[_Union[QosFlowBitRate, _Mapping[_Any, _Any]]] = ..., mfbr_uplink: _Optional[_Union[QosFlowBitRate, _Mapping[_Any, _Any]]] = ..., mfbr_downlink: _Optional[_Union[QosFlowBitRate, _Mapping[_Any, _Any]]] = ..., averaging_window: _Optional[_Union[AveragingWindow, _Mapping[_Any, _Any]]] = ..., eps_bearer_identity: _Optional[_Union[EpsBearerIdentityParameter, _Mapping[_Any, _Any]]] = ..., unknown: _Optional[_Union[UnknownQosFlowParameter, _Mapping[_Any, _Any]]] = ...) -> None: ...

class FiveQi(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: int
    def __init__(self, value: _Optional[int] = ...) -> None: ...

class QosFlowBitRate(_message.Message):
    __slots__ = ("unit", "value")
    UNIT_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    unit: int
    value: int
    def __init__(self, unit: _Optional[int] = ..., value: _Optional[int] = ...) -> None: ...

class AveragingWindow(_message.Message):
    __slots__ = ("milliseconds",)
    MILLISECONDS_FIELD_NUMBER: _ClassVar[int]
    milliseconds: int
    def __init__(self, milliseconds: _Optional[int] = ...) -> None: ...

class EpsBearerIdentityParameter(_message.Message):
    __slots__ = ("eps_bearer_identity",)
    EPS_BEARER_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    eps_bearer_identity: int
    def __init__(self, eps_bearer_identity: _Optional[int] = ...) -> None: ...

class UnknownQosFlowParameter(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class RequestedMbsContainer(_message.Message):
    __slots__ = ("multicast_mbs_session_information",)
    MULTICAST_MBS_SESSION_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    multicast_mbs_session_information: _containers.RepeatedCompositeFieldContainer[MulticastMbsSessionInformation]
    def __init__(self, multicast_mbs_session_information: _Optional[_Iterable[_Union[MulticastMbsSessionInformation, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class MulticastMbsSessionInformation(_message.Message):
    __slots__ = ("mbs_operation", "type_of_multicast_mbs_session_id", "tmgi", "source_specific_ip_multicast_address_ipv4", "source_specific_ip_multicast_address_ipv6")
    MBS_OPERATION_FIELD_NUMBER: _ClassVar[int]
    TYPE_OF_MULTICAST_MBS_SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    TMGI_FIELD_NUMBER: _ClassVar[int]
    SOURCE_SPECIFIC_IP_MULTICAST_ADDRESS_IPV4_FIELD_NUMBER: _ClassVar[int]
    SOURCE_SPECIFIC_IP_MULTICAST_ADDRESS_IPV6_FIELD_NUMBER: _ClassVar[int]
    mbs_operation: _nas_5gsm_common_pb2.MbsOperation
    type_of_multicast_mbs_session_id: _nas_5gsm_common_pb2.MulticastMbsSessionIdType
    tmgi: Tmgi
    source_specific_ip_multicast_address_ipv4: SourceSpecificIpMulticastAddressIpv4
    source_specific_ip_multicast_address_ipv6: SourceSpecificIpMulticastAddressIpv6
    def __init__(self, mbs_operation: _Optional[_Union[_nas_5gsm_common_pb2.MbsOperation, str]] = ..., type_of_multicast_mbs_session_id: _Optional[_Union[_nas_5gsm_common_pb2.MulticastMbsSessionIdType, str]] = ..., tmgi: _Optional[_Union[Tmgi, _Mapping[_Any, _Any]]] = ..., source_specific_ip_multicast_address_ipv4: _Optional[_Union[SourceSpecificIpMulticastAddressIpv4, _Mapping[_Any, _Any]]] = ..., source_specific_ip_multicast_address_ipv6: _Optional[_Union[SourceSpecificIpMulticastAddressIpv6, _Mapping[_Any, _Any]]] = ...) -> None: ...

class Tmgi(_message.Message):
    __slots__ = ("length_of_tmgi_contents", "mbms_service_id", "mcc_mnc")
    LENGTH_OF_TMGI_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    MBMS_SERVICE_ID_FIELD_NUMBER: _ClassVar[int]
    MCC_MNC_FIELD_NUMBER: _ClassVar[int]
    length_of_tmgi_contents: int
    mbms_service_id: bytes
    mcc_mnc: bytes
    def __init__(self, length_of_tmgi_contents: _Optional[int] = ..., mbms_service_id: _Optional[bytes] = ..., mcc_mnc: _Optional[bytes] = ...) -> None: ...

class SourceSpecificIpMulticastAddressIpv4(_message.Message):
    __slots__ = ("source_ipv4_address", "destination_ipv4_address")
    SOURCE_IPV4_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    DESTINATION_IPV4_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    source_ipv4_address: bytes
    destination_ipv4_address: bytes
    def __init__(self, source_ipv4_address: _Optional[bytes] = ..., destination_ipv4_address: _Optional[bytes] = ...) -> None: ...

class SourceSpecificIpMulticastAddressIpv6(_message.Message):
    __slots__ = ("source_ipv6_address", "destination_ipv6_address")
    SOURCE_IPV6_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    DESTINATION_IPV6_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    source_ipv6_address: bytes
    destination_ipv6_address: bytes
    def __init__(self, source_ipv6_address: _Optional[bytes] = ..., destination_ipv6_address: _Optional[bytes] = ...) -> None: ...

class ServiceLevelAaContainer(_message.Message):
    __slots__ = ("parameters",)
    PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    parameters: _containers.RepeatedCompositeFieldContainer[ServiceLevelAaParameter]
    def __init__(self, parameters: _Optional[_Iterable[_Union[ServiceLevelAaParameter, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class ServiceLevelAaParameter(_message.Message):
    __slots__ = ("parameter_type", "length", "service_level_device_id", "service_level_aa_server_address", "service_level_aa_response", "service_level_aa_payload_type", "service_level_aa_payload", "service_level_aa_pending_indication", "service_level_aa_service_status_indication", "unknown")
    PARAMETER_TYPE_FIELD_NUMBER: _ClassVar[int]
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    SERVICE_LEVEL_DEVICE_ID_FIELD_NUMBER: _ClassVar[int]
    SERVICE_LEVEL_AA_SERVER_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    SERVICE_LEVEL_AA_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    SERVICE_LEVEL_AA_PAYLOAD_TYPE_FIELD_NUMBER: _ClassVar[int]
    SERVICE_LEVEL_AA_PAYLOAD_FIELD_NUMBER: _ClassVar[int]
    SERVICE_LEVEL_AA_PENDING_INDICATION_FIELD_NUMBER: _ClassVar[int]
    SERVICE_LEVEL_AA_SERVICE_STATUS_INDICATION_FIELD_NUMBER: _ClassVar[int]
    UNKNOWN_FIELD_NUMBER: _ClassVar[int]
    parameter_type: _nas_5gsm_common_pb2.ServiceLevelAaParameterType
    length: int
    service_level_device_id: ServiceLevelDeviceId
    service_level_aa_server_address: ServiceLevelAaServerAddress
    service_level_aa_response: ServiceLevelAaResponse
    service_level_aa_payload_type: ServiceLevelAaPayloadTypeIndicator
    service_level_aa_payload: ServiceLevelAaPayload
    service_level_aa_pending_indication: ServiceLevelAaPendingIndication
    service_level_aa_service_status_indication: ServiceLevelAaServiceStatusIndication
    unknown: UnknownServiceLevelAaParameter
    def __init__(self, parameter_type: _Optional[_Union[_nas_5gsm_common_pb2.ServiceLevelAaParameterType, str]] = ..., length: _Optional[int] = ..., service_level_device_id: _Optional[_Union[ServiceLevelDeviceId, _Mapping[_Any, _Any]]] = ..., service_level_aa_server_address: _Optional[_Union[ServiceLevelAaServerAddress, _Mapping[_Any, _Any]]] = ..., service_level_aa_response: _Optional[_Union[ServiceLevelAaResponse, _Mapping[_Any, _Any]]] = ..., service_level_aa_payload_type: _Optional[_Union[ServiceLevelAaPayloadTypeIndicator, _Mapping[_Any, _Any]]] = ..., service_level_aa_payload: _Optional[_Union[ServiceLevelAaPayload, _Mapping[_Any, _Any]]] = ..., service_level_aa_pending_indication: _Optional[_Union[ServiceLevelAaPendingIndication, _Mapping[_Any, _Any]]] = ..., service_level_aa_service_status_indication: _Optional[_Union[ServiceLevelAaServiceStatusIndication, _Mapping[_Any, _Any]]] = ..., unknown: _Optional[_Union[UnknownServiceLevelAaParameter, _Mapping[_Any, _Any]]] = ...) -> None: ...

class ServiceLevelDeviceId(_message.Message):
    __slots__ = ("device_id",)
    DEVICE_ID_FIELD_NUMBER: _ClassVar[int]
    device_id: str
    def __init__(self, device_id: _Optional[str] = ...) -> None: ...

class ServiceLevelAaServerAddress(_message.Message):
    __slots__ = ("address_type", "ipv4_address", "ipv6_address", "ipv4v6_address", "fqdn")
    class ServerAddressType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        SERVER_ADDRESS_TYPE_UNSPECIFIED: _ClassVar[ServiceLevelAaServerAddress.ServerAddressType]
        SERVER_ADDRESS_TYPE_IPV4: _ClassVar[ServiceLevelAaServerAddress.ServerAddressType]
        SERVER_ADDRESS_TYPE_IPV6: _ClassVar[ServiceLevelAaServerAddress.ServerAddressType]
        SERVER_ADDRESS_TYPE_IPV4V6: _ClassVar[ServiceLevelAaServerAddress.ServerAddressType]
        SERVER_ADDRESS_TYPE_FQDN: _ClassVar[ServiceLevelAaServerAddress.ServerAddressType]
    SERVER_ADDRESS_TYPE_UNSPECIFIED: ServiceLevelAaServerAddress.ServerAddressType
    SERVER_ADDRESS_TYPE_IPV4: ServiceLevelAaServerAddress.ServerAddressType
    SERVER_ADDRESS_TYPE_IPV6: ServiceLevelAaServerAddress.ServerAddressType
    SERVER_ADDRESS_TYPE_IPV4V6: ServiceLevelAaServerAddress.ServerAddressType
    SERVER_ADDRESS_TYPE_FQDN: ServiceLevelAaServerAddress.ServerAddressType
    ADDRESS_TYPE_FIELD_NUMBER: _ClassVar[int]
    IPV4_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    IPV6_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    IPV4V6_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    FQDN_FIELD_NUMBER: _ClassVar[int]
    address_type: ServiceLevelAaServerAddress.ServerAddressType
    ipv4_address: bytes
    ipv6_address: bytes
    ipv4v6_address: ServiceLevelAaServerAddressIpv4v6
    fqdn: bytes
    def __init__(self, address_type: _Optional[_Union[ServiceLevelAaServerAddress.ServerAddressType, str]] = ..., ipv4_address: _Optional[bytes] = ..., ipv6_address: _Optional[bytes] = ..., ipv4v6_address: _Optional[_Union[ServiceLevelAaServerAddressIpv4v6, _Mapping[_Any, _Any]]] = ..., fqdn: _Optional[bytes] = ...) -> None: ...

class ServiceLevelAaServerAddressIpv4v6(_message.Message):
    __slots__ = ("ipv4_address", "ipv6_address")
    IPV4_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    IPV6_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    ipv4_address: bytes
    ipv6_address: bytes
    def __init__(self, ipv4_address: _Optional[bytes] = ..., ipv6_address: _Optional[bytes] = ...) -> None: ...

class ServiceLevelAaPayload(_message.Message):
    __slots__ = ("payload",)
    PAYLOAD_FIELD_NUMBER: _ClassVar[int]
    payload: bytes
    def __init__(self, payload: _Optional[bytes] = ...) -> None: ...

class ServiceLevelAaResponse(_message.Message):
    __slots__ = ("service_level_aa_result", "c2_authorization_result")
    SERVICE_LEVEL_AA_RESULT_FIELD_NUMBER: _ClassVar[int]
    C2_AUTHORIZATION_RESULT_FIELD_NUMBER: _ClassVar[int]
    service_level_aa_result: _nas_5gsm_common_pb2.ServiceLevelAaResult
    c2_authorization_result: _nas_5gsm_common_pb2.ServiceLevelAaResult
    def __init__(self, service_level_aa_result: _Optional[_Union[_nas_5gsm_common_pb2.ServiceLevelAaResult, str]] = ..., c2_authorization_result: _Optional[_Union[_nas_5gsm_common_pb2.ServiceLevelAaResult, str]] = ...) -> None: ...

class ServiceLevelAaPayloadTypeIndicator(_message.Message):
    __slots__ = ("payload_type",)
    PAYLOAD_TYPE_FIELD_NUMBER: _ClassVar[int]
    payload_type: _nas_5gsm_common_pb2.ServiceLevelAaPayloadTypeValue
    def __init__(self, payload_type: _Optional[_Union[_nas_5gsm_common_pb2.ServiceLevelAaPayloadTypeValue, str]] = ...) -> None: ...

class ServiceLevelAaPendingIndication(_message.Message):
    __slots__ = ("service_level_aa_procedure_to_be_performed",)
    SERVICE_LEVEL_AA_PROCEDURE_TO_BE_PERFORMED_FIELD_NUMBER: _ClassVar[int]
    service_level_aa_procedure_to_be_performed: bool
    def __init__(self, service_level_aa_procedure_to_be_performed: _Optional[bool] = ...) -> None: ...

class ServiceLevelAaServiceStatusIndication(_message.Message):
    __slots__ = ("uas_services_enabled",)
    UAS_SERVICES_ENABLED_FIELD_NUMBER: _ClassVar[int]
    uas_services_enabled: bool
    def __init__(self, uas_services_enabled: _Optional[bool] = ...) -> None: ...

class UnknownServiceLevelAaParameter(_message.Message):
    __slots__ = ("contents",)
    CONTENTS_FIELD_NUMBER: _ClassVar[int]
    contents: bytes
    def __init__(self, contents: _Optional[bytes] = ...) -> None: ...

class Non3gppDelayBudget(_message.Message):
    __slots__ = ("delay_budgets",)
    DELAY_BUDGETS_FIELD_NUMBER: _ClassVar[int]
    delay_budgets: _containers.RepeatedCompositeFieldContainer[Non3gppDelayBudgetEntry]
    def __init__(self, delay_budgets: _Optional[_Iterable[_Union[Non3gppDelayBudgetEntry, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class Non3gppDelayBudgetEntry(_message.Message):
    __slots__ = ("non_3gpp_delay_budget_value", "packet_filter_present", "qfi_present", "number_of_qfis", "qfis", "packet_filters")
    NON_3GPP_DELAY_BUDGET_VALUE_FIELD_NUMBER: _ClassVar[int]
    PACKET_FILTER_PRESENT_FIELD_NUMBER: _ClassVar[int]
    QFI_PRESENT_FIELD_NUMBER: _ClassVar[int]
    NUMBER_OF_QFIS_FIELD_NUMBER: _ClassVar[int]
    QFIS_FIELD_NUMBER: _ClassVar[int]
    PACKET_FILTERS_FIELD_NUMBER: _ClassVar[int]
    non_3gpp_delay_budget_value: int
    packet_filter_present: bool
    qfi_present: bool
    number_of_qfis: int
    qfis: _containers.RepeatedCompositeFieldContainer[QosFlowIdentifierValue]
    packet_filters: PacketFilterList
    def __init__(self, non_3gpp_delay_budget_value: _Optional[int] = ..., packet_filter_present: _Optional[bool] = ..., qfi_present: _Optional[bool] = ..., number_of_qfis: _Optional[int] = ..., qfis: _Optional[_Iterable[_Union[QosFlowIdentifierValue, _Mapping[_Any, _Any]]]] = ..., packet_filters: _Optional[_Union[PacketFilterList, _Mapping[_Any, _Any]]] = ...) -> None: ...

class QosFlowIdentifierValue(_message.Message):
    __slots__ = ("qfi",)
    QFI_FIELD_NUMBER: _ClassVar[int]
    qfi: int
    def __init__(self, qfi: _Optional[int] = ...) -> None: ...

class UrspRuleEnforcementReports(_message.Message):
    __slots__ = ("reports",)
    REPORTS_FIELD_NUMBER: _ClassVar[int]
    reports: _containers.RepeatedCompositeFieldContainer[UrspRuleEnforcementReport]
    def __init__(self, reports: _Optional[_Iterable[_Union[UrspRuleEnforcementReport, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class UrspRuleEnforcementReport(_message.Message):
    __slots__ = ("number_of_connection_capability_identifiers", "connection_capability_identifiers")
    NUMBER_OF_CONNECTION_CAPABILITY_IDENTIFIERS_FIELD_NUMBER: _ClassVar[int]
    CONNECTION_CAPABILITY_IDENTIFIERS_FIELD_NUMBER: _ClassVar[int]
    number_of_connection_capability_identifiers: int
    connection_capability_identifiers: _containers.RepeatedCompositeFieldContainer[ConnectionCapabilityIdentifier]
    def __init__(self, number_of_connection_capability_identifiers: _Optional[int] = ..., connection_capability_identifiers: _Optional[_Iterable[_Union[ConnectionCapabilityIdentifier, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class ConnectionCapabilityIdentifier(_message.Message):
    __slots__ = ("identifier",)
    IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    identifier: bytes
    def __init__(self, identifier: _Optional[bytes] = ...) -> None: ...

class Non3gppDeviceInformation(_message.Message):
    __slots__ = ("pdu_session_type", "devices")
    PDU_SESSION_TYPE_FIELD_NUMBER: _ClassVar[int]
    DEVICES_FIELD_NUMBER: _ClassVar[int]
    pdu_session_type: _nas_5gsm_common_pb2.Non3gppPduSessionType
    devices: _containers.RepeatedCompositeFieldContainer[Non3gppDevice]
    def __init__(self, pdu_session_type: _Optional[_Union[_nas_5gsm_common_pb2.Non3gppPduSessionType, str]] = ..., devices: _Optional[_Iterable[_Union[Non3gppDevice, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class Non3gppDevice(_message.Message):
    __slots__ = ("length", "length_of_non_3gpp_device_identifier", "non_3gpp_device_identifier", "ipv4_connection_information", "ipv6_connection_information", "ipv4v6_connection_information", "ethernet_connection_information")
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    LENGTH_OF_NON_3GPP_DEVICE_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    NON_3GPP_DEVICE_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    IPV4_CONNECTION_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    IPV6_CONNECTION_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    IPV4V6_CONNECTION_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    ETHERNET_CONNECTION_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    length: int
    length_of_non_3gpp_device_identifier: int
    non_3gpp_device_identifier: bytes
    ipv4_connection_information: Ipv4ConnectionInformation
    ipv6_connection_information: Ipv6ConnectionInformation
    ipv4v6_connection_information: Ipv4v6ConnectionInformation
    ethernet_connection_information: EthernetConnectionInformation
    def __init__(self, length: _Optional[int] = ..., length_of_non_3gpp_device_identifier: _Optional[int] = ..., non_3gpp_device_identifier: _Optional[bytes] = ..., ipv4_connection_information: _Optional[_Union[Ipv4ConnectionInformation, _Mapping[_Any, _Any]]] = ..., ipv6_connection_information: _Optional[_Union[Ipv6ConnectionInformation, _Mapping[_Any, _Any]]] = ..., ipv4v6_connection_information: _Optional[_Union[Ipv4v6ConnectionInformation, _Mapping[_Any, _Any]]] = ..., ethernet_connection_information: _Optional[_Union[EthernetConnectionInformation, _Mapping[_Any, _Any]]] = ...) -> None: ...

class PortRange(_message.Message):
    __slots__ = ("port_range_low_limit", "port_range_high_limit")
    PORT_RANGE_LOW_LIMIT_FIELD_NUMBER: _ClassVar[int]
    PORT_RANGE_HIGH_LIMIT_FIELD_NUMBER: _ClassVar[int]
    port_range_low_limit: int
    port_range_high_limit: int
    def __init__(self, port_range_low_limit: _Optional[int] = ..., port_range_high_limit: _Optional[int] = ...) -> None: ...

class Ipv6AddressAndPrefix(_message.Message):
    __slots__ = ("ipv6_address", "prefix_length")
    IPV6_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    PREFIX_LENGTH_FIELD_NUMBER: _ClassVar[int]
    ipv6_address: bytes
    prefix_length: int
    def __init__(self, ipv6_address: _Optional[bytes] = ..., prefix_length: _Optional[int] = ...) -> None: ...

class Ipv4ConnectionInformation(_message.Message):
    __slots__ = ("ipv4_address_present", "ipv4_port_range_present", "ipv4_address", "number_of_ipv4_port_ranges", "ipv4_port_ranges")
    IPV4_ADDRESS_PRESENT_FIELD_NUMBER: _ClassVar[int]
    IPV4_PORT_RANGE_PRESENT_FIELD_NUMBER: _ClassVar[int]
    IPV4_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    NUMBER_OF_IPV4_PORT_RANGES_FIELD_NUMBER: _ClassVar[int]
    IPV4_PORT_RANGES_FIELD_NUMBER: _ClassVar[int]
    ipv4_address_present: bool
    ipv4_port_range_present: bool
    ipv4_address: bytes
    number_of_ipv4_port_ranges: int
    ipv4_port_ranges: _containers.RepeatedCompositeFieldContainer[PortRange]
    def __init__(self, ipv4_address_present: _Optional[bool] = ..., ipv4_port_range_present: _Optional[bool] = ..., ipv4_address: _Optional[bytes] = ..., number_of_ipv4_port_ranges: _Optional[int] = ..., ipv4_port_ranges: _Optional[_Iterable[_Union[PortRange, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class Ipv6ConnectionInformation(_message.Message):
    __slots__ = ("ipv6_prefix_present", "ipv6_port_range_present", "ipv6_address", "ipv6_prefix", "number_of_ipv6_port_ranges", "ipv6_port_ranges")
    IPV6_PREFIX_PRESENT_FIELD_NUMBER: _ClassVar[int]
    IPV6_PORT_RANGE_PRESENT_FIELD_NUMBER: _ClassVar[int]
    IPV6_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    IPV6_PREFIX_FIELD_NUMBER: _ClassVar[int]
    NUMBER_OF_IPV6_PORT_RANGES_FIELD_NUMBER: _ClassVar[int]
    IPV6_PORT_RANGES_FIELD_NUMBER: _ClassVar[int]
    ipv6_prefix_present: bool
    ipv6_port_range_present: bool
    ipv6_address: bytes
    ipv6_prefix: Ipv6AddressAndPrefix
    number_of_ipv6_port_ranges: int
    ipv6_port_ranges: _containers.RepeatedCompositeFieldContainer[PortRange]
    def __init__(self, ipv6_prefix_present: _Optional[bool] = ..., ipv6_port_range_present: _Optional[bool] = ..., ipv6_address: _Optional[bytes] = ..., ipv6_prefix: _Optional[_Union[Ipv6AddressAndPrefix, _Mapping[_Any, _Any]]] = ..., number_of_ipv6_port_ranges: _Optional[int] = ..., ipv6_port_ranges: _Optional[_Iterable[_Union[PortRange, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class Ipv4v6ConnectionInformation(_message.Message):
    __slots__ = ("ipv4_address_presence", "ipv4_port_range_present", "ipv6_address_or_prefix_presence", "ipv6_port_range_present", "ipv4_address", "number_of_ipv4_port_ranges", "ipv4_port_ranges", "ipv6_address", "ipv6_prefix", "number_of_ipv6_port_ranges", "ipv6_port_ranges")
    class Ipv4AddressPresence(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        IPV4_ADDRESS_PRESENCE_NO_IPV4_ADDRESS_APPLICABLE: _ClassVar[Ipv4v6ConnectionInformation.Ipv4AddressPresence]
        IPV4_ADDRESS_PRESENCE_APPLICABLE_IPV4_ADDRESS_INCLUDED: _ClassVar[Ipv4v6ConnectionInformation.Ipv4AddressPresence]
        IPV4_ADDRESS_PRESENCE_APPLICABLE_IPV4_ADDRESS_NOT_INCLUDED: _ClassVar[Ipv4v6ConnectionInformation.Ipv4AddressPresence]
        IPV4_ADDRESS_PRESENCE_RESERVED: _ClassVar[Ipv4v6ConnectionInformation.Ipv4AddressPresence]
    IPV4_ADDRESS_PRESENCE_NO_IPV4_ADDRESS_APPLICABLE: Ipv4v6ConnectionInformation.Ipv4AddressPresence
    IPV4_ADDRESS_PRESENCE_APPLICABLE_IPV4_ADDRESS_INCLUDED: Ipv4v6ConnectionInformation.Ipv4AddressPresence
    IPV4_ADDRESS_PRESENCE_APPLICABLE_IPV4_ADDRESS_NOT_INCLUDED: Ipv4v6ConnectionInformation.Ipv4AddressPresence
    IPV4_ADDRESS_PRESENCE_RESERVED: Ipv4v6ConnectionInformation.Ipv4AddressPresence
    class Ipv6AddressOrPrefixPresence(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        IPV6_ADDRESS_OR_PREFIX_PRESENCE_NONE: _ClassVar[Ipv4v6ConnectionInformation.Ipv6AddressOrPrefixPresence]
        IPV6_ADDRESS_OR_PREFIX_PRESENCE_ADDRESS: _ClassVar[Ipv4v6ConnectionInformation.Ipv6AddressOrPrefixPresence]
        IPV6_ADDRESS_OR_PREFIX_PRESENCE_PREFIX: _ClassVar[Ipv4v6ConnectionInformation.Ipv6AddressOrPrefixPresence]
        IPV6_ADDRESS_OR_PREFIX_PRESENCE_RESERVED: _ClassVar[Ipv4v6ConnectionInformation.Ipv6AddressOrPrefixPresence]
    IPV6_ADDRESS_OR_PREFIX_PRESENCE_NONE: Ipv4v6ConnectionInformation.Ipv6AddressOrPrefixPresence
    IPV6_ADDRESS_OR_PREFIX_PRESENCE_ADDRESS: Ipv4v6ConnectionInformation.Ipv6AddressOrPrefixPresence
    IPV6_ADDRESS_OR_PREFIX_PRESENCE_PREFIX: Ipv4v6ConnectionInformation.Ipv6AddressOrPrefixPresence
    IPV6_ADDRESS_OR_PREFIX_PRESENCE_RESERVED: Ipv4v6ConnectionInformation.Ipv6AddressOrPrefixPresence
    IPV4_ADDRESS_PRESENCE_FIELD_NUMBER: _ClassVar[int]
    IPV4_PORT_RANGE_PRESENT_FIELD_NUMBER: _ClassVar[int]
    IPV6_ADDRESS_OR_PREFIX_PRESENCE_FIELD_NUMBER: _ClassVar[int]
    IPV6_PORT_RANGE_PRESENT_FIELD_NUMBER: _ClassVar[int]
    IPV4_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    NUMBER_OF_IPV4_PORT_RANGES_FIELD_NUMBER: _ClassVar[int]
    IPV4_PORT_RANGES_FIELD_NUMBER: _ClassVar[int]
    IPV6_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    IPV6_PREFIX_FIELD_NUMBER: _ClassVar[int]
    NUMBER_OF_IPV6_PORT_RANGES_FIELD_NUMBER: _ClassVar[int]
    IPV6_PORT_RANGES_FIELD_NUMBER: _ClassVar[int]
    ipv4_address_presence: Ipv4v6ConnectionInformation.Ipv4AddressPresence
    ipv4_port_range_present: bool
    ipv6_address_or_prefix_presence: Ipv4v6ConnectionInformation.Ipv6AddressOrPrefixPresence
    ipv6_port_range_present: bool
    ipv4_address: bytes
    number_of_ipv4_port_ranges: int
    ipv4_port_ranges: _containers.RepeatedCompositeFieldContainer[PortRange]
    ipv6_address: bytes
    ipv6_prefix: Ipv6AddressAndPrefix
    number_of_ipv6_port_ranges: int
    ipv6_port_ranges: _containers.RepeatedCompositeFieldContainer[PortRange]
    def __init__(self, ipv4_address_presence: _Optional[_Union[Ipv4v6ConnectionInformation.Ipv4AddressPresence, str]] = ..., ipv4_port_range_present: _Optional[bool] = ..., ipv6_address_or_prefix_presence: _Optional[_Union[Ipv4v6ConnectionInformation.Ipv6AddressOrPrefixPresence, str]] = ..., ipv6_port_range_present: _Optional[bool] = ..., ipv4_address: _Optional[bytes] = ..., number_of_ipv4_port_ranges: _Optional[int] = ..., ipv4_port_ranges: _Optional[_Iterable[_Union[PortRange, _Mapping[_Any, _Any]]]] = ..., ipv6_address: _Optional[bytes] = ..., ipv6_prefix: _Optional[_Union[Ipv6AddressAndPrefix, _Mapping[_Any, _Any]]] = ..., number_of_ipv6_port_ranges: _Optional[int] = ..., ipv6_port_ranges: _Optional[_Iterable[_Union[PortRange, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class EthernetConnectionInformation(_message.Message):
    __slots__ = ("vlan_tag_id_present", "mac_address", "vlan_tag_id")
    VLAN_TAG_ID_PRESENT_FIELD_NUMBER: _ClassVar[int]
    MAC_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    VLAN_TAG_ID_FIELD_NUMBER: _ClassVar[int]
    vlan_tag_id_present: bool
    mac_address: bytes
    vlan_tag_id: int
    def __init__(self, vlan_tag_id_present: _Optional[bool] = ..., mac_address: _Optional[bytes] = ..., vlan_tag_id: _Optional[int] = ...) -> None: ...

class AlwaysOnPduSessionIndication(_message.Message):
    __slots__ = ("apsi",)
    APSI_FIELD_NUMBER: _ClassVar[int]
    apsi: bool
    def __init__(self, apsi: _Optional[bool] = ...) -> None: ...

class AllowedSscMode(_message.Message):
    __slots__ = ("ssc1", "ssc2", "ssc3")
    SSC1_FIELD_NUMBER: _ClassVar[int]
    SSC2_FIELD_NUMBER: _ClassVar[int]
    SSC3_FIELD_NUMBER: _ClassVar[int]
    ssc1: bool
    ssc2: bool
    ssc3: bool
    def __init__(self, ssc1: _Optional[bool] = ..., ssc2: _Optional[bool] = ..., ssc3: _Optional[bool] = ...) -> None: ...

class PduAddress(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class PduSessionType(_message.Message):
    __slots__ = ("pdu_session_type_value",)
    PDU_SESSION_TYPE_VALUE_FIELD_NUMBER: _ClassVar[int]
    pdu_session_type_value: int
    def __init__(self, pdu_session_type_value: _Optional[int] = ...) -> None: ...

class SessionAmbr(_message.Message):
    __slots__ = ("unit_for_session_ambr_for_downlink", "session_ambr_for_downlink", "unit_for_session_ambr_for_uplink", "session_ambr_for_uplink")
    UNIT_FOR_SESSION_AMBR_FOR_DOWNLINK_FIELD_NUMBER: _ClassVar[int]
    SESSION_AMBR_FOR_DOWNLINK_FIELD_NUMBER: _ClassVar[int]
    UNIT_FOR_SESSION_AMBR_FOR_UPLINK_FIELD_NUMBER: _ClassVar[int]
    SESSION_AMBR_FOR_UPLINK_FIELD_NUMBER: _ClassVar[int]
    unit_for_session_ambr_for_downlink: int
    session_ambr_for_downlink: int
    unit_for_session_ambr_for_uplink: int
    session_ambr_for_uplink: int
    def __init__(self, unit_for_session_ambr_for_downlink: _Optional[int] = ..., session_ambr_for_downlink: _Optional[int] = ..., unit_for_session_ambr_for_uplink: _Optional[int] = ..., session_ambr_for_uplink: _Optional[int] = ...) -> None: ...

class SmPduDnRequestContainer(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class SscMode(_message.Message):
    __slots__ = ("ssc_mode_value",)
    SSC_MODE_VALUE_FIELD_NUMBER: _ClassVar[int]
    ssc_mode_value: int
    def __init__(self, ssc_mode_value: _Optional[int] = ...) -> None: ...

class ReattemptIndicator(_message.Message):
    __slots__ = ("ratc", "eplmnc")
    RATC_FIELD_NUMBER: _ClassVar[int]
    EPLMNC_FIELD_NUMBER: _ClassVar[int]
    ratc: bool
    eplmnc: bool
    def __init__(self, ratc: _Optional[bool] = ..., eplmnc: _Optional[bool] = ...) -> None: ...

class FiveGsmNetworkFeatureSupport(_message.Message):
    __slots__ = ("ept_s1", "naps")
    EPT_S1_FIELD_NUMBER: _ClassVar[int]
    NAPS_FIELD_NUMBER: _ClassVar[int]
    ept_s1: bool
    naps: bool
    def __init__(self, ept_s1: _Optional[bool] = ..., naps: _Optional[bool] = ...) -> None: ...

class ServingPlmnRateControl(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class FiveGsmCongestionReattemptIndicator(_message.Message):
    __slots__ = ("abo", "catbo")
    ABO_FIELD_NUMBER: _ClassVar[int]
    CATBO_FIELD_NUMBER: _ClassVar[int]
    abo: bool
    catbo: bool
    def __init__(self, abo: _Optional[bool] = ..., catbo: _Optional[bool] = ...) -> None: ...

class AtsssContainer(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class ControlPlaneOnlyIndication(_message.Message):
    __slots__ = ("cpoi_value",)
    CPOI_VALUE_FIELD_NUMBER: _ClassVar[int]
    cpoi_value: bool
    def __init__(self, cpoi_value: _Optional[bool] = ...) -> None: ...

class DsTtEthernetPortMacAddress(_message.Message):
    __slots__ = ("ds_tt_ethernet_port_mac_address_contents",)
    DS_TT_ETHERNET_PORT_MAC_ADDRESS_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    ds_tt_ethernet_port_mac_address_contents: bytes
    def __init__(self, ds_tt_ethernet_port_mac_address_contents: _Optional[bytes] = ...) -> None: ...

class UeDsTtResidenceTime(_message.Message):
    __slots__ = ("ue_ds_tt_residence_time_contents",)
    UE_DS_TT_RESIDENCE_TIME_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    ue_ds_tt_residence_time_contents: bytes
    def __init__(self, ue_ds_tt_residence_time_contents: _Optional[bytes] = ...) -> None: ...

class RemoteUeContextList(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class ReceivedMbsContainer(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class PduSessionPairId(_message.Message):
    __slots__ = ("pdu_session_pair_id",)
    PDU_SESSION_PAIR_ID_FIELD_NUMBER: _ClassVar[int]
    pdu_session_pair_id: int
    def __init__(self, pdu_session_pair_id: _Optional[int] = ...) -> None: ...

class Rsn(_message.Message):
    __slots__ = ("rsn",)
    RSN_FIELD_NUMBER: _ClassVar[int]
    rsn: int
    def __init__(self, rsn: _Optional[int] = ...) -> None: ...

class EcsAddress(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class N3qai(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class ProtocolDescription(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class EcnMarkingForL4sIndication(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...
