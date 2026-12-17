from nascodec.v1 import nas_options_pb2 as _nas_options_pb2
import nas_5gsm_common_pb2 as _nas_5gsm_common_pb2
import nas_common_ies_pb2 as _nas_common_ies_pb2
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

class PduSessionEstablishmentRequest(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "pdu_session_identity", "procedure_transaction_identity", "message_type", "integrity_protection_maximum_data_rate", "pdu_session_type", "ssc_mode", "five_gsm_capability", "maximum_number_of_supported_packet_filters", "always_on_pdu_session_requested", "sm_pdu_dn_request_container", "extended_protocol_configuration_options", "ip_header_compression_configuration", "ds_tt_ethernet_port_mac_address", "ue_ds_tt_residence_time", "port_management_information_container", "ethernet_header_compression_configuration", "suggested_interface_identifier", "service_level_aa_container", "requested_mbs_container", "pdu_session_pair_id", "rsn", "ursp_rule_enforcement_reports")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    PROCEDURE_TRANSACTION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    INTEGRITY_PROTECTION_MAXIMUM_DATA_RATE_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_TYPE_FIELD_NUMBER: _ClassVar[int]
    SSC_MODE_FIELD_NUMBER: _ClassVar[int]
    FIVE_GSM_CAPABILITY_FIELD_NUMBER: _ClassVar[int]
    MAXIMUM_NUMBER_OF_SUPPORTED_PACKET_FILTERS_FIELD_NUMBER: _ClassVar[int]
    ALWAYS_ON_PDU_SESSION_REQUESTED_FIELD_NUMBER: _ClassVar[int]
    SM_PDU_DN_REQUEST_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_PROTOCOL_CONFIGURATION_OPTIONS_FIELD_NUMBER: _ClassVar[int]
    IP_HEADER_COMPRESSION_CONFIGURATION_FIELD_NUMBER: _ClassVar[int]
    DS_TT_ETHERNET_PORT_MAC_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    UE_DS_TT_RESIDENCE_TIME_FIELD_NUMBER: _ClassVar[int]
    PORT_MANAGEMENT_INFORMATION_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    ETHERNET_HEADER_COMPRESSION_CONFIGURATION_FIELD_NUMBER: _ClassVar[int]
    SUGGESTED_INTERFACE_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    SERVICE_LEVEL_AA_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_MBS_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_PAIR_ID_FIELD_NUMBER: _ClassVar[int]
    RSN_FIELD_NUMBER: _ClassVar[int]
    URSP_RULE_ENFORCEMENT_REPORTS_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    pdu_session_identity: int
    procedure_transaction_identity: int
    message_type: _nas_5gsm_common_pb2.NasMessageType
    integrity_protection_maximum_data_rate: _nas_5gsm_ies_pb2.IntegrityProtectionMaximumDataRate
    pdu_session_type: _nas_5gsm_ies_pb2.PduSessionType
    ssc_mode: _nas_5gsm_ies_pb2.SscMode
    five_gsm_capability: _nas_5gsm_ies_pb2.FiveGsmCapability
    maximum_number_of_supported_packet_filters: _nas_5gsm_ies_pb2.MaxNumberOfSupportedPacketFilters
    always_on_pdu_session_requested: _nas_5gsm_ies_pb2.AlwaysOnPduSessionRequested
    sm_pdu_dn_request_container: _nas_5gsm_ies_pb2.SmPduDnRequestContainer
    extended_protocol_configuration_options: _nas_5gsm_ies_pb2.ExtendedProtocolConfigurationOptions
    ip_header_compression_configuration: _nas_5gsm_ies_pb2.IpHeaderCompressionConfiguration
    ds_tt_ethernet_port_mac_address: _nas_5gsm_ies_pb2.DsTtEthernetPortMacAddress
    ue_ds_tt_residence_time: _nas_5gsm_ies_pb2.UeDsTtResidenceTime
    port_management_information_container: _nas_5gsm_ies_pb2.PortManagementInformationContainer
    ethernet_header_compression_configuration: _nas_5gsm_ies_pb2.EthernetHeaderCompressionConfiguration
    suggested_interface_identifier: _nas_5gsm_ies_pb2.PduAddress
    service_level_aa_container: _nas_5gsm_ies_pb2.ServiceLevelAaContainer
    requested_mbs_container: _nas_5gsm_ies_pb2.RequestedMbsContainer
    pdu_session_pair_id: _nas_5gsm_ies_pb2.PduSessionPairId
    rsn: _nas_5gsm_ies_pb2.Rsn
    ursp_rule_enforcement_reports: _nas_5gsm_ies_pb2.UrspRuleEnforcementReports
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., pdu_session_identity: _Optional[int] = ..., procedure_transaction_identity: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gsm_common_pb2.NasMessageType, str]] = ..., integrity_protection_maximum_data_rate: _Optional[_Union[_nas_5gsm_ies_pb2.IntegrityProtectionMaximumDataRate, _Mapping[_Any, _Any]]] = ..., pdu_session_type: _Optional[_Union[_nas_5gsm_ies_pb2.PduSessionType, _Mapping[_Any, _Any]]] = ..., ssc_mode: _Optional[_Union[_nas_5gsm_ies_pb2.SscMode, _Mapping[_Any, _Any]]] = ..., five_gsm_capability: _Optional[_Union[_nas_5gsm_ies_pb2.FiveGsmCapability, _Mapping[_Any, _Any]]] = ..., maximum_number_of_supported_packet_filters: _Optional[_Union[_nas_5gsm_ies_pb2.MaxNumberOfSupportedPacketFilters, _Mapping[_Any, _Any]]] = ..., always_on_pdu_session_requested: _Optional[_Union[_nas_5gsm_ies_pb2.AlwaysOnPduSessionRequested, _Mapping[_Any, _Any]]] = ..., sm_pdu_dn_request_container: _Optional[_Union[_nas_5gsm_ies_pb2.SmPduDnRequestContainer, _Mapping[_Any, _Any]]] = ..., extended_protocol_configuration_options: _Optional[_Union[_nas_5gsm_ies_pb2.ExtendedProtocolConfigurationOptions, _Mapping[_Any, _Any]]] = ..., ip_header_compression_configuration: _Optional[_Union[_nas_5gsm_ies_pb2.IpHeaderCompressionConfiguration, _Mapping[_Any, _Any]]] = ..., ds_tt_ethernet_port_mac_address: _Optional[_Union[_nas_5gsm_ies_pb2.DsTtEthernetPortMacAddress, _Mapping[_Any, _Any]]] = ..., ue_ds_tt_residence_time: _Optional[_Union[_nas_5gsm_ies_pb2.UeDsTtResidenceTime, _Mapping[_Any, _Any]]] = ..., port_management_information_container: _Optional[_Union[_nas_5gsm_ies_pb2.PortManagementInformationContainer, _Mapping[_Any, _Any]]] = ..., ethernet_header_compression_configuration: _Optional[_Union[_nas_5gsm_ies_pb2.EthernetHeaderCompressionConfiguration, _Mapping[_Any, _Any]]] = ..., suggested_interface_identifier: _Optional[_Union[_nas_5gsm_ies_pb2.PduAddress, _Mapping[_Any, _Any]]] = ..., service_level_aa_container: _Optional[_Union[_nas_5gsm_ies_pb2.ServiceLevelAaContainer, _Mapping[_Any, _Any]]] = ..., requested_mbs_container: _Optional[_Union[_nas_5gsm_ies_pb2.RequestedMbsContainer, _Mapping[_Any, _Any]]] = ..., pdu_session_pair_id: _Optional[_Union[_nas_5gsm_ies_pb2.PduSessionPairId, _Mapping[_Any, _Any]]] = ..., rsn: _Optional[_Union[_nas_5gsm_ies_pb2.Rsn, _Mapping[_Any, _Any]]] = ..., ursp_rule_enforcement_reports: _Optional[_Union[_nas_5gsm_ies_pb2.UrspRuleEnforcementReports, _Mapping[_Any, _Any]]] = ...) -> None: ...

class PduSessionEstablishmentAccept(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "pdu_session_identity", "procedure_transaction_identity", "message_type", "selected_pdu_session_type", "selected_ssc_mode", "authorized_qos_rules", "session_ambr", "five_gsm_cause", "pdu_address", "rq_timer_value", "s_nssai", "always_on_pdu_session_indication", "mapped_eps_bearer_contexts", "eap_message", "authorized_qos_flow_descriptions", "extended_protocol_configuration_options", "dnn", "five_gsm_network_feature_support", "serving_plmn_rate_control", "atsss_container", "control_plane_only_indication", "ip_header_compression_configuration", "ethernet_header_compression_configuration", "service_level_aa_container", "received_mbs_container", "n3qai", "protocol_description", "ecn_marking_for_l4s_indication")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    PROCEDURE_TRANSACTION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    SELECTED_PDU_SESSION_TYPE_FIELD_NUMBER: _ClassVar[int]
    SELECTED_SSC_MODE_FIELD_NUMBER: _ClassVar[int]
    AUTHORIZED_QOS_RULES_FIELD_NUMBER: _ClassVar[int]
    SESSION_AMBR_FIELD_NUMBER: _ClassVar[int]
    FIVE_GSM_CAUSE_FIELD_NUMBER: _ClassVar[int]
    PDU_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    RQ_TIMER_VALUE_FIELD_NUMBER: _ClassVar[int]
    S_NSSAI_FIELD_NUMBER: _ClassVar[int]
    ALWAYS_ON_PDU_SESSION_INDICATION_FIELD_NUMBER: _ClassVar[int]
    MAPPED_EPS_BEARER_CONTEXTS_FIELD_NUMBER: _ClassVar[int]
    EAP_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    AUTHORIZED_QOS_FLOW_DESCRIPTIONS_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_PROTOCOL_CONFIGURATION_OPTIONS_FIELD_NUMBER: _ClassVar[int]
    DNN_FIELD_NUMBER: _ClassVar[int]
    FIVE_GSM_NETWORK_FEATURE_SUPPORT_FIELD_NUMBER: _ClassVar[int]
    SERVING_PLMN_RATE_CONTROL_FIELD_NUMBER: _ClassVar[int]
    ATSSS_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    CONTROL_PLANE_ONLY_INDICATION_FIELD_NUMBER: _ClassVar[int]
    IP_HEADER_COMPRESSION_CONFIGURATION_FIELD_NUMBER: _ClassVar[int]
    ETHERNET_HEADER_COMPRESSION_CONFIGURATION_FIELD_NUMBER: _ClassVar[int]
    SERVICE_LEVEL_AA_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    RECEIVED_MBS_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    N3QAI_FIELD_NUMBER: _ClassVar[int]
    PROTOCOL_DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    ECN_MARKING_FOR_L4S_INDICATION_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    pdu_session_identity: int
    procedure_transaction_identity: int
    message_type: _nas_5gsm_common_pb2.NasMessageType
    selected_pdu_session_type: _nas_5gsm_ies_pb2.PduSessionType
    selected_ssc_mode: _nas_5gsm_ies_pb2.SscMode
    authorized_qos_rules: _nas_5gsm_ies_pb2.RequestedQosRules
    session_ambr: _nas_5gsm_ies_pb2.SessionAmbr
    five_gsm_cause: _nas_5gsm_ies_pb2.FiveGsmCause
    pdu_address: _nas_5gsm_ies_pb2.PduAddress
    rq_timer_value: _nas_common_ies_pb2.GprsTimer
    s_nssai: _nas_common_ies_pb2.Snssai
    always_on_pdu_session_indication: _nas_5gsm_ies_pb2.AlwaysOnPduSessionIndication
    mapped_eps_bearer_contexts: _nas_5gsm_ies_pb2.MappedEpsBearerContexts
    eap_message: _nas_common_ies_pb2.EapMessage
    authorized_qos_flow_descriptions: _nas_5gsm_ies_pb2.RequestedQosFlowDescriptions
    extended_protocol_configuration_options: _nas_5gsm_ies_pb2.ExtendedProtocolConfigurationOptions
    dnn: _nas_common_ies_pb2.Dnn
    five_gsm_network_feature_support: _nas_5gsm_ies_pb2.FiveGsmNetworkFeatureSupport
    serving_plmn_rate_control: _nas_5gsm_ies_pb2.ServingPlmnRateControl
    atsss_container: _nas_5gsm_ies_pb2.AtsssContainer
    control_plane_only_indication: _nas_5gsm_ies_pb2.ControlPlaneOnlyIndication
    ip_header_compression_configuration: _nas_5gsm_ies_pb2.IpHeaderCompressionConfiguration
    ethernet_header_compression_configuration: _nas_5gsm_ies_pb2.EthernetHeaderCompressionConfiguration
    service_level_aa_container: _nas_5gsm_ies_pb2.ServiceLevelAaContainer
    received_mbs_container: _nas_5gsm_ies_pb2.ReceivedMbsContainer
    n3qai: _nas_5gsm_ies_pb2.N3qai
    protocol_description: _nas_5gsm_ies_pb2.ProtocolDescription
    ecn_marking_for_l4s_indication: _nas_5gsm_ies_pb2.EcnMarkingForL4sIndication
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., pdu_session_identity: _Optional[int] = ..., procedure_transaction_identity: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gsm_common_pb2.NasMessageType, str]] = ..., selected_pdu_session_type: _Optional[_Union[_nas_5gsm_ies_pb2.PduSessionType, _Mapping[_Any, _Any]]] = ..., selected_ssc_mode: _Optional[_Union[_nas_5gsm_ies_pb2.SscMode, _Mapping[_Any, _Any]]] = ..., authorized_qos_rules: _Optional[_Union[_nas_5gsm_ies_pb2.RequestedQosRules, _Mapping[_Any, _Any]]] = ..., session_ambr: _Optional[_Union[_nas_5gsm_ies_pb2.SessionAmbr, _Mapping[_Any, _Any]]] = ..., five_gsm_cause: _Optional[_Union[_nas_5gsm_ies_pb2.FiveGsmCause, _Mapping[_Any, _Any]]] = ..., pdu_address: _Optional[_Union[_nas_5gsm_ies_pb2.PduAddress, _Mapping[_Any, _Any]]] = ..., rq_timer_value: _Optional[_Union[_nas_common_ies_pb2.GprsTimer, _Mapping[_Any, _Any]]] = ..., s_nssai: _Optional[_Union[_nas_common_ies_pb2.Snssai, _Mapping[_Any, _Any]]] = ..., always_on_pdu_session_indication: _Optional[_Union[_nas_5gsm_ies_pb2.AlwaysOnPduSessionIndication, _Mapping[_Any, _Any]]] = ..., mapped_eps_bearer_contexts: _Optional[_Union[_nas_5gsm_ies_pb2.MappedEpsBearerContexts, _Mapping[_Any, _Any]]] = ..., eap_message: _Optional[_Union[_nas_common_ies_pb2.EapMessage, _Mapping[_Any, _Any]]] = ..., authorized_qos_flow_descriptions: _Optional[_Union[_nas_5gsm_ies_pb2.RequestedQosFlowDescriptions, _Mapping[_Any, _Any]]] = ..., extended_protocol_configuration_options: _Optional[_Union[_nas_5gsm_ies_pb2.ExtendedProtocolConfigurationOptions, _Mapping[_Any, _Any]]] = ..., dnn: _Optional[_Union[_nas_common_ies_pb2.Dnn, _Mapping[_Any, _Any]]] = ..., five_gsm_network_feature_support: _Optional[_Union[_nas_5gsm_ies_pb2.FiveGsmNetworkFeatureSupport, _Mapping[_Any, _Any]]] = ..., serving_plmn_rate_control: _Optional[_Union[_nas_5gsm_ies_pb2.ServingPlmnRateControl, _Mapping[_Any, _Any]]] = ..., atsss_container: _Optional[_Union[_nas_5gsm_ies_pb2.AtsssContainer, _Mapping[_Any, _Any]]] = ..., control_plane_only_indication: _Optional[_Union[_nas_5gsm_ies_pb2.ControlPlaneOnlyIndication, _Mapping[_Any, _Any]]] = ..., ip_header_compression_configuration: _Optional[_Union[_nas_5gsm_ies_pb2.IpHeaderCompressionConfiguration, _Mapping[_Any, _Any]]] = ..., ethernet_header_compression_configuration: _Optional[_Union[_nas_5gsm_ies_pb2.EthernetHeaderCompressionConfiguration, _Mapping[_Any, _Any]]] = ..., service_level_aa_container: _Optional[_Union[_nas_5gsm_ies_pb2.ServiceLevelAaContainer, _Mapping[_Any, _Any]]] = ..., received_mbs_container: _Optional[_Union[_nas_5gsm_ies_pb2.ReceivedMbsContainer, _Mapping[_Any, _Any]]] = ..., n3qai: _Optional[_Union[_nas_5gsm_ies_pb2.N3qai, _Mapping[_Any, _Any]]] = ..., protocol_description: _Optional[_Union[_nas_5gsm_ies_pb2.ProtocolDescription, _Mapping[_Any, _Any]]] = ..., ecn_marking_for_l4s_indication: _Optional[_Union[_nas_5gsm_ies_pb2.EcnMarkingForL4sIndication, _Mapping[_Any, _Any]]] = ...) -> None: ...

class PduSessionEstablishmentReject(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "pdu_session_identity", "procedure_transaction_identity", "message_type", "five_gsm_cause", "back_off_timer_value", "allowed_ssc_mode", "eap_message", "five_gsm_congestion_re_attempt_indicator", "extended_protocol_configuration_options", "re_attempt_indicator", "service_level_aa_container", "atsss_container")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    PROCEDURE_TRANSACTION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    FIVE_GSM_CAUSE_FIELD_NUMBER: _ClassVar[int]
    BACK_OFF_TIMER_VALUE_FIELD_NUMBER: _ClassVar[int]
    ALLOWED_SSC_MODE_FIELD_NUMBER: _ClassVar[int]
    EAP_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    FIVE_GSM_CONGESTION_RE_ATTEMPT_INDICATOR_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_PROTOCOL_CONFIGURATION_OPTIONS_FIELD_NUMBER: _ClassVar[int]
    RE_ATTEMPT_INDICATOR_FIELD_NUMBER: _ClassVar[int]
    SERVICE_LEVEL_AA_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    ATSSS_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    pdu_session_identity: int
    procedure_transaction_identity: int
    message_type: _nas_5gsm_common_pb2.NasMessageType
    five_gsm_cause: _nas_5gsm_ies_pb2.FiveGsmCause
    back_off_timer_value: _nas_common_ies_pb2.GprsTimer3
    allowed_ssc_mode: _nas_5gsm_ies_pb2.AllowedSscMode
    eap_message: _nas_common_ies_pb2.EapMessage
    five_gsm_congestion_re_attempt_indicator: _nas_5gsm_ies_pb2.FiveGsmCongestionReattemptIndicator
    extended_protocol_configuration_options: _nas_5gsm_ies_pb2.ExtendedProtocolConfigurationOptions
    re_attempt_indicator: _nas_5gsm_ies_pb2.ReattemptIndicator
    service_level_aa_container: _nas_5gsm_ies_pb2.ServiceLevelAaContainer
    atsss_container: _nas_5gsm_ies_pb2.AtsssContainer
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., pdu_session_identity: _Optional[int] = ..., procedure_transaction_identity: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gsm_common_pb2.NasMessageType, str]] = ..., five_gsm_cause: _Optional[_Union[_nas_5gsm_ies_pb2.FiveGsmCause, _Mapping[_Any, _Any]]] = ..., back_off_timer_value: _Optional[_Union[_nas_common_ies_pb2.GprsTimer3, _Mapping[_Any, _Any]]] = ..., allowed_ssc_mode: _Optional[_Union[_nas_5gsm_ies_pb2.AllowedSscMode, _Mapping[_Any, _Any]]] = ..., eap_message: _Optional[_Union[_nas_common_ies_pb2.EapMessage, _Mapping[_Any, _Any]]] = ..., five_gsm_congestion_re_attempt_indicator: _Optional[_Union[_nas_5gsm_ies_pb2.FiveGsmCongestionReattemptIndicator, _Mapping[_Any, _Any]]] = ..., extended_protocol_configuration_options: _Optional[_Union[_nas_5gsm_ies_pb2.ExtendedProtocolConfigurationOptions, _Mapping[_Any, _Any]]] = ..., re_attempt_indicator: _Optional[_Union[_nas_5gsm_ies_pb2.ReattemptIndicator, _Mapping[_Any, _Any]]] = ..., service_level_aa_container: _Optional[_Union[_nas_5gsm_ies_pb2.ServiceLevelAaContainer, _Mapping[_Any, _Any]]] = ..., atsss_container: _Optional[_Union[_nas_5gsm_ies_pb2.AtsssContainer, _Mapping[_Any, _Any]]] = ...) -> None: ...

class PduSessionAuthenticationCommand(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "pdu_session_identity", "procedure_transaction_identity", "message_type", "eap_message", "extended_protocol_configuration_options")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    PROCEDURE_TRANSACTION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    EAP_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_PROTOCOL_CONFIGURATION_OPTIONS_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    pdu_session_identity: int
    procedure_transaction_identity: int
    message_type: _nas_5gsm_common_pb2.NasMessageType
    eap_message: _nas_common_ies_pb2.EapMessage
    extended_protocol_configuration_options: _nas_5gsm_ies_pb2.ExtendedProtocolConfigurationOptions
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., pdu_session_identity: _Optional[int] = ..., procedure_transaction_identity: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gsm_common_pb2.NasMessageType, str]] = ..., eap_message: _Optional[_Union[_nas_common_ies_pb2.EapMessage, _Mapping[_Any, _Any]]] = ..., extended_protocol_configuration_options: _Optional[_Union[_nas_5gsm_ies_pb2.ExtendedProtocolConfigurationOptions, _Mapping[_Any, _Any]]] = ...) -> None: ...

class PduSessionAuthenticationComplete(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "pdu_session_identity", "procedure_transaction_identity", "message_type", "eap_message", "extended_protocol_configuration_options")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    PROCEDURE_TRANSACTION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    EAP_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_PROTOCOL_CONFIGURATION_OPTIONS_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    pdu_session_identity: int
    procedure_transaction_identity: int
    message_type: _nas_5gsm_common_pb2.NasMessageType
    eap_message: _nas_common_ies_pb2.EapMessage
    extended_protocol_configuration_options: _nas_5gsm_ies_pb2.ExtendedProtocolConfigurationOptions
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., pdu_session_identity: _Optional[int] = ..., procedure_transaction_identity: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gsm_common_pb2.NasMessageType, str]] = ..., eap_message: _Optional[_Union[_nas_common_ies_pb2.EapMessage, _Mapping[_Any, _Any]]] = ..., extended_protocol_configuration_options: _Optional[_Union[_nas_5gsm_ies_pb2.ExtendedProtocolConfigurationOptions, _Mapping[_Any, _Any]]] = ...) -> None: ...

class PduSessionAuthenticationResult(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "pdu_session_identity", "procedure_transaction_identity", "message_type", "eap_message", "extended_protocol_configuration_options")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    PROCEDURE_TRANSACTION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    EAP_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_PROTOCOL_CONFIGURATION_OPTIONS_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    pdu_session_identity: int
    procedure_transaction_identity: int
    message_type: _nas_5gsm_common_pb2.NasMessageType
    eap_message: _nas_common_ies_pb2.EapMessage
    extended_protocol_configuration_options: _nas_5gsm_ies_pb2.ExtendedProtocolConfigurationOptions
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., pdu_session_identity: _Optional[int] = ..., procedure_transaction_identity: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gsm_common_pb2.NasMessageType, str]] = ..., eap_message: _Optional[_Union[_nas_common_ies_pb2.EapMessage, _Mapping[_Any, _Any]]] = ..., extended_protocol_configuration_options: _Optional[_Union[_nas_5gsm_ies_pb2.ExtendedProtocolConfigurationOptions, _Mapping[_Any, _Any]]] = ...) -> None: ...

class PduSessionModificationReject(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "pdu_session_identity", "procedure_transaction_identity", "message_type", "five_gsm_cause", "back_off_timer_value", "five_gsm_congestion_re_attempt_indicator", "extended_protocol_configuration_options", "re_attempt_indicator")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    PROCEDURE_TRANSACTION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    FIVE_GSM_CAUSE_FIELD_NUMBER: _ClassVar[int]
    BACK_OFF_TIMER_VALUE_FIELD_NUMBER: _ClassVar[int]
    FIVE_GSM_CONGESTION_RE_ATTEMPT_INDICATOR_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_PROTOCOL_CONFIGURATION_OPTIONS_FIELD_NUMBER: _ClassVar[int]
    RE_ATTEMPT_INDICATOR_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    pdu_session_identity: int
    procedure_transaction_identity: int
    message_type: _nas_5gsm_common_pb2.NasMessageType
    five_gsm_cause: _nas_5gsm_ies_pb2.FiveGsmCause
    back_off_timer_value: _nas_common_ies_pb2.GprsTimer3
    five_gsm_congestion_re_attempt_indicator: _nas_5gsm_ies_pb2.FiveGsmCongestionReattemptIndicator
    extended_protocol_configuration_options: _nas_5gsm_ies_pb2.ExtendedProtocolConfigurationOptions
    re_attempt_indicator: _nas_5gsm_ies_pb2.ReattemptIndicator
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., pdu_session_identity: _Optional[int] = ..., procedure_transaction_identity: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gsm_common_pb2.NasMessageType, str]] = ..., five_gsm_cause: _Optional[_Union[_nas_5gsm_ies_pb2.FiveGsmCause, _Mapping[_Any, _Any]]] = ..., back_off_timer_value: _Optional[_Union[_nas_common_ies_pb2.GprsTimer3, _Mapping[_Any, _Any]]] = ..., five_gsm_congestion_re_attempt_indicator: _Optional[_Union[_nas_5gsm_ies_pb2.FiveGsmCongestionReattemptIndicator, _Mapping[_Any, _Any]]] = ..., extended_protocol_configuration_options: _Optional[_Union[_nas_5gsm_ies_pb2.ExtendedProtocolConfigurationOptions, _Mapping[_Any, _Any]]] = ..., re_attempt_indicator: _Optional[_Union[_nas_5gsm_ies_pb2.ReattemptIndicator, _Mapping[_Any, _Any]]] = ...) -> None: ...

class PduSessionModificationCommand(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "pdu_session_identity", "procedure_transaction_identity", "message_type", "five_gsm_cause", "session_ambr", "rq_timer_value", "always_on_pdu_session_indication", "authorized_qos_rules", "mapped_eps_bearer_contexts", "authorized_qos_flow_descriptions", "extended_protocol_configuration_options", "atsss_container", "ip_header_compression_configuration", "port_management_information_container", "serving_plmn_rate_control", "ethernet_header_compression_configuration", "received_mbs_container", "service_level_aa_container", "alternative_s_nssai", "n3qai", "protocol_description", "ecn_marking_for_l4s_indication")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    PROCEDURE_TRANSACTION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    FIVE_GSM_CAUSE_FIELD_NUMBER: _ClassVar[int]
    SESSION_AMBR_FIELD_NUMBER: _ClassVar[int]
    RQ_TIMER_VALUE_FIELD_NUMBER: _ClassVar[int]
    ALWAYS_ON_PDU_SESSION_INDICATION_FIELD_NUMBER: _ClassVar[int]
    AUTHORIZED_QOS_RULES_FIELD_NUMBER: _ClassVar[int]
    MAPPED_EPS_BEARER_CONTEXTS_FIELD_NUMBER: _ClassVar[int]
    AUTHORIZED_QOS_FLOW_DESCRIPTIONS_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_PROTOCOL_CONFIGURATION_OPTIONS_FIELD_NUMBER: _ClassVar[int]
    ATSSS_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    IP_HEADER_COMPRESSION_CONFIGURATION_FIELD_NUMBER: _ClassVar[int]
    PORT_MANAGEMENT_INFORMATION_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    SERVING_PLMN_RATE_CONTROL_FIELD_NUMBER: _ClassVar[int]
    ETHERNET_HEADER_COMPRESSION_CONFIGURATION_FIELD_NUMBER: _ClassVar[int]
    RECEIVED_MBS_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    SERVICE_LEVEL_AA_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    ALTERNATIVE_S_NSSAI_FIELD_NUMBER: _ClassVar[int]
    N3QAI_FIELD_NUMBER: _ClassVar[int]
    PROTOCOL_DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    ECN_MARKING_FOR_L4S_INDICATION_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    pdu_session_identity: int
    procedure_transaction_identity: int
    message_type: _nas_5gsm_common_pb2.NasMessageType
    five_gsm_cause: _nas_5gsm_ies_pb2.FiveGsmCause
    session_ambr: _nas_5gsm_ies_pb2.SessionAmbr
    rq_timer_value: _nas_common_ies_pb2.GprsTimer
    always_on_pdu_session_indication: _nas_5gsm_ies_pb2.AlwaysOnPduSessionIndication
    authorized_qos_rules: _nas_5gsm_ies_pb2.RequestedQosRules
    mapped_eps_bearer_contexts: _nas_5gsm_ies_pb2.MappedEpsBearerContexts
    authorized_qos_flow_descriptions: _nas_5gsm_ies_pb2.RequestedQosFlowDescriptions
    extended_protocol_configuration_options: _nas_5gsm_ies_pb2.ExtendedProtocolConfigurationOptions
    atsss_container: _nas_5gsm_ies_pb2.AtsssContainer
    ip_header_compression_configuration: _nas_5gsm_ies_pb2.IpHeaderCompressionConfiguration
    port_management_information_container: _nas_5gsm_ies_pb2.PortManagementInformationContainer
    serving_plmn_rate_control: _nas_5gsm_ies_pb2.ServingPlmnRateControl
    ethernet_header_compression_configuration: _nas_5gsm_ies_pb2.EthernetHeaderCompressionConfiguration
    received_mbs_container: _nas_5gsm_ies_pb2.ReceivedMbsContainer
    service_level_aa_container: _nas_5gsm_ies_pb2.ServiceLevelAaContainer
    alternative_s_nssai: _nas_common_ies_pb2.Snssai
    n3qai: _nas_5gsm_ies_pb2.N3qai
    protocol_description: _nas_5gsm_ies_pb2.ProtocolDescription
    ecn_marking_for_l4s_indication: _nas_5gsm_ies_pb2.EcnMarkingForL4sIndication
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., pdu_session_identity: _Optional[int] = ..., procedure_transaction_identity: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gsm_common_pb2.NasMessageType, str]] = ..., five_gsm_cause: _Optional[_Union[_nas_5gsm_ies_pb2.FiveGsmCause, _Mapping[_Any, _Any]]] = ..., session_ambr: _Optional[_Union[_nas_5gsm_ies_pb2.SessionAmbr, _Mapping[_Any, _Any]]] = ..., rq_timer_value: _Optional[_Union[_nas_common_ies_pb2.GprsTimer, _Mapping[_Any, _Any]]] = ..., always_on_pdu_session_indication: _Optional[_Union[_nas_5gsm_ies_pb2.AlwaysOnPduSessionIndication, _Mapping[_Any, _Any]]] = ..., authorized_qos_rules: _Optional[_Union[_nas_5gsm_ies_pb2.RequestedQosRules, _Mapping[_Any, _Any]]] = ..., mapped_eps_bearer_contexts: _Optional[_Union[_nas_5gsm_ies_pb2.MappedEpsBearerContexts, _Mapping[_Any, _Any]]] = ..., authorized_qos_flow_descriptions: _Optional[_Union[_nas_5gsm_ies_pb2.RequestedQosFlowDescriptions, _Mapping[_Any, _Any]]] = ..., extended_protocol_configuration_options: _Optional[_Union[_nas_5gsm_ies_pb2.ExtendedProtocolConfigurationOptions, _Mapping[_Any, _Any]]] = ..., atsss_container: _Optional[_Union[_nas_5gsm_ies_pb2.AtsssContainer, _Mapping[_Any, _Any]]] = ..., ip_header_compression_configuration: _Optional[_Union[_nas_5gsm_ies_pb2.IpHeaderCompressionConfiguration, _Mapping[_Any, _Any]]] = ..., port_management_information_container: _Optional[_Union[_nas_5gsm_ies_pb2.PortManagementInformationContainer, _Mapping[_Any, _Any]]] = ..., serving_plmn_rate_control: _Optional[_Union[_nas_5gsm_ies_pb2.ServingPlmnRateControl, _Mapping[_Any, _Any]]] = ..., ethernet_header_compression_configuration: _Optional[_Union[_nas_5gsm_ies_pb2.EthernetHeaderCompressionConfiguration, _Mapping[_Any, _Any]]] = ..., received_mbs_container: _Optional[_Union[_nas_5gsm_ies_pb2.ReceivedMbsContainer, _Mapping[_Any, _Any]]] = ..., service_level_aa_container: _Optional[_Union[_nas_5gsm_ies_pb2.ServiceLevelAaContainer, _Mapping[_Any, _Any]]] = ..., alternative_s_nssai: _Optional[_Union[_nas_common_ies_pb2.Snssai, _Mapping[_Any, _Any]]] = ..., n3qai: _Optional[_Union[_nas_5gsm_ies_pb2.N3qai, _Mapping[_Any, _Any]]] = ..., protocol_description: _Optional[_Union[_nas_5gsm_ies_pb2.ProtocolDescription, _Mapping[_Any, _Any]]] = ..., ecn_marking_for_l4s_indication: _Optional[_Union[_nas_5gsm_ies_pb2.EcnMarkingForL4sIndication, _Mapping[_Any, _Any]]] = ...) -> None: ...

class PduSessionModificationComplete(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "pdu_session_identity", "procedure_transaction_identity", "message_type", "extended_protocol_configuration_options", "port_management_information_container")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    PROCEDURE_TRANSACTION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_PROTOCOL_CONFIGURATION_OPTIONS_FIELD_NUMBER: _ClassVar[int]
    PORT_MANAGEMENT_INFORMATION_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    pdu_session_identity: int
    procedure_transaction_identity: int
    message_type: _nas_5gsm_common_pb2.NasMessageType
    extended_protocol_configuration_options: _nas_5gsm_ies_pb2.ExtendedProtocolConfigurationOptions
    port_management_information_container: _nas_5gsm_ies_pb2.PortManagementInformationContainer
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., pdu_session_identity: _Optional[int] = ..., procedure_transaction_identity: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gsm_common_pb2.NasMessageType, str]] = ..., extended_protocol_configuration_options: _Optional[_Union[_nas_5gsm_ies_pb2.ExtendedProtocolConfigurationOptions, _Mapping[_Any, _Any]]] = ..., port_management_information_container: _Optional[_Union[_nas_5gsm_ies_pb2.PortManagementInformationContainer, _Mapping[_Any, _Any]]] = ...) -> None: ...

class PduSessionModificationCommandReject(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "pdu_session_identity", "procedure_transaction_identity", "message_type", "five_gsm_cause", "extended_protocol_configuration_options")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    PROCEDURE_TRANSACTION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    FIVE_GSM_CAUSE_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_PROTOCOL_CONFIGURATION_OPTIONS_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    pdu_session_identity: int
    procedure_transaction_identity: int
    message_type: _nas_5gsm_common_pb2.NasMessageType
    five_gsm_cause: _nas_5gsm_ies_pb2.FiveGsmCause
    extended_protocol_configuration_options: _nas_5gsm_ies_pb2.ExtendedProtocolConfigurationOptions
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., pdu_session_identity: _Optional[int] = ..., procedure_transaction_identity: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gsm_common_pb2.NasMessageType, str]] = ..., five_gsm_cause: _Optional[_Union[_nas_5gsm_ies_pb2.FiveGsmCause, _Mapping[_Any, _Any]]] = ..., extended_protocol_configuration_options: _Optional[_Union[_nas_5gsm_ies_pb2.ExtendedProtocolConfigurationOptions, _Mapping[_Any, _Any]]] = ...) -> None: ...

class PduSessionReleaseRequest(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "pdu_session_identity", "procedure_transaction_identity", "message_type", "five_gsm_cause", "extended_protocol_configuration_options")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    PROCEDURE_TRANSACTION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    FIVE_GSM_CAUSE_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_PROTOCOL_CONFIGURATION_OPTIONS_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    pdu_session_identity: int
    procedure_transaction_identity: int
    message_type: _nas_5gsm_common_pb2.NasMessageType
    five_gsm_cause: _nas_5gsm_ies_pb2.FiveGsmCause
    extended_protocol_configuration_options: _nas_5gsm_ies_pb2.ExtendedProtocolConfigurationOptions
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., pdu_session_identity: _Optional[int] = ..., procedure_transaction_identity: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gsm_common_pb2.NasMessageType, str]] = ..., five_gsm_cause: _Optional[_Union[_nas_5gsm_ies_pb2.FiveGsmCause, _Mapping[_Any, _Any]]] = ..., extended_protocol_configuration_options: _Optional[_Union[_nas_5gsm_ies_pb2.ExtendedProtocolConfigurationOptions, _Mapping[_Any, _Any]]] = ...) -> None: ...

class PduSessionReleaseReject(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "pdu_session_identity", "procedure_transaction_identity", "message_type", "five_gsm_cause", "extended_protocol_configuration_options")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    PROCEDURE_TRANSACTION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    FIVE_GSM_CAUSE_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_PROTOCOL_CONFIGURATION_OPTIONS_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    pdu_session_identity: int
    procedure_transaction_identity: int
    message_type: _nas_5gsm_common_pb2.NasMessageType
    five_gsm_cause: _nas_5gsm_ies_pb2.FiveGsmCause
    extended_protocol_configuration_options: _nas_5gsm_ies_pb2.ExtendedProtocolConfigurationOptions
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., pdu_session_identity: _Optional[int] = ..., procedure_transaction_identity: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gsm_common_pb2.NasMessageType, str]] = ..., five_gsm_cause: _Optional[_Union[_nas_5gsm_ies_pb2.FiveGsmCause, _Mapping[_Any, _Any]]] = ..., extended_protocol_configuration_options: _Optional[_Union[_nas_5gsm_ies_pb2.ExtendedProtocolConfigurationOptions, _Mapping[_Any, _Any]]] = ...) -> None: ...

class PduSessionReleaseCommand(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "pdu_session_identity", "procedure_transaction_identity", "message_type", "five_gsm_cause", "back_off_timer_value", "eap_message", "five_gsm_congestion_re_attempt_indicator", "extended_protocol_configuration_options", "access_type", "service_level_aa_container", "alternative_s_nssai")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    PROCEDURE_TRANSACTION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    FIVE_GSM_CAUSE_FIELD_NUMBER: _ClassVar[int]
    BACK_OFF_TIMER_VALUE_FIELD_NUMBER: _ClassVar[int]
    EAP_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    FIVE_GSM_CONGESTION_RE_ATTEMPT_INDICATOR_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_PROTOCOL_CONFIGURATION_OPTIONS_FIELD_NUMBER: _ClassVar[int]
    ACCESS_TYPE_FIELD_NUMBER: _ClassVar[int]
    SERVICE_LEVEL_AA_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    ALTERNATIVE_S_NSSAI_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    pdu_session_identity: int
    procedure_transaction_identity: int
    message_type: _nas_5gsm_common_pb2.NasMessageType
    five_gsm_cause: _nas_5gsm_ies_pb2.FiveGsmCause
    back_off_timer_value: _nas_common_ies_pb2.GprsTimer3
    eap_message: _nas_common_ies_pb2.EapMessage
    five_gsm_congestion_re_attempt_indicator: _nas_5gsm_ies_pb2.FiveGsmCongestionReattemptIndicator
    extended_protocol_configuration_options: _nas_5gsm_ies_pb2.ExtendedProtocolConfigurationOptions
    access_type: _nas_common_ies_pb2.AccessType
    service_level_aa_container: _nas_5gsm_ies_pb2.ServiceLevelAaContainer
    alternative_s_nssai: _nas_common_ies_pb2.Snssai
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., pdu_session_identity: _Optional[int] = ..., procedure_transaction_identity: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gsm_common_pb2.NasMessageType, str]] = ..., five_gsm_cause: _Optional[_Union[_nas_5gsm_ies_pb2.FiveGsmCause, _Mapping[_Any, _Any]]] = ..., back_off_timer_value: _Optional[_Union[_nas_common_ies_pb2.GprsTimer3, _Mapping[_Any, _Any]]] = ..., eap_message: _Optional[_Union[_nas_common_ies_pb2.EapMessage, _Mapping[_Any, _Any]]] = ..., five_gsm_congestion_re_attempt_indicator: _Optional[_Union[_nas_5gsm_ies_pb2.FiveGsmCongestionReattemptIndicator, _Mapping[_Any, _Any]]] = ..., extended_protocol_configuration_options: _Optional[_Union[_nas_5gsm_ies_pb2.ExtendedProtocolConfigurationOptions, _Mapping[_Any, _Any]]] = ..., access_type: _Optional[_Union[_nas_common_ies_pb2.AccessType, _Mapping[_Any, _Any]]] = ..., service_level_aa_container: _Optional[_Union[_nas_5gsm_ies_pb2.ServiceLevelAaContainer, _Mapping[_Any, _Any]]] = ..., alternative_s_nssai: _Optional[_Union[_nas_common_ies_pb2.Snssai, _Mapping[_Any, _Any]]] = ...) -> None: ...

class PduSessionReleaseComplete(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "pdu_session_identity", "procedure_transaction_identity", "message_type", "five_gsm_cause", "extended_protocol_configuration_options")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    PROCEDURE_TRANSACTION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    FIVE_GSM_CAUSE_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_PROTOCOL_CONFIGURATION_OPTIONS_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    pdu_session_identity: int
    procedure_transaction_identity: int
    message_type: _nas_5gsm_common_pb2.NasMessageType
    five_gsm_cause: _nas_5gsm_ies_pb2.FiveGsmCause
    extended_protocol_configuration_options: _nas_5gsm_ies_pb2.ExtendedProtocolConfigurationOptions
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., pdu_session_identity: _Optional[int] = ..., procedure_transaction_identity: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gsm_common_pb2.NasMessageType, str]] = ..., five_gsm_cause: _Optional[_Union[_nas_5gsm_ies_pb2.FiveGsmCause, _Mapping[_Any, _Any]]] = ..., extended_protocol_configuration_options: _Optional[_Union[_nas_5gsm_ies_pb2.ExtendedProtocolConfigurationOptions, _Mapping[_Any, _Any]]] = ...) -> None: ...

class FiveGsmStatus(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "pdu_session_identity", "procedure_transaction_identity", "message_type", "five_gsm_cause")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    PROCEDURE_TRANSACTION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    FIVE_GSM_CAUSE_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    pdu_session_identity: int
    procedure_transaction_identity: int
    message_type: _nas_5gsm_common_pb2.NasMessageType
    five_gsm_cause: _nas_5gsm_ies_pb2.FiveGsmCause
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., pdu_session_identity: _Optional[int] = ..., procedure_transaction_identity: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gsm_common_pb2.NasMessageType, str]] = ..., five_gsm_cause: _Optional[_Union[_nas_5gsm_ies_pb2.FiveGsmCause, _Mapping[_Any, _Any]]] = ...) -> None: ...

class ServiceLevelAuthenticationCommand(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "pdu_session_identity", "procedure_transaction_identity", "message_type", "service_level_aa_container")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    PROCEDURE_TRANSACTION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    SERVICE_LEVEL_AA_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    pdu_session_identity: int
    procedure_transaction_identity: int
    message_type: _nas_5gsm_common_pb2.NasMessageType
    service_level_aa_container: _nas_5gsm_ies_pb2.ServiceLevelAaContainer
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., pdu_session_identity: _Optional[int] = ..., procedure_transaction_identity: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gsm_common_pb2.NasMessageType, str]] = ..., service_level_aa_container: _Optional[_Union[_nas_5gsm_ies_pb2.ServiceLevelAaContainer, _Mapping[_Any, _Any]]] = ...) -> None: ...

class ServiceLevelAuthenticationComplete(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "pdu_session_identity", "procedure_transaction_identity", "message_type", "service_level_aa_container")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    PROCEDURE_TRANSACTION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    SERVICE_LEVEL_AA_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    pdu_session_identity: int
    procedure_transaction_identity: int
    message_type: _nas_5gsm_common_pb2.NasMessageType
    service_level_aa_container: _nas_5gsm_ies_pb2.ServiceLevelAaContainer
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., pdu_session_identity: _Optional[int] = ..., procedure_transaction_identity: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gsm_common_pb2.NasMessageType, str]] = ..., service_level_aa_container: _Optional[_Union[_nas_5gsm_ies_pb2.ServiceLevelAaContainer, _Mapping[_Any, _Any]]] = ...) -> None: ...

class RemoteUeReport(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "pdu_session_identity", "procedure_transaction_identity", "message_type", "remote_ue_context_connected", "remote_ue_context_disconnected")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    PROCEDURE_TRANSACTION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    REMOTE_UE_CONTEXT_CONNECTED_FIELD_NUMBER: _ClassVar[int]
    REMOTE_UE_CONTEXT_DISCONNECTED_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    pdu_session_identity: int
    procedure_transaction_identity: int
    message_type: _nas_5gsm_common_pb2.NasMessageType
    remote_ue_context_connected: _nas_5gsm_ies_pb2.RemoteUeContextList
    remote_ue_context_disconnected: _nas_5gsm_ies_pb2.RemoteUeContextList
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., pdu_session_identity: _Optional[int] = ..., procedure_transaction_identity: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gsm_common_pb2.NasMessageType, str]] = ..., remote_ue_context_connected: _Optional[_Union[_nas_5gsm_ies_pb2.RemoteUeContextList, _Mapping[_Any, _Any]]] = ..., remote_ue_context_disconnected: _Optional[_Union[_nas_5gsm_ies_pb2.RemoteUeContextList, _Mapping[_Any, _Any]]] = ...) -> None: ...

class RemoteUeReportResponse(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "pdu_session_identity", "procedure_transaction_identity", "message_type")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    PROCEDURE_TRANSACTION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    pdu_session_identity: int
    procedure_transaction_identity: int
    message_type: _nas_5gsm_common_pb2.NasMessageType
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., pdu_session_identity: _Optional[int] = ..., procedure_transaction_identity: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gsm_common_pb2.NasMessageType, str]] = ...) -> None: ...
