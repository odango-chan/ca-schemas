from nascodec.v1 import nas_options_pb2 as _nas_options_pb2
import nas_5gsm_common_pb2 as _nas_5gsm_common_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import Any as _Any, ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class PduAddressSessionType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PDU_ADDRESS_SESSION_TYPE_RESERVED_0: _ClassVar[PduAddressSessionType]
    PDU_ADDRESS_SESSION_TYPE_IPV4: _ClassVar[PduAddressSessionType]
    PDU_ADDRESS_SESSION_TYPE_IPV6: _ClassVar[PduAddressSessionType]
    PDU_ADDRESS_SESSION_TYPE_IPV4V6: _ClassVar[PduAddressSessionType]

class RemoteUeIdFormat(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    REMOTE_UE_ID_FORMAT_NAI: _ClassVar[RemoteUeIdFormat]
    REMOTE_UE_ID_FORMAT_64_BIT_STRING: _ClassVar[RemoteUeIdFormat]

class RemoteUeIdType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    REMOTE_UE_ID_TYPE_RESERVED_0: _ClassVar[RemoteUeIdType]
    REMOTE_UE_ID_TYPE_UP_PRUK_ID: _ClassVar[RemoteUeIdType]
    REMOTE_UE_ID_TYPE_CP_PRUK_ID: _ClassVar[RemoteUeIdType]
    REMOTE_UE_ID_TYPE_IMEI: _ClassVar[RemoteUeIdType]
    REMOTE_UE_ID_TYPE_IMEISV: _ClassVar[RemoteUeIdType]

class RemoteUeProtocol(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    REMOTE_UE_PROTOCOL_NO_IP_INFO: _ClassVar[RemoteUeProtocol]
    REMOTE_UE_PROTOCOL_IPV4: _ClassVar[RemoteUeProtocol]
    REMOTE_UE_PROTOCOL_IPV6: _ClassVar[RemoteUeProtocol]
    REMOTE_UE_PROTOCOL_UNSTRUCTURED: _ClassVar[RemoteUeProtocol]
    REMOTE_UE_PROTOCOL_ETHERNET: _ClassVar[RemoteUeProtocol]

class MbsDecision(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MBS_DECISION_UNUSED_0: _ClassVar[MbsDecision]
    MBS_DECISION_MBS_SERVICE_AREA_UPDATE: _ClassVar[MbsDecision]
    MBS_DECISION_MBS_JOIN_IS_ACCEPTED: _ClassVar[MbsDecision]
    MBS_DECISION_MBS_JOIN_IS_REJECTED: _ClassVar[MbsDecision]
    MBS_DECISION_REMOVE_UE_FROM_MULTICAST_MBS_SESSION: _ClassVar[MbsDecision]
    MBS_DECISION_MBS_SECURITY_INFORMATION_UPDATE: _ClassVar[MbsDecision]

class MbsServiceAreaIndication(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MBS_SERVICE_AREA_INDICATION_NOT_INCLUDED: _ClassVar[MbsServiceAreaIndication]
    MBS_SERVICE_AREA_INDICATION_MBS_TAI_LIST: _ClassVar[MbsServiceAreaIndication]
    MBS_SERVICE_AREA_INDICATION_NR_CGI_LIST: _ClassVar[MbsServiceAreaIndication]
    MBS_SERVICE_AREA_INDICATION_MBS_TAI_LIST_AND_NR_CGI_LIST: _ClassVar[MbsServiceAreaIndication]

class MbsRejectionCause(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MBS_REJECTION_CAUSE_NO_ADDITIONAL_INFORMATION: _ClassVar[MbsRejectionCause]
    MBS_REJECTION_CAUSE_INSUFFICIENT_RESOURCES: _ClassVar[MbsRejectionCause]
    MBS_REJECTION_CAUSE_USER_NOT_AUTHORIZED_TO_USE_MBS_SERVICE: _ClassVar[MbsRejectionCause]
    MBS_REJECTION_CAUSE_MULTICAST_MBS_SESSION_NOT_STARTED_OR_WILL_NOT_START_SOON: _ClassVar[MbsRejectionCause]
    MBS_REJECTION_CAUSE_USER_OUTSIDE_OF_LOCAL_MBS_SERVICE_AREA: _ClassVar[MbsRejectionCause]
    MBS_REJECTION_CAUSE_SESSION_CONTEXT_NOT_FOUND: _ClassVar[MbsRejectionCause]
    MBS_REJECTION_CAUSE_MULTICAST_MBS_SESSION_IS_RELEASED: _ClassVar[MbsRejectionCause]

class MbsIpAddressType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MBS_IP_ADDRESS_TYPE_IPV4: _ClassVar[MbsIpAddressType]
    MBS_IP_ADDRESS_TYPE_IPV6: _ClassVar[MbsIpAddressType]

class MbsTimerIndication(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MBS_TIMER_INDICATION_NO_MBS_TIMERS: _ClassVar[MbsTimerIndication]
    MBS_TIMER_INDICATION_MBS_START_TIME: _ClassVar[MbsTimerIndication]
    MBS_TIMER_INDICATION_MBS_BACK_OFF_TIMER: _ClassVar[MbsTimerIndication]

class EcsAddressType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ECS_ADDRESS_TYPE_IPV4: _ClassVar[EcsAddressType]
    ECS_ADDRESS_TYPE_IPV6: _ClassVar[EcsAddressType]
    ECS_ADDRESS_TYPE_FQDN: _ClassVar[EcsAddressType]
    ECS_ADDRESS_TYPE_UNSPECIFIED: _ClassVar[EcsAddressType]

class EcsSpatialValidityConditionType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ECS_SPATIAL_VALIDITY_CONDITION_TYPE_NO_SPATIAL_VALIDITY_CONDITION: _ClassVar[EcsSpatialValidityConditionType]
    ECS_SPATIAL_VALIDITY_CONDITION_TYPE_GEOGRAPHICAL_SERVICE_AREA: _ClassVar[EcsSpatialValidityConditionType]
    ECS_SPATIAL_VALIDITY_CONDITION_TYPE_TRACKING_AREA: _ClassVar[EcsSpatialValidityConditionType]
    ECS_SPATIAL_VALIDITY_CONDITION_TYPE_COUNTRY_WIDE: _ClassVar[EcsSpatialValidityConditionType]

class N3qaiParameterIdentifier(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    N3QAI_PARAMETER_IDENTIFIER_UNSPECIFIED: _ClassVar[N3qaiParameterIdentifier]
    N3QAI_PARAMETER_IDENTIFIER_5QI: _ClassVar[N3qaiParameterIdentifier]
    N3QAI_PARAMETER_IDENTIFIER_GFBR_UPLINK: _ClassVar[N3qaiParameterIdentifier]
    N3QAI_PARAMETER_IDENTIFIER_GFBR_DOWNLINK: _ClassVar[N3qaiParameterIdentifier]
    N3QAI_PARAMETER_IDENTIFIER_MFBR_UPLINK: _ClassVar[N3qaiParameterIdentifier]
    N3QAI_PARAMETER_IDENTIFIER_MFBR_DOWNLINK: _ClassVar[N3qaiParameterIdentifier]
    N3QAI_PARAMETER_IDENTIFIER_AVERAGING_WINDOW: _ClassVar[N3qaiParameterIdentifier]
    N3QAI_PARAMETER_IDENTIFIER_RESOURCE_TYPE: _ClassVar[N3qaiParameterIdentifier]
    N3QAI_PARAMETER_IDENTIFIER_PRIORITY_LEVEL: _ClassVar[N3qaiParameterIdentifier]
    N3QAI_PARAMETER_IDENTIFIER_PACKET_DELAY_BUDGET: _ClassVar[N3qaiParameterIdentifier]
    N3QAI_PARAMETER_IDENTIFIER_PACKET_ERROR_RATE: _ClassVar[N3qaiParameterIdentifier]
    N3QAI_PARAMETER_IDENTIFIER_MAXIMUM_DATA_BURST_VOLUME: _ClassVar[N3qaiParameterIdentifier]
    N3QAI_PARAMETER_IDENTIFIER_MAXIMUM_PACKET_LOSS_RATE_DOWNLINK: _ClassVar[N3qaiParameterIdentifier]
    N3QAI_PARAMETER_IDENTIFIER_MAXIMUM_PACKET_LOSS_RATE_UPLINK: _ClassVar[N3qaiParameterIdentifier]
    N3QAI_PARAMETER_IDENTIFIER_ARP: _ClassVar[N3qaiParameterIdentifier]
    N3QAI_PARAMETER_IDENTIFIER_PERIODICITY: _ClassVar[N3qaiParameterIdentifier]

class ProtocolDescriptionTransportProtocol(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PROTOCOL_DESCRIPTION_TRANSPORT_PROTOCOL_SPARE_0: _ClassVar[ProtocolDescriptionTransportProtocol]
    PROTOCOL_DESCRIPTION_TRANSPORT_PROTOCOL_RTP: _ClassVar[ProtocolDescriptionTransportProtocol]
    PROTOCOL_DESCRIPTION_TRANSPORT_PROTOCOL_SRTP: _ClassVar[ProtocolDescriptionTransportProtocol]

class RtpHeaderExtensionType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RTP_HEADER_EXTENSION_TYPE_SPARE_0: _ClassVar[RtpHeaderExtensionType]
    RTP_HEADER_EXTENSION_TYPE_RTP_HEADER_EXTENSION_FOR_PDU_SET_MARKING: _ClassVar[RtpHeaderExtensionType]

class RtpPayloadFormat(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RTP_PAYLOAD_FORMAT_SPARE_0: _ClassVar[RtpPayloadFormat]
    RTP_PAYLOAD_FORMAT_H264_AVC: _ClassVar[RtpPayloadFormat]
    RTP_PAYLOAD_FORMAT_H265_HEVC: _ClassVar[RtpPayloadFormat]
PDU_ADDRESS_SESSION_TYPE_RESERVED_0: PduAddressSessionType
PDU_ADDRESS_SESSION_TYPE_IPV4: PduAddressSessionType
PDU_ADDRESS_SESSION_TYPE_IPV6: PduAddressSessionType
PDU_ADDRESS_SESSION_TYPE_IPV4V6: PduAddressSessionType
REMOTE_UE_ID_FORMAT_NAI: RemoteUeIdFormat
REMOTE_UE_ID_FORMAT_64_BIT_STRING: RemoteUeIdFormat
REMOTE_UE_ID_TYPE_RESERVED_0: RemoteUeIdType
REMOTE_UE_ID_TYPE_UP_PRUK_ID: RemoteUeIdType
REMOTE_UE_ID_TYPE_CP_PRUK_ID: RemoteUeIdType
REMOTE_UE_ID_TYPE_IMEI: RemoteUeIdType
REMOTE_UE_ID_TYPE_IMEISV: RemoteUeIdType
REMOTE_UE_PROTOCOL_NO_IP_INFO: RemoteUeProtocol
REMOTE_UE_PROTOCOL_IPV4: RemoteUeProtocol
REMOTE_UE_PROTOCOL_IPV6: RemoteUeProtocol
REMOTE_UE_PROTOCOL_UNSTRUCTURED: RemoteUeProtocol
REMOTE_UE_PROTOCOL_ETHERNET: RemoteUeProtocol
MBS_DECISION_UNUSED_0: MbsDecision
MBS_DECISION_MBS_SERVICE_AREA_UPDATE: MbsDecision
MBS_DECISION_MBS_JOIN_IS_ACCEPTED: MbsDecision
MBS_DECISION_MBS_JOIN_IS_REJECTED: MbsDecision
MBS_DECISION_REMOVE_UE_FROM_MULTICAST_MBS_SESSION: MbsDecision
MBS_DECISION_MBS_SECURITY_INFORMATION_UPDATE: MbsDecision
MBS_SERVICE_AREA_INDICATION_NOT_INCLUDED: MbsServiceAreaIndication
MBS_SERVICE_AREA_INDICATION_MBS_TAI_LIST: MbsServiceAreaIndication
MBS_SERVICE_AREA_INDICATION_NR_CGI_LIST: MbsServiceAreaIndication
MBS_SERVICE_AREA_INDICATION_MBS_TAI_LIST_AND_NR_CGI_LIST: MbsServiceAreaIndication
MBS_REJECTION_CAUSE_NO_ADDITIONAL_INFORMATION: MbsRejectionCause
MBS_REJECTION_CAUSE_INSUFFICIENT_RESOURCES: MbsRejectionCause
MBS_REJECTION_CAUSE_USER_NOT_AUTHORIZED_TO_USE_MBS_SERVICE: MbsRejectionCause
MBS_REJECTION_CAUSE_MULTICAST_MBS_SESSION_NOT_STARTED_OR_WILL_NOT_START_SOON: MbsRejectionCause
MBS_REJECTION_CAUSE_USER_OUTSIDE_OF_LOCAL_MBS_SERVICE_AREA: MbsRejectionCause
MBS_REJECTION_CAUSE_SESSION_CONTEXT_NOT_FOUND: MbsRejectionCause
MBS_REJECTION_CAUSE_MULTICAST_MBS_SESSION_IS_RELEASED: MbsRejectionCause
MBS_IP_ADDRESS_TYPE_IPV4: MbsIpAddressType
MBS_IP_ADDRESS_TYPE_IPV6: MbsIpAddressType
MBS_TIMER_INDICATION_NO_MBS_TIMERS: MbsTimerIndication
MBS_TIMER_INDICATION_MBS_START_TIME: MbsTimerIndication
MBS_TIMER_INDICATION_MBS_BACK_OFF_TIMER: MbsTimerIndication
ECS_ADDRESS_TYPE_IPV4: EcsAddressType
ECS_ADDRESS_TYPE_IPV6: EcsAddressType
ECS_ADDRESS_TYPE_FQDN: EcsAddressType
ECS_ADDRESS_TYPE_UNSPECIFIED: EcsAddressType
ECS_SPATIAL_VALIDITY_CONDITION_TYPE_NO_SPATIAL_VALIDITY_CONDITION: EcsSpatialValidityConditionType
ECS_SPATIAL_VALIDITY_CONDITION_TYPE_GEOGRAPHICAL_SERVICE_AREA: EcsSpatialValidityConditionType
ECS_SPATIAL_VALIDITY_CONDITION_TYPE_TRACKING_AREA: EcsSpatialValidityConditionType
ECS_SPATIAL_VALIDITY_CONDITION_TYPE_COUNTRY_WIDE: EcsSpatialValidityConditionType
N3QAI_PARAMETER_IDENTIFIER_UNSPECIFIED: N3qaiParameterIdentifier
N3QAI_PARAMETER_IDENTIFIER_5QI: N3qaiParameterIdentifier
N3QAI_PARAMETER_IDENTIFIER_GFBR_UPLINK: N3qaiParameterIdentifier
N3QAI_PARAMETER_IDENTIFIER_GFBR_DOWNLINK: N3qaiParameterIdentifier
N3QAI_PARAMETER_IDENTIFIER_MFBR_UPLINK: N3qaiParameterIdentifier
N3QAI_PARAMETER_IDENTIFIER_MFBR_DOWNLINK: N3qaiParameterIdentifier
N3QAI_PARAMETER_IDENTIFIER_AVERAGING_WINDOW: N3qaiParameterIdentifier
N3QAI_PARAMETER_IDENTIFIER_RESOURCE_TYPE: N3qaiParameterIdentifier
N3QAI_PARAMETER_IDENTIFIER_PRIORITY_LEVEL: N3qaiParameterIdentifier
N3QAI_PARAMETER_IDENTIFIER_PACKET_DELAY_BUDGET: N3qaiParameterIdentifier
N3QAI_PARAMETER_IDENTIFIER_PACKET_ERROR_RATE: N3qaiParameterIdentifier
N3QAI_PARAMETER_IDENTIFIER_MAXIMUM_DATA_BURST_VOLUME: N3qaiParameterIdentifier
N3QAI_PARAMETER_IDENTIFIER_MAXIMUM_PACKET_LOSS_RATE_DOWNLINK: N3qaiParameterIdentifier
N3QAI_PARAMETER_IDENTIFIER_MAXIMUM_PACKET_LOSS_RATE_UPLINK: N3qaiParameterIdentifier
N3QAI_PARAMETER_IDENTIFIER_ARP: N3qaiParameterIdentifier
N3QAI_PARAMETER_IDENTIFIER_PERIODICITY: N3qaiParameterIdentifier
PROTOCOL_DESCRIPTION_TRANSPORT_PROTOCOL_SPARE_0: ProtocolDescriptionTransportProtocol
PROTOCOL_DESCRIPTION_TRANSPORT_PROTOCOL_RTP: ProtocolDescriptionTransportProtocol
PROTOCOL_DESCRIPTION_TRANSPORT_PROTOCOL_SRTP: ProtocolDescriptionTransportProtocol
RTP_HEADER_EXTENSION_TYPE_SPARE_0: RtpHeaderExtensionType
RTP_HEADER_EXTENSION_TYPE_RTP_HEADER_EXTENSION_FOR_PDU_SET_MARKING: RtpHeaderExtensionType
RTP_PAYLOAD_FORMAT_SPARE_0: RtpPayloadFormat
RTP_PAYLOAD_FORMAT_H264_AVC: RtpPayloadFormat
RTP_PAYLOAD_FORMAT_H265_HEVC: RtpPayloadFormat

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
    additional_context_parameters_type: _nas_5gsm_common_pb2.IphcAdditionalContextParametersType
    additional_context_parameters_container: bytes
    def __init__(self, rohc_profile_0x0002_udp_ip: _Optional[bool] = ..., rohc_profile_0x0003_esp_ip: _Optional[bool] = ..., rohc_profile_0x0004_ip: _Optional[bool] = ..., rohc_profile_0x0006_tcp_ip: _Optional[bool] = ..., rohc_profile_0x0102_udp_ip: _Optional[bool] = ..., rohc_profile_0x0103_esp_ip: _Optional[bool] = ..., rohc_profile_0x0104_ip: _Optional[bool] = ..., max_cid: _Optional[int] = ..., additional_context_parameters_type: _Optional[_Union[_nas_5gsm_common_pb2.IphcAdditionalContextParametersType, str]] = ..., additional_context_parameters_container: _Optional[bytes] = ...) -> None: ...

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
    __slots__ = ("qos_rule_identifier", "length_of_qos_rule", "rule_operation_code", "dqr", "number_of_packet_filters", "packet_filter_identifiers", "packet_filters", "qos_rule_precedence", "segregation", "qos_flow_identifier", "qfi_spare_bit")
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
    QFI_SPARE_BIT_FIELD_NUMBER: _ClassVar[int]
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
    qfi_spare_bit: int
    def __init__(self, qos_rule_identifier: _Optional[int] = ..., length_of_qos_rule: _Optional[int] = ..., rule_operation_code: _Optional[_Union[_nas_5gsm_common_pb2.QosRuleOperationCode, str]] = ..., dqr: _Optional[bool] = ..., number_of_packet_filters: _Optional[int] = ..., packet_filter_identifiers: _Optional[_Union[PacketFilterIdentifiers, _Mapping[_Any, _Any]]] = ..., packet_filters: _Optional[_Union[PacketFilterList, _Mapping[_Any, _Any]]] = ..., qos_rule_precedence: _Optional[int] = ..., segregation: _Optional[bool] = ..., qos_flow_identifier: _Optional[int] = ..., qfi_spare_bit: _Optional[int] = ...) -> None: ...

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
    unit: _nas_5gsm_common_pb2.BitRateUnitValue
    value: int
    def __init__(self, unit: _Optional[_Union[_nas_5gsm_common_pb2.BitRateUnitValue, str]] = ..., value: _Optional[int] = ...) -> None: ...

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
    __slots__ = ("pdu_session_type_value", "si6lla", "pdu_address_ipv4", "pdu_address_ipv6", "pdu_address_ipv4v6", "smf_ipv6_link_local_address")
    PDU_SESSION_TYPE_VALUE_FIELD_NUMBER: _ClassVar[int]
    SI6LLA_FIELD_NUMBER: _ClassVar[int]
    PDU_ADDRESS_IPV4_FIELD_NUMBER: _ClassVar[int]
    PDU_ADDRESS_IPV6_FIELD_NUMBER: _ClassVar[int]
    PDU_ADDRESS_IPV4V6_FIELD_NUMBER: _ClassVar[int]
    SMF_IPV6_LINK_LOCAL_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    pdu_session_type_value: PduAddressSessionType
    si6lla: bool
    pdu_address_ipv4: PduAddressIpv4Information
    pdu_address_ipv6: PduAddressIpv6Information
    pdu_address_ipv4v6: PduAddressIpv4v6Information
    smf_ipv6_link_local_address: bytes
    def __init__(self, pdu_session_type_value: _Optional[_Union[PduAddressSessionType, str]] = ..., si6lla: _Optional[bool] = ..., pdu_address_ipv4: _Optional[_Union[PduAddressIpv4Information, _Mapping[_Any, _Any]]] = ..., pdu_address_ipv6: _Optional[_Union[PduAddressIpv6Information, _Mapping[_Any, _Any]]] = ..., pdu_address_ipv4v6: _Optional[_Union[PduAddressIpv4v6Information, _Mapping[_Any, _Any]]] = ..., smf_ipv6_link_local_address: _Optional[bytes] = ...) -> None: ...

class PduAddressIpv4Information(_message.Message):
    __slots__ = ("ipv4_address",)
    IPV4_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    ipv4_address: bytes
    def __init__(self, ipv4_address: _Optional[bytes] = ...) -> None: ...

class PduAddressIpv6Information(_message.Message):
    __slots__ = ("interface_identifier",)
    INTERFACE_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    interface_identifier: bytes
    def __init__(self, interface_identifier: _Optional[bytes] = ...) -> None: ...

class PduAddressIpv4v6Information(_message.Message):
    __slots__ = ("interface_identifier", "ipv4_address")
    INTERFACE_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    IPV4_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    interface_identifier: bytes
    ipv4_address: bytes
    def __init__(self, interface_identifier: _Optional[bytes] = ..., ipv4_address: _Optional[bytes] = ...) -> None: ...

class PduSessionType(_message.Message):
    __slots__ = ("pdu_session_type_value",)
    PDU_SESSION_TYPE_VALUE_FIELD_NUMBER: _ClassVar[int]
    pdu_session_type_value: _nas_5gsm_common_pb2.PduSessionTypeValue
    def __init__(self, pdu_session_type_value: _Optional[_Union[_nas_5gsm_common_pb2.PduSessionTypeValue, str]] = ...) -> None: ...

class SessionAmbr(_message.Message):
    __slots__ = ("unit_for_session_ambr_for_downlink", "session_ambr_for_downlink", "unit_for_session_ambr_for_uplink", "session_ambr_for_uplink")
    UNIT_FOR_SESSION_AMBR_FOR_DOWNLINK_FIELD_NUMBER: _ClassVar[int]
    SESSION_AMBR_FOR_DOWNLINK_FIELD_NUMBER: _ClassVar[int]
    UNIT_FOR_SESSION_AMBR_FOR_UPLINK_FIELD_NUMBER: _ClassVar[int]
    SESSION_AMBR_FOR_UPLINK_FIELD_NUMBER: _ClassVar[int]
    unit_for_session_ambr_for_downlink: _nas_5gsm_common_pb2.BitRateUnitValue
    session_ambr_for_downlink: int
    unit_for_session_ambr_for_uplink: _nas_5gsm_common_pb2.BitRateUnitValue
    session_ambr_for_uplink: int
    def __init__(self, unit_for_session_ambr_for_downlink: _Optional[_Union[_nas_5gsm_common_pb2.BitRateUnitValue, str]] = ..., session_ambr_for_downlink: _Optional[int] = ..., unit_for_session_ambr_for_uplink: _Optional[_Union[_nas_5gsm_common_pb2.BitRateUnitValue, str]] = ..., session_ambr_for_uplink: _Optional[int] = ...) -> None: ...

class SmPduDnRequestContainer(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class SscMode(_message.Message):
    __slots__ = ("ssc_mode_value",)
    SSC_MODE_VALUE_FIELD_NUMBER: _ClassVar[int]
    ssc_mode_value: _nas_5gsm_common_pb2.SscModeValue
    def __init__(self, ssc_mode_value: _Optional[_Union[_nas_5gsm_common_pb2.SscModeValue, str]] = ...) -> None: ...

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
    __slots__ = ("number_of_remote_ue_contexts", "remote_ue_contexts")
    NUMBER_OF_REMOTE_UE_CONTEXTS_FIELD_NUMBER: _ClassVar[int]
    REMOTE_UE_CONTEXTS_FIELD_NUMBER: _ClassVar[int]
    number_of_remote_ue_contexts: int
    remote_ue_contexts: _containers.RepeatedCompositeFieldContainer[RemoteUeContext]
    def __init__(self, number_of_remote_ue_contexts: _Optional[int] = ..., remote_ue_contexts: _Optional[_Iterable[_Union[RemoteUeContext, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class RemoteUeContext(_message.Message):
    __slots__ = ("length_of_remote_ue_context", "remote_ue_id_format", "remote_ue_id_type", "length_of_remote_ue_id", "remote_ue_id", "protocol_and_address_information", "hplmn_id")
    LENGTH_OF_REMOTE_UE_CONTEXT_FIELD_NUMBER: _ClassVar[int]
    REMOTE_UE_ID_FORMAT_FIELD_NUMBER: _ClassVar[int]
    REMOTE_UE_ID_TYPE_FIELD_NUMBER: _ClassVar[int]
    LENGTH_OF_REMOTE_UE_ID_FIELD_NUMBER: _ClassVar[int]
    REMOTE_UE_ID_FIELD_NUMBER: _ClassVar[int]
    PROTOCOL_AND_ADDRESS_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    HPLMN_ID_FIELD_NUMBER: _ClassVar[int]
    length_of_remote_ue_context: int
    remote_ue_id_format: RemoteUeIdFormat
    remote_ue_id_type: RemoteUeIdType
    length_of_remote_ue_id: int
    remote_ue_id: RemoteUeId
    protocol_and_address_information: RemoteUeProtocolAndAddressInformation
    hplmn_id: bytes
    def __init__(self, length_of_remote_ue_context: _Optional[int] = ..., remote_ue_id_format: _Optional[_Union[RemoteUeIdFormat, str]] = ..., remote_ue_id_type: _Optional[_Union[RemoteUeIdType, str]] = ..., length_of_remote_ue_id: _Optional[int] = ..., remote_ue_id: _Optional[_Union[RemoteUeId, _Mapping[_Any, _Any]]] = ..., protocol_and_address_information: _Optional[_Union[RemoteUeProtocolAndAddressInformation, _Mapping[_Any, _Any]]] = ..., hplmn_id: _Optional[bytes] = ...) -> None: ...

class RemoteUeId(_message.Message):
    __slots__ = ("nai", "pruk_id_64bit", "mobile_identity")
    NAI_FIELD_NUMBER: _ClassVar[int]
    PRUK_ID_64BIT_FIELD_NUMBER: _ClassVar[int]
    MOBILE_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    nai: RemoteUeIdNai
    pruk_id_64bit: RemoteUeId64BitString
    mobile_identity: RemoteUeIdMobileIdentity
    def __init__(self, nai: _Optional[_Union[RemoteUeIdNai, _Mapping[_Any, _Any]]] = ..., pruk_id_64bit: _Optional[_Union[RemoteUeId64BitString, _Mapping[_Any, _Any]]] = ..., mobile_identity: _Optional[_Union[RemoteUeIdMobileIdentity, _Mapping[_Any, _Any]]] = ...) -> None: ...

class RemoteUeIdNai(_message.Message):
    __slots__ = ("nai",)
    NAI_FIELD_NUMBER: _ClassVar[int]
    nai: bytes
    def __init__(self, nai: _Optional[bytes] = ...) -> None: ...

class RemoteUeId64BitString(_message.Message):
    __slots__ = ("pruk_id_64bit",)
    PRUK_ID_64BIT_FIELD_NUMBER: _ClassVar[int]
    pruk_id_64bit: bytes
    def __init__(self, pruk_id_64bit: _Optional[bytes] = ...) -> None: ...

class RemoteUeIdMobileIdentity(_message.Message):
    __slots__ = ("mobile_identity",)
    MOBILE_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    mobile_identity: bytes
    def __init__(self, mobile_identity: _Optional[bytes] = ...) -> None: ...

class RemoteUeProtocolAndAddressInformation(_message.Message):
    __slots__ = ("udp_port_range_for_ipv4_indicator", "tcp_port_range_for_ipv4_indicator", "protocol_used", "ipv4_address_information", "ipv4_udp_port_range_information", "ipv4_tcp_port_range_information", "ipv4_udp_tcp_port_range_information", "ipv6_address_information", "ethernet_address_information")
    UDP_PORT_RANGE_FOR_IPV4_INDICATOR_FIELD_NUMBER: _ClassVar[int]
    TCP_PORT_RANGE_FOR_IPV4_INDICATOR_FIELD_NUMBER: _ClassVar[int]
    PROTOCOL_USED_FIELD_NUMBER: _ClassVar[int]
    IPV4_ADDRESS_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    IPV4_UDP_PORT_RANGE_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    IPV4_TCP_PORT_RANGE_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    IPV4_UDP_TCP_PORT_RANGE_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    IPV6_ADDRESS_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    ETHERNET_ADDRESS_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    udp_port_range_for_ipv4_indicator: bool
    tcp_port_range_for_ipv4_indicator: bool
    protocol_used: RemoteUeProtocol
    ipv4_address_information: RemoteUeIpv4AddressInformation
    ipv4_udp_port_range_information: RemoteUeIpv4UdpPortRangeInformation
    ipv4_tcp_port_range_information: RemoteUeIpv4TcpPortRangeInformation
    ipv4_udp_tcp_port_range_information: RemoteUeIpv4UdpTcpPortRangeInformation
    ipv6_address_information: RemoteUeIpv6AddressInformation
    ethernet_address_information: RemoteUeEthernetAddressInformation
    def __init__(self, udp_port_range_for_ipv4_indicator: _Optional[bool] = ..., tcp_port_range_for_ipv4_indicator: _Optional[bool] = ..., protocol_used: _Optional[_Union[RemoteUeProtocol, str]] = ..., ipv4_address_information: _Optional[_Union[RemoteUeIpv4AddressInformation, _Mapping[_Any, _Any]]] = ..., ipv4_udp_port_range_information: _Optional[_Union[RemoteUeIpv4UdpPortRangeInformation, _Mapping[_Any, _Any]]] = ..., ipv4_tcp_port_range_information: _Optional[_Union[RemoteUeIpv4TcpPortRangeInformation, _Mapping[_Any, _Any]]] = ..., ipv4_udp_tcp_port_range_information: _Optional[_Union[RemoteUeIpv4UdpTcpPortRangeInformation, _Mapping[_Any, _Any]]] = ..., ipv6_address_information: _Optional[_Union[RemoteUeIpv6AddressInformation, _Mapping[_Any, _Any]]] = ..., ethernet_address_information: _Optional[_Union[RemoteUeEthernetAddressInformation, _Mapping[_Any, _Any]]] = ...) -> None: ...

class RemoteUeIpv4AddressInformation(_message.Message):
    __slots__ = ("ipv4_address",)
    IPV4_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    ipv4_address: bytes
    def __init__(self, ipv4_address: _Optional[bytes] = ...) -> None: ...

class RemoteUeIpv4UdpPortRangeInformation(_message.Message):
    __slots__ = ("ipv4_address", "udp_port_range")
    IPV4_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    UDP_PORT_RANGE_FIELD_NUMBER: _ClassVar[int]
    ipv4_address: bytes
    udp_port_range: RemoteUePortRange
    def __init__(self, ipv4_address: _Optional[bytes] = ..., udp_port_range: _Optional[_Union[RemoteUePortRange, _Mapping[_Any, _Any]]] = ...) -> None: ...

class RemoteUeIpv4TcpPortRangeInformation(_message.Message):
    __slots__ = ("ipv4_address", "tcp_port_range")
    IPV4_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    TCP_PORT_RANGE_FIELD_NUMBER: _ClassVar[int]
    ipv4_address: bytes
    tcp_port_range: RemoteUePortRange
    def __init__(self, ipv4_address: _Optional[bytes] = ..., tcp_port_range: _Optional[_Union[RemoteUePortRange, _Mapping[_Any, _Any]]] = ...) -> None: ...

class RemoteUeIpv4UdpTcpPortRangeInformation(_message.Message):
    __slots__ = ("ipv4_address", "udp_port_range", "tcp_port_range")
    IPV4_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    UDP_PORT_RANGE_FIELD_NUMBER: _ClassVar[int]
    TCP_PORT_RANGE_FIELD_NUMBER: _ClassVar[int]
    ipv4_address: bytes
    udp_port_range: RemoteUePortRange
    tcp_port_range: RemoteUePortRange
    def __init__(self, ipv4_address: _Optional[bytes] = ..., udp_port_range: _Optional[_Union[RemoteUePortRange, _Mapping[_Any, _Any]]] = ..., tcp_port_range: _Optional[_Union[RemoteUePortRange, _Mapping[_Any, _Any]]] = ...) -> None: ...

class RemoteUeIpv6AddressInformation(_message.Message):
    __slots__ = ("ipv6_prefix",)
    IPV6_PREFIX_FIELD_NUMBER: _ClassVar[int]
    ipv6_prefix: bytes
    def __init__(self, ipv6_prefix: _Optional[bytes] = ...) -> None: ...

class RemoteUeEthernetAddressInformation(_message.Message):
    __slots__ = ("mac_address",)
    MAC_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    mac_address: bytes
    def __init__(self, mac_address: _Optional[bytes] = ...) -> None: ...

class RemoteUePortRange(_message.Message):
    __slots__ = ("lowest_port", "highest_port")
    LOWEST_PORT_FIELD_NUMBER: _ClassVar[int]
    HIGHEST_PORT_FIELD_NUMBER: _ClassVar[int]
    lowest_port: int
    highest_port: int
    def __init__(self, lowest_port: _Optional[int] = ..., highest_port: _Optional[int] = ...) -> None: ...

class ReceivedMbsContainer(_message.Message):
    __slots__ = ("received_mbs_information",)
    RECEIVED_MBS_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    received_mbs_information: _containers.RepeatedCompositeFieldContainer[ReceivedMbsInformation]
    def __init__(self, received_mbs_information: _Optional[_Iterable[_Union[ReceivedMbsInformation, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class ReceivedMbsInformation(_message.Message):
    __slots__ = ("rejection_cause", "mbs_service_area_indication", "mbs_decision", "ip_address_type", "mbs_security_container_indication", "mbs_timer_indication", "ip_address_existence", "tmgi", "source_ipv4_address", "source_ipv6_address", "destination_ipv4_address", "destination_ipv6_address", "mbs_tai_list", "nr_cgi_list", "mbs_start_time", "mbs_backoff_timer", "mbs_security_container")
    REJECTION_CAUSE_FIELD_NUMBER: _ClassVar[int]
    MBS_SERVICE_AREA_INDICATION_FIELD_NUMBER: _ClassVar[int]
    MBS_DECISION_FIELD_NUMBER: _ClassVar[int]
    IP_ADDRESS_TYPE_FIELD_NUMBER: _ClassVar[int]
    MBS_SECURITY_CONTAINER_INDICATION_FIELD_NUMBER: _ClassVar[int]
    MBS_TIMER_INDICATION_FIELD_NUMBER: _ClassVar[int]
    IP_ADDRESS_EXISTENCE_FIELD_NUMBER: _ClassVar[int]
    TMGI_FIELD_NUMBER: _ClassVar[int]
    SOURCE_IPV4_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    SOURCE_IPV6_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    DESTINATION_IPV4_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    DESTINATION_IPV6_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    MBS_TAI_LIST_FIELD_NUMBER: _ClassVar[int]
    NR_CGI_LIST_FIELD_NUMBER: _ClassVar[int]
    MBS_START_TIME_FIELD_NUMBER: _ClassVar[int]
    MBS_BACKOFF_TIMER_FIELD_NUMBER: _ClassVar[int]
    MBS_SECURITY_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    rejection_cause: MbsRejectionCause
    mbs_service_area_indication: MbsServiceAreaIndication
    mbs_decision: MbsDecision
    ip_address_type: MbsIpAddressType
    mbs_security_container_indication: bool
    mbs_timer_indication: MbsTimerIndication
    ip_address_existence: bool
    tmgi: Tmgi
    source_ipv4_address: bytes
    source_ipv6_address: bytes
    destination_ipv4_address: bytes
    destination_ipv6_address: bytes
    mbs_tai_list: MbsTaiList
    nr_cgi_list: NrCgiList
    mbs_start_time: bytes
    mbs_backoff_timer: bytes
    mbs_security_container: MbsSecurityContainer
    def __init__(self, rejection_cause: _Optional[_Union[MbsRejectionCause, str]] = ..., mbs_service_area_indication: _Optional[_Union[MbsServiceAreaIndication, str]] = ..., mbs_decision: _Optional[_Union[MbsDecision, str]] = ..., ip_address_type: _Optional[_Union[MbsIpAddressType, str]] = ..., mbs_security_container_indication: _Optional[bool] = ..., mbs_timer_indication: _Optional[_Union[MbsTimerIndication, str]] = ..., ip_address_existence: _Optional[bool] = ..., tmgi: _Optional[_Union[Tmgi, _Mapping[_Any, _Any]]] = ..., source_ipv4_address: _Optional[bytes] = ..., source_ipv6_address: _Optional[bytes] = ..., destination_ipv4_address: _Optional[bytes] = ..., destination_ipv6_address: _Optional[bytes] = ..., mbs_tai_list: _Optional[_Union[MbsTaiList, _Mapping[_Any, _Any]]] = ..., nr_cgi_list: _Optional[_Union[NrCgiList, _Mapping[_Any, _Any]]] = ..., mbs_start_time: _Optional[bytes] = ..., mbs_backoff_timer: _Optional[bytes] = ..., mbs_security_container: _Optional[_Union[MbsSecurityContainer, _Mapping[_Any, _Any]]] = ...) -> None: ...

class MbsTaiList(_message.Message):
    __slots__ = ("length_of_mbs_tai_list_contents", "tai_list_contents")
    LENGTH_OF_MBS_TAI_LIST_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    TAI_LIST_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    length_of_mbs_tai_list_contents: int
    tai_list_contents: bytes
    def __init__(self, length_of_mbs_tai_list_contents: _Optional[int] = ..., tai_list_contents: _Optional[bytes] = ...) -> None: ...

class NrCgiList(_message.Message):
    __slots__ = ("length_of_nr_cgi_list_contents", "nr_cgis")
    LENGTH_OF_NR_CGI_LIST_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    NR_CGIS_FIELD_NUMBER: _ClassVar[int]
    length_of_nr_cgi_list_contents: int
    nr_cgis: _containers.RepeatedCompositeFieldContainer[NrCgi]
    def __init__(self, length_of_nr_cgi_list_contents: _Optional[int] = ..., nr_cgis: _Optional[_Iterable[_Union[NrCgi, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class NrCgi(_message.Message):
    __slots__ = ("nr_cell_id", "mcc_mnc")
    NR_CELL_ID_FIELD_NUMBER: _ClassVar[int]
    MCC_MNC_FIELD_NUMBER: _ClassVar[int]
    nr_cell_id: int
    mcc_mnc: bytes
    def __init__(self, nr_cell_id: _Optional[int] = ..., mcc_mnc: _Optional[bytes] = ...) -> None: ...

class MbsSecurityContainer(_message.Message):
    __slots__ = ("number_of_mbs_security_keys_sets", "mbs_security_keys_sets")
    NUMBER_OF_MBS_SECURITY_KEYS_SETS_FIELD_NUMBER: _ClassVar[int]
    MBS_SECURITY_KEYS_SETS_FIELD_NUMBER: _ClassVar[int]
    number_of_mbs_security_keys_sets: int
    mbs_security_keys_sets: _containers.RepeatedCompositeFieldContainer[MbsSecurityKeysSet]
    def __init__(self, number_of_mbs_security_keys_sets: _Optional[int] = ..., mbs_security_keys_sets: _Optional[_Iterable[_Union[MbsSecurityKeysSet, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class MbsSecurityKeysSet(_message.Message):
    __slots__ = ("mtk_indication", "key_domain_id", "msk_id", "msk", "mtk_id", "encrypted_mtk")
    MTK_INDICATION_FIELD_NUMBER: _ClassVar[int]
    KEY_DOMAIN_ID_FIELD_NUMBER: _ClassVar[int]
    MSK_ID_FIELD_NUMBER: _ClassVar[int]
    MSK_FIELD_NUMBER: _ClassVar[int]
    MTK_ID_FIELD_NUMBER: _ClassVar[int]
    ENCRYPTED_MTK_FIELD_NUMBER: _ClassVar[int]
    mtk_indication: bool
    key_domain_id: bytes
    msk_id: bytes
    msk: bytes
    mtk_id: bytes
    encrypted_mtk: bytes
    def __init__(self, mtk_indication: _Optional[bool] = ..., key_domain_id: _Optional[bytes] = ..., msk_id: _Optional[bytes] = ..., msk: _Optional[bytes] = ..., mtk_id: _Optional[bytes] = ..., encrypted_mtk: _Optional[bytes] = ...) -> None: ...

class PduSessionPairId(_message.Message):
    __slots__ = ("pdu_session_pair_id",)
    PDU_SESSION_PAIR_ID_FIELD_NUMBER: _ClassVar[int]
    pdu_session_pair_id: int
    def __init__(self, pdu_session_pair_id: _Optional[int] = ...) -> None: ...

class Rsn(_message.Message):
    __slots__ = ("rsn",)
    RSN_FIELD_NUMBER: _ClassVar[int]
    rsn: _nas_5gsm_common_pb2.RsnValue
    def __init__(self, rsn: _Optional[_Union[_nas_5gsm_common_pb2.RsnValue, str]] = ...) -> None: ...

class EcsAddress(_message.Message):
    __slots__ = ("type_of_ecs_address", "type_of_spatial_validity_condition", "ipv4_address", "ipv6_address", "fqdn_address", "unspecified_address_information", "geographical_validity_contents", "tracking_area_validity_contents", "country_wide_validity_contents", "information_indicators", "ecs_authentication_methods", "ecs_supported_plmns_information_list")
    TYPE_OF_ECS_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    TYPE_OF_SPATIAL_VALIDITY_CONDITION_FIELD_NUMBER: _ClassVar[int]
    IPV4_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    IPV6_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    FQDN_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    UNSPECIFIED_ADDRESS_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    GEOGRAPHICAL_VALIDITY_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    TRACKING_AREA_VALIDITY_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    COUNTRY_WIDE_VALIDITY_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    INFORMATION_INDICATORS_FIELD_NUMBER: _ClassVar[int]
    ECS_AUTHENTICATION_METHODS_FIELD_NUMBER: _ClassVar[int]
    ECS_SUPPORTED_PLMNS_INFORMATION_LIST_FIELD_NUMBER: _ClassVar[int]
    type_of_ecs_address: EcsAddressType
    type_of_spatial_validity_condition: EcsSpatialValidityConditionType
    ipv4_address: EcsIpv4Address
    ipv6_address: EcsIpv6Address
    fqdn_address: EcsFqdnAddress
    unspecified_address_information: EcsUnspecifiedAddressInformation
    geographical_validity_contents: EcsGeographicalValidityContents
    tracking_area_validity_contents: EcsTrackingAreaValidityContents
    country_wide_validity_contents: EcsCountryWideValidityContents
    information_indicators: EcsInformationIndicators
    ecs_authentication_methods: EcsAuthenticationMethods
    ecs_supported_plmns_information_list: EcsSupportedPlmnsInformationList
    def __init__(self, type_of_ecs_address: _Optional[_Union[EcsAddressType, str]] = ..., type_of_spatial_validity_condition: _Optional[_Union[EcsSpatialValidityConditionType, str]] = ..., ipv4_address: _Optional[_Union[EcsIpv4Address, _Mapping[_Any, _Any]]] = ..., ipv6_address: _Optional[_Union[EcsIpv6Address, _Mapping[_Any, _Any]]] = ..., fqdn_address: _Optional[_Union[EcsFqdnAddress, _Mapping[_Any, _Any]]] = ..., unspecified_address_information: _Optional[_Union[EcsUnspecifiedAddressInformation, _Mapping[_Any, _Any]]] = ..., geographical_validity_contents: _Optional[_Union[EcsGeographicalValidityContents, _Mapping[_Any, _Any]]] = ..., tracking_area_validity_contents: _Optional[_Union[EcsTrackingAreaValidityContents, _Mapping[_Any, _Any]]] = ..., country_wide_validity_contents: _Optional[_Union[EcsCountryWideValidityContents, _Mapping[_Any, _Any]]] = ..., information_indicators: _Optional[_Union[EcsInformationIndicators, _Mapping[_Any, _Any]]] = ..., ecs_authentication_methods: _Optional[_Union[EcsAuthenticationMethods, _Mapping[_Any, _Any]]] = ..., ecs_supported_plmns_information_list: _Optional[_Union[EcsSupportedPlmnsInformationList, _Mapping[_Any, _Any]]] = ...) -> None: ...

class EcsIpv4Address(_message.Message):
    __slots__ = ("ipv4_address",)
    IPV4_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    ipv4_address: bytes
    def __init__(self, ipv4_address: _Optional[bytes] = ...) -> None: ...

class EcsIpv6Address(_message.Message):
    __slots__ = ("ipv6_address",)
    IPV6_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    ipv6_address: bytes
    def __init__(self, ipv6_address: _Optional[bytes] = ...) -> None: ...

class EcsFqdnAddress(_message.Message):
    __slots__ = ("length_of_fqdn_value", "fqdn_value")
    LENGTH_OF_FQDN_VALUE_FIELD_NUMBER: _ClassVar[int]
    FQDN_VALUE_FIELD_NUMBER: _ClassVar[int]
    length_of_fqdn_value: int
    fqdn_value: bytes
    def __init__(self, length_of_fqdn_value: _Optional[int] = ..., fqdn_value: _Optional[bytes] = ...) -> None: ...

class EcsUnspecifiedAddressInformation(_message.Message):
    __slots__ = ("upper_layer_information",)
    UPPER_LAYER_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    upper_layer_information: bytes
    def __init__(self, upper_layer_information: _Optional[bytes] = ...) -> None: ...

class EcsGeographicalValidityContents(_message.Message):
    __slots__ = ("length_of_spatial_validity_condition_contents", "geographical_service_area")
    LENGTH_OF_SPATIAL_VALIDITY_CONDITION_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    GEOGRAPHICAL_SERVICE_AREA_FIELD_NUMBER: _ClassVar[int]
    length_of_spatial_validity_condition_contents: int
    geographical_service_area: bytes
    def __init__(self, length_of_spatial_validity_condition_contents: _Optional[int] = ..., geographical_service_area: _Optional[bytes] = ...) -> None: ...

class EcsTrackingAreaValidityContents(_message.Message):
    __slots__ = ("length_of_spatial_validity_condition_contents", "tracking_areas")
    LENGTH_OF_SPATIAL_VALIDITY_CONDITION_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    TRACKING_AREAS_FIELD_NUMBER: _ClassVar[int]
    length_of_spatial_validity_condition_contents: int
    tracking_areas: _containers.RepeatedCompositeFieldContainer[EcsTai]
    def __init__(self, length_of_spatial_validity_condition_contents: _Optional[int] = ..., tracking_areas: _Optional[_Iterable[_Union[EcsTai, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class EcsCountryWideValidityContents(_message.Message):
    __slots__ = ("length_of_spatial_validity_condition_contents", "mccs")
    LENGTH_OF_SPATIAL_VALIDITY_CONDITION_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    MCCS_FIELD_NUMBER: _ClassVar[int]
    length_of_spatial_validity_condition_contents: int
    mccs: _containers.RepeatedCompositeFieldContainer[EcsMcc]
    def __init__(self, length_of_spatial_validity_condition_contents: _Optional[int] = ..., mccs: _Optional[_Iterable[_Union[EcsMcc, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class EcsTai(_message.Message):
    __slots__ = ("plmn", "tac")
    PLMN_FIELD_NUMBER: _ClassVar[int]
    TAC_FIELD_NUMBER: _ClassVar[int]
    plmn: bytes
    tac: int
    def __init__(self, plmn: _Optional[bytes] = ..., tac: _Optional[int] = ...) -> None: ...

class EcsMcc(_message.Message):
    __slots__ = ("mcc_digit_1", "mcc_digit_2", "mcc_digit_3")
    MCC_DIGIT_1_FIELD_NUMBER: _ClassVar[int]
    MCC_DIGIT_2_FIELD_NUMBER: _ClassVar[int]
    MCC_DIGIT_3_FIELD_NUMBER: _ClassVar[int]
    mcc_digit_1: int
    mcc_digit_2: int
    mcc_digit_3: int
    def __init__(self, mcc_digit_1: _Optional[int] = ..., mcc_digit_2: _Optional[int] = ..., mcc_digit_3: _Optional[int] = ...) -> None: ...

class EcsInformationIndicators(_message.Message):
    __slots__ = ("ecs_authentication_methods_indicator", "ecs_supported_plmns_information_list_indicator")
    ECS_AUTHENTICATION_METHODS_INDICATOR_FIELD_NUMBER: _ClassVar[int]
    ECS_SUPPORTED_PLMNS_INFORMATION_LIST_INDICATOR_FIELD_NUMBER: _ClassVar[int]
    ecs_authentication_methods_indicator: bool
    ecs_supported_plmns_information_list_indicator: bool
    def __init__(self, ecs_authentication_methods_indicator: _Optional[bool] = ..., ecs_supported_plmns_information_list_indicator: _Optional[bool] = ...) -> None: ...

class EcsAuthenticationMethods(_message.Message):
    __slots__ = ("tls_client_server_certificate_indicator", "tls_with_akma_indicator", "tls_with_gba_indicator")
    TLS_CLIENT_SERVER_CERTIFICATE_INDICATOR_FIELD_NUMBER: _ClassVar[int]
    TLS_WITH_AKMA_INDICATOR_FIELD_NUMBER: _ClassVar[int]
    TLS_WITH_GBA_INDICATOR_FIELD_NUMBER: _ClassVar[int]
    tls_client_server_certificate_indicator: bool
    tls_with_akma_indicator: bool
    tls_with_gba_indicator: bool
    def __init__(self, tls_client_server_certificate_indicator: _Optional[bool] = ..., tls_with_akma_indicator: _Optional[bool] = ..., tls_with_gba_indicator: _Optional[bool] = ...) -> None: ...

class EcsSupportedPlmnsInformationList(_message.Message):
    __slots__ = ("length_of_ecs_supported_plmns_information_list_contents", "supported_plmn_information")
    LENGTH_OF_ECS_SUPPORTED_PLMNS_INFORMATION_LIST_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    SUPPORTED_PLMN_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    length_of_ecs_supported_plmns_information_list_contents: int
    supported_plmn_information: _containers.RepeatedCompositeFieldContainer[EcsSupportedPlmnInformation]
    def __init__(self, length_of_ecs_supported_plmns_information_list_contents: _Optional[int] = ..., supported_plmn_information: _Optional[_Iterable[_Union[EcsSupportedPlmnInformation, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class EcsSupportedPlmnInformation(_message.Message):
    __slots__ = ("length_of_supported_plmn_information_contents", "plmn_identity", "ecsp_information")
    LENGTH_OF_SUPPORTED_PLMN_INFORMATION_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    PLMN_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    ECSP_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    length_of_supported_plmn_information_contents: int
    plmn_identity: bytes
    ecsp_information: _containers.RepeatedCompositeFieldContainer[EcsEcspInformation]
    def __init__(self, length_of_supported_plmn_information_contents: _Optional[int] = ..., plmn_identity: _Optional[bytes] = ..., ecsp_information: _Optional[_Iterable[_Union[EcsEcspInformation, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class EcsEcspInformation(_message.Message):
    __slots__ = ("length_of_ecsp_identifier_contents", "ecsp_identifier")
    LENGTH_OF_ECSP_IDENTIFIER_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    ECSP_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    length_of_ecsp_identifier_contents: int
    ecsp_identifier: bytes
    def __init__(self, length_of_ecsp_identifier_contents: _Optional[int] = ..., ecsp_identifier: _Optional[bytes] = ...) -> None: ...

class N3qai(_message.Message):
    __slots__ = ("n3qai_entries",)
    N3QAI_ENTRIES_FIELD_NUMBER: _ClassVar[int]
    n3qai_entries: _containers.RepeatedCompositeFieldContainer[N3qaiEntry]
    def __init__(self, n3qai_entries: _Optional[_Iterable[_Union[N3qaiEntry, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class N3qaiEntry(_message.Message):
    __slots__ = ("number_of_qfis", "qfis", "number_of_n3qai_parameters", "parameters")
    NUMBER_OF_QFIS_FIELD_NUMBER: _ClassVar[int]
    QFIS_FIELD_NUMBER: _ClassVar[int]
    NUMBER_OF_N3QAI_PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    number_of_qfis: int
    qfis: _containers.RepeatedCompositeFieldContainer[N3qaiQosFlowIdentifier]
    number_of_n3qai_parameters: int
    parameters: _containers.RepeatedCompositeFieldContainer[N3qaiParameter]
    def __init__(self, number_of_qfis: _Optional[int] = ..., qfis: _Optional[_Iterable[_Union[N3qaiQosFlowIdentifier, _Mapping[_Any, _Any]]]] = ..., number_of_n3qai_parameters: _Optional[int] = ..., parameters: _Optional[_Iterable[_Union[N3qaiParameter, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class N3qaiQosFlowIdentifier(_message.Message):
    __slots__ = ("qos_flow_identifier",)
    QOS_FLOW_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    qos_flow_identifier: int
    def __init__(self, qos_flow_identifier: _Optional[int] = ...) -> None: ...

class N3qaiParameter(_message.Message):
    __slots__ = ("identifier", "length_of_parameter_contents", "five_qi", "gfbr_uplink", "gfbr_downlink", "mfbr_uplink", "mfbr_downlink", "averaging_window", "resource_type", "priority_level", "packet_delay_budget", "packet_error_rate", "maximum_data_burst_volume", "maximum_packet_loss_rate_downlink", "maximum_packet_loss_rate_uplink", "arp", "periodicity", "unknown_parameter")
    IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    LENGTH_OF_PARAMETER_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    FIVE_QI_FIELD_NUMBER: _ClassVar[int]
    GFBR_UPLINK_FIELD_NUMBER: _ClassVar[int]
    GFBR_DOWNLINK_FIELD_NUMBER: _ClassVar[int]
    MFBR_UPLINK_FIELD_NUMBER: _ClassVar[int]
    MFBR_DOWNLINK_FIELD_NUMBER: _ClassVar[int]
    AVERAGING_WINDOW_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    PRIORITY_LEVEL_FIELD_NUMBER: _ClassVar[int]
    PACKET_DELAY_BUDGET_FIELD_NUMBER: _ClassVar[int]
    PACKET_ERROR_RATE_FIELD_NUMBER: _ClassVar[int]
    MAXIMUM_DATA_BURST_VOLUME_FIELD_NUMBER: _ClassVar[int]
    MAXIMUM_PACKET_LOSS_RATE_DOWNLINK_FIELD_NUMBER: _ClassVar[int]
    MAXIMUM_PACKET_LOSS_RATE_UPLINK_FIELD_NUMBER: _ClassVar[int]
    ARP_FIELD_NUMBER: _ClassVar[int]
    PERIODICITY_FIELD_NUMBER: _ClassVar[int]
    UNKNOWN_PARAMETER_FIELD_NUMBER: _ClassVar[int]
    identifier: N3qaiParameterIdentifier
    length_of_parameter_contents: int
    five_qi: FiveQi
    gfbr_uplink: QosFlowBitRate
    gfbr_downlink: QosFlowBitRate
    mfbr_uplink: QosFlowBitRate
    mfbr_downlink: QosFlowBitRate
    averaging_window: AveragingWindow
    resource_type: N3qaiDelegatedParameterContents
    priority_level: N3qaiDelegatedParameterContents
    packet_delay_budget: N3qaiDelegatedParameterContents
    packet_error_rate: N3qaiDelegatedParameterContents
    maximum_data_burst_volume: N3qaiDelegatedParameterContents
    maximum_packet_loss_rate_downlink: N3qaiDelegatedParameterContents
    maximum_packet_loss_rate_uplink: N3qaiDelegatedParameterContents
    arp: N3qaiArpParameter
    periodicity: N3qaiPeriodicityParameter
    unknown_parameter: UnknownN3qaiParameterContents
    def __init__(self, identifier: _Optional[_Union[N3qaiParameterIdentifier, str]] = ..., length_of_parameter_contents: _Optional[int] = ..., five_qi: _Optional[_Union[FiveQi, _Mapping[_Any, _Any]]] = ..., gfbr_uplink: _Optional[_Union[QosFlowBitRate, _Mapping[_Any, _Any]]] = ..., gfbr_downlink: _Optional[_Union[QosFlowBitRate, _Mapping[_Any, _Any]]] = ..., mfbr_uplink: _Optional[_Union[QosFlowBitRate, _Mapping[_Any, _Any]]] = ..., mfbr_downlink: _Optional[_Union[QosFlowBitRate, _Mapping[_Any, _Any]]] = ..., averaging_window: _Optional[_Union[AveragingWindow, _Mapping[_Any, _Any]]] = ..., resource_type: _Optional[_Union[N3qaiDelegatedParameterContents, _Mapping[_Any, _Any]]] = ..., priority_level: _Optional[_Union[N3qaiDelegatedParameterContents, _Mapping[_Any, _Any]]] = ..., packet_delay_budget: _Optional[_Union[N3qaiDelegatedParameterContents, _Mapping[_Any, _Any]]] = ..., packet_error_rate: _Optional[_Union[N3qaiDelegatedParameterContents, _Mapping[_Any, _Any]]] = ..., maximum_data_burst_volume: _Optional[_Union[N3qaiDelegatedParameterContents, _Mapping[_Any, _Any]]] = ..., maximum_packet_loss_rate_downlink: _Optional[_Union[N3qaiDelegatedParameterContents, _Mapping[_Any, _Any]]] = ..., maximum_packet_loss_rate_uplink: _Optional[_Union[N3qaiDelegatedParameterContents, _Mapping[_Any, _Any]]] = ..., arp: _Optional[_Union[N3qaiArpParameter, _Mapping[_Any, _Any]]] = ..., periodicity: _Optional[_Union[N3qaiPeriodicityParameter, _Mapping[_Any, _Any]]] = ..., unknown_parameter: _Optional[_Union[UnknownN3qaiParameterContents, _Mapping[_Any, _Any]]] = ...) -> None: ...

class N3qaiDelegatedParameterContents(_message.Message):
    __slots__ = ("parameter_contents",)
    PARAMETER_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    parameter_contents: bytes
    def __init__(self, parameter_contents: _Optional[bytes] = ...) -> None: ...

class N3qaiArpParameter(_message.Message):
    __slots__ = ("arp",)
    ARP_FIELD_NUMBER: _ClassVar[int]
    arp: int
    def __init__(self, arp: _Optional[int] = ...) -> None: ...

class N3qaiPeriodicityParameter(_message.Message):
    __slots__ = ("periodicity_value",)
    PERIODICITY_VALUE_FIELD_NUMBER: _ClassVar[int]
    periodicity_value: bytes
    def __init__(self, periodicity_value: _Optional[bytes] = ...) -> None: ...

class UnknownN3qaiParameterContents(_message.Message):
    __slots__ = ("parameter_contents",)
    PARAMETER_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    parameter_contents: bytes
    def __init__(self, parameter_contents: _Optional[bytes] = ...) -> None: ...

class ProtocolDescription(_message.Message):
    __slots__ = ("entries",)
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    entries: _containers.RepeatedCompositeFieldContainer[ProtocolDescriptionEntry]
    def __init__(self, entries: _Optional[_Iterable[_Union[ProtocolDescriptionEntry, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class ProtocolDescriptionEntry(_message.Message):
    __slots__ = ("length_of_protocol_description", "qos_rule_identifier", "flags", "rtp_header_extension_information", "rtp_payload_information_list")
    LENGTH_OF_PROTOCOL_DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    QOS_RULE_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    FLAGS_FIELD_NUMBER: _ClassVar[int]
    RTP_HEADER_EXTENSION_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    RTP_PAYLOAD_INFORMATION_LIST_FIELD_NUMBER: _ClassVar[int]
    length_of_protocol_description: int
    qos_rule_identifier: int
    flags: ProtocolDescriptionFlags
    rtp_header_extension_information: RtpHeaderExtensionInformation
    rtp_payload_information_list: RtpPayloadInformationList
    def __init__(self, length_of_protocol_description: _Optional[int] = ..., qos_rule_identifier: _Optional[int] = ..., flags: _Optional[_Union[ProtocolDescriptionFlags, _Mapping[_Any, _Any]]] = ..., rtp_header_extension_information: _Optional[_Union[RtpHeaderExtensionInformation, _Mapping[_Any, _Any]]] = ..., rtp_payload_information_list: _Optional[_Union[RtpPayloadInformationList, _Mapping[_Any, _Any]]] = ...) -> None: ...

class ProtocolDescriptionFlags(_message.Message):
    __slots__ = ("rtp_payload_information_list_presence_indicator", "rtp_header_extension_information_presence_indicator", "transport_protocol")
    RTP_PAYLOAD_INFORMATION_LIST_PRESENCE_INDICATOR_FIELD_NUMBER: _ClassVar[int]
    RTP_HEADER_EXTENSION_INFORMATION_PRESENCE_INDICATOR_FIELD_NUMBER: _ClassVar[int]
    TRANSPORT_PROTOCOL_FIELD_NUMBER: _ClassVar[int]
    rtp_payload_information_list_presence_indicator: bool
    rtp_header_extension_information_presence_indicator: bool
    transport_protocol: ProtocolDescriptionTransportProtocol
    def __init__(self, rtp_payload_information_list_presence_indicator: _Optional[bool] = ..., rtp_header_extension_information_presence_indicator: _Optional[bool] = ..., transport_protocol: _Optional[_Union[ProtocolDescriptionTransportProtocol, str]] = ...) -> None: ...

class RtpHeaderExtensionInformation(_message.Message):
    __slots__ = ("rtp_header_extension_type", "rtp_header_extension_id")
    RTP_HEADER_EXTENSION_TYPE_FIELD_NUMBER: _ClassVar[int]
    RTP_HEADER_EXTENSION_ID_FIELD_NUMBER: _ClassVar[int]
    rtp_header_extension_type: RtpHeaderExtensionType
    rtp_header_extension_id: int
    def __init__(self, rtp_header_extension_type: _Optional[_Union[RtpHeaderExtensionType, str]] = ..., rtp_header_extension_id: _Optional[int] = ...) -> None: ...

class RtpPayloadInformationList(_message.Message):
    __slots__ = ("length_of_rtp_payload_information_list", "rtp_payload_information")
    LENGTH_OF_RTP_PAYLOAD_INFORMATION_LIST_FIELD_NUMBER: _ClassVar[int]
    RTP_PAYLOAD_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    length_of_rtp_payload_information_list: int
    rtp_payload_information: _containers.RepeatedCompositeFieldContainer[RtpPayloadInformation]
    def __init__(self, length_of_rtp_payload_information_list: _Optional[int] = ..., rtp_payload_information: _Optional[_Iterable[_Union[RtpPayloadInformation, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class RtpPayloadInformation(_message.Message):
    __slots__ = ("rtp_payload_format", "number_of_rtp_payload_types", "rtp_payload_types")
    RTP_PAYLOAD_FORMAT_FIELD_NUMBER: _ClassVar[int]
    NUMBER_OF_RTP_PAYLOAD_TYPES_FIELD_NUMBER: _ClassVar[int]
    RTP_PAYLOAD_TYPES_FIELD_NUMBER: _ClassVar[int]
    rtp_payload_format: RtpPayloadFormat
    number_of_rtp_payload_types: int
    rtp_payload_types: _containers.RepeatedCompositeFieldContainer[RtpPayloadType]
    def __init__(self, rtp_payload_format: _Optional[_Union[RtpPayloadFormat, str]] = ..., number_of_rtp_payload_types: _Optional[int] = ..., rtp_payload_types: _Optional[_Iterable[_Union[RtpPayloadType, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class RtpPayloadType(_message.Message):
    __slots__ = ("rtp_payload_type",)
    RTP_PAYLOAD_TYPE_FIELD_NUMBER: _ClassVar[int]
    rtp_payload_type: int
    def __init__(self, rtp_payload_type: _Optional[int] = ...) -> None: ...

class EcnMarkingForL4sIndication(_message.Message):
    __slots__ = ("entries",)
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    entries: _containers.RepeatedCompositeFieldContainer[EcnMarkingForL4sIndicationEntry]
    def __init__(self, entries: _Optional[_Iterable[_Union[EcnMarkingForL4sIndicationEntry, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class EcnMarkingForL4sIndicationEntry(_message.Message):
    __slots__ = ("qos_rule_identifier",)
    QOS_RULE_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    qos_rule_identifier: int
    def __init__(self, qos_rule_identifier: _Optional[int] = ...) -> None: ...
