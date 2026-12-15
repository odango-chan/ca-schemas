from nascodec.v1 import nas_options_pb2 as _nas_options_pb2
import nas_5gsm_common_pb2 as _nas_5gsm_common_pb2
import nas_5gsm_ies_pb2 as _nas_5gsm_ies_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import Any as _Any, ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class PduSessionModificationRequest(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "pdu_session_identity", "procedure_transaction_identity", "message_type", "five_gsm_capability", "five_gsm_cause", "maximum_number_of_supported_packet_filters", "always_on_pdu_session_requested", "integrity_protection_maximum_data_rate", "requested_qos_rules", "requested_qos_flow_descriptions", "mapped_eps_bearer_contexts", "extended_protocol_configuration_options", "port_management_information_container", "ip_header_compression_configuration", "ethernet_header_compression_configuration", "requested_mbs_container", "service_level_aa_container", "non_3gpp_delay_budget", "ursp_rule_enforcement_reports", "non_3gpp_device_information", "unknown_information_elements")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    PROCEDURE_TRANSACTION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    FIVE_GSM_CAPABILITY_FIELD_NUMBER: _ClassVar[int]
    FIVE_GSM_CAUSE_FIELD_NUMBER: _ClassVar[int]
    MAXIMUM_NUMBER_OF_SUPPORTED_PACKET_FILTERS_FIELD_NUMBER: _ClassVar[int]
    ALWAYS_ON_PDU_SESSION_REQUESTED_FIELD_NUMBER: _ClassVar[int]
    INTEGRITY_PROTECTION_MAXIMUM_DATA_RATE_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_QOS_RULES_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_QOS_FLOW_DESCRIPTIONS_FIELD_NUMBER: _ClassVar[int]
    MAPPED_EPS_BEARER_CONTEXTS_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_PROTOCOL_CONFIGURATION_OPTIONS_FIELD_NUMBER: _ClassVar[int]
    PORT_MANAGEMENT_INFORMATION_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    IP_HEADER_COMPRESSION_CONFIGURATION_FIELD_NUMBER: _ClassVar[int]
    ETHERNET_HEADER_COMPRESSION_CONFIGURATION_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_MBS_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    SERVICE_LEVEL_AA_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    NON_3GPP_DELAY_BUDGET_FIELD_NUMBER: _ClassVar[int]
    URSP_RULE_ENFORCEMENT_REPORTS_FIELD_NUMBER: _ClassVar[int]
    NON_3GPP_DEVICE_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    UNKNOWN_INFORMATION_ELEMENTS_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    pdu_session_identity: int
    procedure_transaction_identity: int
    message_type: _nas_5gsm_common_pb2.NasMessageType
    five_gsm_capability: _nas_5gsm_ies_pb2.FiveGsmCapability
    five_gsm_cause: _nas_5gsm_ies_pb2.FiveGsmCause
    maximum_number_of_supported_packet_filters: _nas_5gsm_ies_pb2.MaxNumberOfSupportedPacketFilters
    always_on_pdu_session_requested: _nas_5gsm_ies_pb2.AlwaysOnPduSessionRequested
    integrity_protection_maximum_data_rate: _nas_5gsm_ies_pb2.IntegrityProtectionMaximumDataRate
    requested_qos_rules: _nas_5gsm_ies_pb2.RequestedQosRules
    requested_qos_flow_descriptions: _nas_5gsm_ies_pb2.RequestedQosFlowDescriptions
    mapped_eps_bearer_contexts: _nas_5gsm_ies_pb2.MappedEpsBearerContexts
    extended_protocol_configuration_options: _nas_5gsm_ies_pb2.ExtendedProtocolConfigurationOptions
    port_management_information_container: _nas_5gsm_ies_pb2.PortManagementInformationContainer
    ip_header_compression_configuration: _nas_5gsm_ies_pb2.IpHeaderCompressionConfiguration
    ethernet_header_compression_configuration: _nas_5gsm_ies_pb2.EthernetHeaderCompressionConfiguration
    requested_mbs_container: _nas_5gsm_ies_pb2.RequestedMbsContainer
    service_level_aa_container: _nas_5gsm_ies_pb2.ServiceLevelAaContainer
    non_3gpp_delay_budget: _nas_5gsm_ies_pb2.Non3gppDelayBudget
    ursp_rule_enforcement_reports: _nas_5gsm_ies_pb2.UrspRuleEnforcementReports
    non_3gpp_device_information: _nas_5gsm_ies_pb2.Non3gppDeviceInformation
    unknown_information_elements: UnknownInformationElements
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., pdu_session_identity: _Optional[int] = ..., procedure_transaction_identity: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gsm_common_pb2.NasMessageType, str]] = ..., five_gsm_capability: _Optional[_Union[_nas_5gsm_ies_pb2.FiveGsmCapability, _Mapping[_Any, _Any]]] = ..., five_gsm_cause: _Optional[_Union[_nas_5gsm_ies_pb2.FiveGsmCause, _Mapping[_Any, _Any]]] = ..., maximum_number_of_supported_packet_filters: _Optional[_Union[_nas_5gsm_ies_pb2.MaxNumberOfSupportedPacketFilters, _Mapping[_Any, _Any]]] = ..., always_on_pdu_session_requested: _Optional[_Union[_nas_5gsm_ies_pb2.AlwaysOnPduSessionRequested, _Mapping[_Any, _Any]]] = ..., integrity_protection_maximum_data_rate: _Optional[_Union[_nas_5gsm_ies_pb2.IntegrityProtectionMaximumDataRate, _Mapping[_Any, _Any]]] = ..., requested_qos_rules: _Optional[_Union[_nas_5gsm_ies_pb2.RequestedQosRules, _Mapping[_Any, _Any]]] = ..., requested_qos_flow_descriptions: _Optional[_Union[_nas_5gsm_ies_pb2.RequestedQosFlowDescriptions, _Mapping[_Any, _Any]]] = ..., mapped_eps_bearer_contexts: _Optional[_Union[_nas_5gsm_ies_pb2.MappedEpsBearerContexts, _Mapping[_Any, _Any]]] = ..., extended_protocol_configuration_options: _Optional[_Union[_nas_5gsm_ies_pb2.ExtendedProtocolConfigurationOptions, _Mapping[_Any, _Any]]] = ..., port_management_information_container: _Optional[_Union[_nas_5gsm_ies_pb2.PortManagementInformationContainer, _Mapping[_Any, _Any]]] = ..., ip_header_compression_configuration: _Optional[_Union[_nas_5gsm_ies_pb2.IpHeaderCompressionConfiguration, _Mapping[_Any, _Any]]] = ..., ethernet_header_compression_configuration: _Optional[_Union[_nas_5gsm_ies_pb2.EthernetHeaderCompressionConfiguration, _Mapping[_Any, _Any]]] = ..., requested_mbs_container: _Optional[_Union[_nas_5gsm_ies_pb2.RequestedMbsContainer, _Mapping[_Any, _Any]]] = ..., service_level_aa_container: _Optional[_Union[_nas_5gsm_ies_pb2.ServiceLevelAaContainer, _Mapping[_Any, _Any]]] = ..., non_3gpp_delay_budget: _Optional[_Union[_nas_5gsm_ies_pb2.Non3gppDelayBudget, _Mapping[_Any, _Any]]] = ..., ursp_rule_enforcement_reports: _Optional[_Union[_nas_5gsm_ies_pb2.UrspRuleEnforcementReports, _Mapping[_Any, _Any]]] = ..., non_3gpp_device_information: _Optional[_Union[_nas_5gsm_ies_pb2.Non3gppDeviceInformation, _Mapping[_Any, _Any]]] = ..., unknown_information_elements: _Optional[_Union[UnknownInformationElements, _Mapping[_Any, _Any]]] = ...) -> None: ...

class UnknownInformationElement(_message.Message):
    __slots__ = ("iei", "iei_width_bits", "format", "length", "value", "value_bit_offset", "wire_position")
    IEI_FIELD_NUMBER: _ClassVar[int]
    IEI_WIDTH_BITS_FIELD_NUMBER: _ClassVar[int]
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    VALUE_BIT_OFFSET_FIELD_NUMBER: _ClassVar[int]
    WIRE_POSITION_FIELD_NUMBER: _ClassVar[int]
    iei: int
    iei_width_bits: int
    format: _nas_options_pb2.NasIeFormat
    length: int
    value: bytes
    value_bit_offset: int
    wire_position: int
    def __init__(self, iei: _Optional[int] = ..., iei_width_bits: _Optional[int] = ..., format: _Optional[_Union[_nas_options_pb2.NasIeFormat, str]] = ..., length: _Optional[int] = ..., value: _Optional[bytes] = ..., value_bit_offset: _Optional[int] = ..., wire_position: _Optional[int] = ...) -> None: ...

class UnknownInformationElements(_message.Message):
    __slots__ = ("elements",)
    ELEMENTS_FIELD_NUMBER: _ClassVar[int]
    elements: _containers.RepeatedCompositeFieldContainer[UnknownInformationElement]
    def __init__(self, elements: _Optional[_Iterable[_Union[UnknownInformationElement, _Mapping[_Any, _Any]]]] = ...) -> None: ...
