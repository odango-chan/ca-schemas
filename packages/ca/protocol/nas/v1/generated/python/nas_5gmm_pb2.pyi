from nascodec.v1 import nas_options_pb2 as _nas_options_pb2
import nas_5gmm_common_pb2 as _nas_5gmm_common_pb2
import nas_5gsm_common_pb2 as _nas_5gsm_common_pb2
import nas_common_ies_pb2 as _nas_common_ies_pb2
import nas_5gsm_ies_pb2 as _nas_5gsm_ies_pb2
import nas_5gmm_ies_pb2 as _nas_5gmm_ies_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import Any as _Any, ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class AuthenticationRequest(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "ng_ksi", "spare_half_octet_2", "abba", "authentication_parameter_rand", "authentication_parameter_autn", "eap_message")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    NG_KSI_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_2_FIELD_NUMBER: _ClassVar[int]
    ABBA_FIELD_NUMBER: _ClassVar[int]
    AUTHENTICATION_PARAMETER_RAND_FIELD_NUMBER: _ClassVar[int]
    AUTHENTICATION_PARAMETER_AUTN_FIELD_NUMBER: _ClassVar[int]
    EAP_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    ng_ksi: _nas_5gmm_ies_pb2.NasKeySetIdentifier
    spare_half_octet_2: int
    abba: _nas_5gmm_ies_pb2.Abba
    authentication_parameter_rand: _nas_5gmm_ies_pb2.AuthenticationParameterRand
    authentication_parameter_autn: _nas_5gmm_ies_pb2.AuthenticationParameterAutn
    eap_message: _nas_common_ies_pb2.EapMessage
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., ng_ksi: _Optional[_Union[_nas_5gmm_ies_pb2.NasKeySetIdentifier, _Mapping[_Any, _Any]]] = ..., spare_half_octet_2: _Optional[int] = ..., abba: _Optional[_Union[_nas_5gmm_ies_pb2.Abba, _Mapping[_Any, _Any]]] = ..., authentication_parameter_rand: _Optional[_Union[_nas_5gmm_ies_pb2.AuthenticationParameterRand, _Mapping[_Any, _Any]]] = ..., authentication_parameter_autn: _Optional[_Union[_nas_5gmm_ies_pb2.AuthenticationParameterAutn, _Mapping[_Any, _Any]]] = ..., eap_message: _Optional[_Union[_nas_common_ies_pb2.EapMessage, _Mapping[_Any, _Any]]] = ...) -> None: ...

class AuthenticationResponse(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "authentication_response_parameter", "eap_message")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    AUTHENTICATION_RESPONSE_PARAMETER_FIELD_NUMBER: _ClassVar[int]
    EAP_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    authentication_response_parameter: _nas_5gmm_ies_pb2.AuthenticationResponseParameter
    eap_message: _nas_common_ies_pb2.EapMessage
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., authentication_response_parameter: _Optional[_Union[_nas_5gmm_ies_pb2.AuthenticationResponseParameter, _Mapping[_Any, _Any]]] = ..., eap_message: _Optional[_Union[_nas_common_ies_pb2.EapMessage, _Mapping[_Any, _Any]]] = ...) -> None: ...

class AuthenticationResult(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "ng_ksi", "spare_half_octet_2", "eap_message", "abba", "aun3_device_security_key")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    NG_KSI_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_2_FIELD_NUMBER: _ClassVar[int]
    EAP_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    ABBA_FIELD_NUMBER: _ClassVar[int]
    AUN3_DEVICE_SECURITY_KEY_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    ng_ksi: _nas_5gmm_ies_pb2.NasKeySetIdentifier
    spare_half_octet_2: int
    eap_message: _nas_common_ies_pb2.EapMessage
    abba: _nas_5gmm_ies_pb2.Abba
    aun3_device_security_key: _nas_5gmm_ies_pb2.Aun3DeviceSecurityKey
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., ng_ksi: _Optional[_Union[_nas_5gmm_ies_pb2.NasKeySetIdentifier, _Mapping[_Any, _Any]]] = ..., spare_half_octet_2: _Optional[int] = ..., eap_message: _Optional[_Union[_nas_common_ies_pb2.EapMessage, _Mapping[_Any, _Any]]] = ..., abba: _Optional[_Union[_nas_5gmm_ies_pb2.Abba, _Mapping[_Any, _Any]]] = ..., aun3_device_security_key: _Optional[_Union[_nas_5gmm_ies_pb2.Aun3DeviceSecurityKey, _Mapping[_Any, _Any]]] = ...) -> None: ...

class AuthenticationFailure(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "five_gmm_cause", "authentication_failure_parameter")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    FIVE_GMM_CAUSE_FIELD_NUMBER: _ClassVar[int]
    AUTHENTICATION_FAILURE_PARAMETER_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    five_gmm_cause: _nas_5gmm_ies_pb2.FiveGmmCause
    authentication_failure_parameter: _nas_5gmm_ies_pb2.AuthenticationFailureParameter
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., five_gmm_cause: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGmmCause, _Mapping[_Any, _Any]]] = ..., authentication_failure_parameter: _Optional[_Union[_nas_5gmm_ies_pb2.AuthenticationFailureParameter, _Mapping[_Any, _Any]]] = ...) -> None: ...

class AuthenticationReject(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "eap_message")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    EAP_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    eap_message: _nas_common_ies_pb2.EapMessage
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., eap_message: _Optional[_Union[_nas_common_ies_pb2.EapMessage, _Mapping[_Any, _Any]]] = ...) -> None: ...

class RegistrationRequest(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "five_gs_registration_type", "ng_ksi", "five_gs_mobile_identity", "non_current_native_nas_key_set_identifier", "five_gmm_capability", "ue_security_capability", "requested_nssai", "last_visited_registered_tai", "s1_ue_network_capability", "uplink_data_status", "pdu_session_status", "mico_indication", "ue_status", "additional_guti", "allowed_pdu_session_status", "ue_usage_setting", "requested_drx_parameters", "eps_nas_message_container", "ladn_indication", "payload_container_type", "payload_container", "network_slicing_indication", "five_gs_update_type", "mobile_station_classmark_2", "supported_codecs", "nas_message_container", "eps_bearer_context_status", "requested_extended_drx_parameters", "t3324_value", "ue_radio_capability_id", "requested_mapped_nssai", "additional_information_requested", "requested_wus_assistance_information", "n5gc_indication", "requested_nb_n1_mode_drx_parameters", "ue_request_type", "paging_restriction", "service_level_aa_container", "nid", "ue_determined_plmn_with_disaster_condition", "requested_peips_assistance_information", "requested_t3512_value", "unavailability_information", "non_3gpp_path_switching_information", "aun3_indication", "requested_lp_wusps_assistance_information")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    FIVE_GS_REGISTRATION_TYPE_FIELD_NUMBER: _ClassVar[int]
    NG_KSI_FIELD_NUMBER: _ClassVar[int]
    FIVE_GS_MOBILE_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    NON_CURRENT_NATIVE_NAS_KEY_SET_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    FIVE_GMM_CAPABILITY_FIELD_NUMBER: _ClassVar[int]
    UE_SECURITY_CAPABILITY_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_NSSAI_FIELD_NUMBER: _ClassVar[int]
    LAST_VISITED_REGISTERED_TAI_FIELD_NUMBER: _ClassVar[int]
    S1_UE_NETWORK_CAPABILITY_FIELD_NUMBER: _ClassVar[int]
    UPLINK_DATA_STATUS_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_STATUS_FIELD_NUMBER: _ClassVar[int]
    MICO_INDICATION_FIELD_NUMBER: _ClassVar[int]
    UE_STATUS_FIELD_NUMBER: _ClassVar[int]
    ADDITIONAL_GUTI_FIELD_NUMBER: _ClassVar[int]
    ALLOWED_PDU_SESSION_STATUS_FIELD_NUMBER: _ClassVar[int]
    UE_USAGE_SETTING_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_DRX_PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    EPS_NAS_MESSAGE_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    LADN_INDICATION_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_CONTAINER_TYPE_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    NETWORK_SLICING_INDICATION_FIELD_NUMBER: _ClassVar[int]
    FIVE_GS_UPDATE_TYPE_FIELD_NUMBER: _ClassVar[int]
    MOBILE_STATION_CLASSMARK_2_FIELD_NUMBER: _ClassVar[int]
    SUPPORTED_CODECS_FIELD_NUMBER: _ClassVar[int]
    NAS_MESSAGE_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    EPS_BEARER_CONTEXT_STATUS_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_EXTENDED_DRX_PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    T3324_VALUE_FIELD_NUMBER: _ClassVar[int]
    UE_RADIO_CAPABILITY_ID_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_MAPPED_NSSAI_FIELD_NUMBER: _ClassVar[int]
    ADDITIONAL_INFORMATION_REQUESTED_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_WUS_ASSISTANCE_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    N5GC_INDICATION_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_NB_N1_MODE_DRX_PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    UE_REQUEST_TYPE_FIELD_NUMBER: _ClassVar[int]
    PAGING_RESTRICTION_FIELD_NUMBER: _ClassVar[int]
    SERVICE_LEVEL_AA_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    NID_FIELD_NUMBER: _ClassVar[int]
    UE_DETERMINED_PLMN_WITH_DISASTER_CONDITION_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_PEIPS_ASSISTANCE_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_T3512_VALUE_FIELD_NUMBER: _ClassVar[int]
    UNAVAILABILITY_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    NON_3GPP_PATH_SWITCHING_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    AUN3_INDICATION_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_LP_WUSPS_ASSISTANCE_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    five_gs_registration_type: _nas_5gmm_ies_pb2.FiveGsRegistrationType
    ng_ksi: _nas_5gmm_ies_pb2.NasKeySetIdentifier
    five_gs_mobile_identity: _nas_5gmm_ies_pb2.FiveGsMobileIdentity
    non_current_native_nas_key_set_identifier: _nas_5gmm_ies_pb2.NasKeySetIdentifier
    five_gmm_capability: _nas_5gmm_ies_pb2.FiveGmmCapability
    ue_security_capability: _nas_5gmm_ies_pb2.UeSecurityCapability
    requested_nssai: _nas_5gmm_ies_pb2.Nssai
    last_visited_registered_tai: _nas_5gmm_ies_pb2.FiveGsTrackingAreaIdentity
    s1_ue_network_capability: _nas_5gmm_ies_pb2.S1UeNetworkCapability
    uplink_data_status: _nas_5gmm_ies_pb2.UplinkDataStatus
    pdu_session_status: _nas_5gmm_ies_pb2.PduSessionStatus
    mico_indication: _nas_5gmm_ies_pb2.MicoIndication
    ue_status: _nas_5gmm_ies_pb2.UeStatus
    additional_guti: _nas_5gmm_ies_pb2.FiveGsMobileIdentity
    allowed_pdu_session_status: _nas_5gmm_ies_pb2.AllowedPduSessionStatus
    ue_usage_setting: _nas_5gmm_ies_pb2.UeUsageSetting
    requested_drx_parameters: _nas_5gmm_ies_pb2.FiveGsDrxParameters
    eps_nas_message_container: _nas_5gmm_ies_pb2.EpsNasMessageContainer
    ladn_indication: _nas_5gmm_ies_pb2.LadnIndication
    payload_container_type: _nas_5gmm_ies_pb2.PayloadContainerType
    payload_container: _nas_5gmm_ies_pb2.PayloadContainer
    network_slicing_indication: _nas_5gmm_ies_pb2.NetworkSlicingIndication
    five_gs_update_type: _nas_5gmm_ies_pb2.FiveGsUpdateType
    mobile_station_classmark_2: _nas_5gmm_ies_pb2.MobileStationClassmark2
    supported_codecs: _nas_5gmm_ies_pb2.SupportedCodecList
    nas_message_container: _nas_5gmm_ies_pb2.NasMessageContainer
    eps_bearer_context_status: _nas_5gmm_ies_pb2.EpsBearerContextStatus
    requested_extended_drx_parameters: _nas_5gmm_ies_pb2.ExtendedDrxParameters
    t3324_value: _nas_common_ies_pb2.GprsTimer3
    ue_radio_capability_id: _nas_5gmm_ies_pb2.UeRadioCapabilityId
    requested_mapped_nssai: _nas_5gmm_ies_pb2.MappedNssai
    additional_information_requested: _nas_5gmm_ies_pb2.AdditionalInformationRequested
    requested_wus_assistance_information: _nas_5gmm_ies_pb2.WusAssistanceInformation
    n5gc_indication: _nas_5gmm_ies_pb2.N5gcIndication
    requested_nb_n1_mode_drx_parameters: _nas_5gmm_ies_pb2.NbN1ModeDrxParameters
    ue_request_type: _nas_5gmm_ies_pb2.UeRequestType
    paging_restriction: _nas_5gmm_ies_pb2.PagingRestriction
    service_level_aa_container: _nas_5gsm_ies_pb2.ServiceLevelAaContainer
    nid: _nas_5gmm_ies_pb2.Nid
    ue_determined_plmn_with_disaster_condition: _nas_5gmm_ies_pb2.PlmnIdentity
    requested_peips_assistance_information: _nas_5gmm_ies_pb2.PeipsAssistanceInformation
    requested_t3512_value: _nas_common_ies_pb2.GprsTimer3
    unavailability_information: _nas_common_ies_pb2.UnavailabilityInformation
    non_3gpp_path_switching_information: _nas_5gmm_ies_pb2.Non3gppPathSwitchingInformation
    aun3_indication: _nas_5gmm_ies_pb2.Aun3Indication
    requested_lp_wusps_assistance_information: _nas_5gmm_ies_pb2.LpWuspsAssistanceInformation
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., five_gs_registration_type: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsRegistrationType, _Mapping[_Any, _Any]]] = ..., ng_ksi: _Optional[_Union[_nas_5gmm_ies_pb2.NasKeySetIdentifier, _Mapping[_Any, _Any]]] = ..., five_gs_mobile_identity: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsMobileIdentity, _Mapping[_Any, _Any]]] = ..., non_current_native_nas_key_set_identifier: _Optional[_Union[_nas_5gmm_ies_pb2.NasKeySetIdentifier, _Mapping[_Any, _Any]]] = ..., five_gmm_capability: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGmmCapability, _Mapping[_Any, _Any]]] = ..., ue_security_capability: _Optional[_Union[_nas_5gmm_ies_pb2.UeSecurityCapability, _Mapping[_Any, _Any]]] = ..., requested_nssai: _Optional[_Union[_nas_5gmm_ies_pb2.Nssai, _Mapping[_Any, _Any]]] = ..., last_visited_registered_tai: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsTrackingAreaIdentity, _Mapping[_Any, _Any]]] = ..., s1_ue_network_capability: _Optional[_Union[_nas_5gmm_ies_pb2.S1UeNetworkCapability, _Mapping[_Any, _Any]]] = ..., uplink_data_status: _Optional[_Union[_nas_5gmm_ies_pb2.UplinkDataStatus, _Mapping[_Any, _Any]]] = ..., pdu_session_status: _Optional[_Union[_nas_5gmm_ies_pb2.PduSessionStatus, _Mapping[_Any, _Any]]] = ..., mico_indication: _Optional[_Union[_nas_5gmm_ies_pb2.MicoIndication, _Mapping[_Any, _Any]]] = ..., ue_status: _Optional[_Union[_nas_5gmm_ies_pb2.UeStatus, _Mapping[_Any, _Any]]] = ..., additional_guti: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsMobileIdentity, _Mapping[_Any, _Any]]] = ..., allowed_pdu_session_status: _Optional[_Union[_nas_5gmm_ies_pb2.AllowedPduSessionStatus, _Mapping[_Any, _Any]]] = ..., ue_usage_setting: _Optional[_Union[_nas_5gmm_ies_pb2.UeUsageSetting, _Mapping[_Any, _Any]]] = ..., requested_drx_parameters: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsDrxParameters, _Mapping[_Any, _Any]]] = ..., eps_nas_message_container: _Optional[_Union[_nas_5gmm_ies_pb2.EpsNasMessageContainer, _Mapping[_Any, _Any]]] = ..., ladn_indication: _Optional[_Union[_nas_5gmm_ies_pb2.LadnIndication, _Mapping[_Any, _Any]]] = ..., payload_container_type: _Optional[_Union[_nas_5gmm_ies_pb2.PayloadContainerType, _Mapping[_Any, _Any]]] = ..., payload_container: _Optional[_Union[_nas_5gmm_ies_pb2.PayloadContainer, _Mapping[_Any, _Any]]] = ..., network_slicing_indication: _Optional[_Union[_nas_5gmm_ies_pb2.NetworkSlicingIndication, _Mapping[_Any, _Any]]] = ..., five_gs_update_type: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsUpdateType, _Mapping[_Any, _Any]]] = ..., mobile_station_classmark_2: _Optional[_Union[_nas_5gmm_ies_pb2.MobileStationClassmark2, _Mapping[_Any, _Any]]] = ..., supported_codecs: _Optional[_Union[_nas_5gmm_ies_pb2.SupportedCodecList, _Mapping[_Any, _Any]]] = ..., nas_message_container: _Optional[_Union[_nas_5gmm_ies_pb2.NasMessageContainer, _Mapping[_Any, _Any]]] = ..., eps_bearer_context_status: _Optional[_Union[_nas_5gmm_ies_pb2.EpsBearerContextStatus, _Mapping[_Any, _Any]]] = ..., requested_extended_drx_parameters: _Optional[_Union[_nas_5gmm_ies_pb2.ExtendedDrxParameters, _Mapping[_Any, _Any]]] = ..., t3324_value: _Optional[_Union[_nas_common_ies_pb2.GprsTimer3, _Mapping[_Any, _Any]]] = ..., ue_radio_capability_id: _Optional[_Union[_nas_5gmm_ies_pb2.UeRadioCapabilityId, _Mapping[_Any, _Any]]] = ..., requested_mapped_nssai: _Optional[_Union[_nas_5gmm_ies_pb2.MappedNssai, _Mapping[_Any, _Any]]] = ..., additional_information_requested: _Optional[_Union[_nas_5gmm_ies_pb2.AdditionalInformationRequested, _Mapping[_Any, _Any]]] = ..., requested_wus_assistance_information: _Optional[_Union[_nas_5gmm_ies_pb2.WusAssistanceInformation, _Mapping[_Any, _Any]]] = ..., n5gc_indication: _Optional[_Union[_nas_5gmm_ies_pb2.N5gcIndication, _Mapping[_Any, _Any]]] = ..., requested_nb_n1_mode_drx_parameters: _Optional[_Union[_nas_5gmm_ies_pb2.NbN1ModeDrxParameters, _Mapping[_Any, _Any]]] = ..., ue_request_type: _Optional[_Union[_nas_5gmm_ies_pb2.UeRequestType, _Mapping[_Any, _Any]]] = ..., paging_restriction: _Optional[_Union[_nas_5gmm_ies_pb2.PagingRestriction, _Mapping[_Any, _Any]]] = ..., service_level_aa_container: _Optional[_Union[_nas_5gsm_ies_pb2.ServiceLevelAaContainer, _Mapping[_Any, _Any]]] = ..., nid: _Optional[_Union[_nas_5gmm_ies_pb2.Nid, _Mapping[_Any, _Any]]] = ..., ue_determined_plmn_with_disaster_condition: _Optional[_Union[_nas_5gmm_ies_pb2.PlmnIdentity, _Mapping[_Any, _Any]]] = ..., requested_peips_assistance_information: _Optional[_Union[_nas_5gmm_ies_pb2.PeipsAssistanceInformation, _Mapping[_Any, _Any]]] = ..., requested_t3512_value: _Optional[_Union[_nas_common_ies_pb2.GprsTimer3, _Mapping[_Any, _Any]]] = ..., unavailability_information: _Optional[_Union[_nas_common_ies_pb2.UnavailabilityInformation, _Mapping[_Any, _Any]]] = ..., non_3gpp_path_switching_information: _Optional[_Union[_nas_5gmm_ies_pb2.Non3gppPathSwitchingInformation, _Mapping[_Any, _Any]]] = ..., aun3_indication: _Optional[_Union[_nas_5gmm_ies_pb2.Aun3Indication, _Mapping[_Any, _Any]]] = ..., requested_lp_wusps_assistance_information: _Optional[_Union[_nas_5gmm_ies_pb2.LpWuspsAssistanceInformation, _Mapping[_Any, _Any]]] = ...) -> None: ...

class RegistrationAccept(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "five_gs_registration_result", "five_g_guti", "equivalent_plmns", "tai_list", "allowed_nssai", "rejected_nssai", "configured_nssai", "five_gs_network_feature_support", "pdu_session_status", "pdu_session_reactivation_result", "pdu_session_reactivation_result_error_cause", "ladn_information", "mico_indication", "network_slicing_indication", "service_area_list", "t3512_value", "non_3gpp_de_registration_timer_value", "t3502_value", "emergency_number_list", "extended_emergency_number_list", "sor_transparent_container", "eap_message", "nssai_inclusion_mode", "operator_defined_access_category_definitions", "negotiated_drx_parameters", "non_3gpp_nw_policies", "eps_bearer_context_status", "negotiated_extended_drx_parameters", "t3447_value", "t3448_value", "t3324_value", "ue_radio_capability_id", "ue_radio_capability_id_deletion_indication", "pending_nssai", "ciphering_key_data", "cag_information_list", "truncated_five_g_s_tmsi_configuration", "negotiated_wus_assistance_information", "negotiated_nb_n1_mode_drx_parameters", "extended_rejected_nssai", "service_level_aa_container", "negotiated_peips_assistance_information", "five_gs_additional_request_result", "nssrg_information", "disaster_roaming_wait_range", "disaster_return_wait_range", "list_of_plmns_to_be_used_in_disaster_condition", "forbidden_tais_for_the_list_of_five_gs_forbidden_tracking_areas_for_roaming", "forbidden_tais_for_the_list_of_five_gs_forbidden_tracking_areas_for_regional_provision_of_service", "extended_cag_information_list", "nsag_information", "equivalent_snpns", "nid", "registration_accept_type_6_ie_container", "ran_timing_synchronization", "alternative_nssai", "discontinuous_coverage_maximum_time_offset", "s_nssai_time_validity_information", "unavailability_configuration", "feature_authorization_indication", "on_demand_nssai", "access_technology_utilization_control", "negotiated_lp_wusps_assistance_information", "lp_wus_status")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    FIVE_GS_REGISTRATION_RESULT_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_GUTI_FIELD_NUMBER: _ClassVar[int]
    EQUIVALENT_PLMNS_FIELD_NUMBER: _ClassVar[int]
    TAI_LIST_FIELD_NUMBER: _ClassVar[int]
    ALLOWED_NSSAI_FIELD_NUMBER: _ClassVar[int]
    REJECTED_NSSAI_FIELD_NUMBER: _ClassVar[int]
    CONFIGURED_NSSAI_FIELD_NUMBER: _ClassVar[int]
    FIVE_GS_NETWORK_FEATURE_SUPPORT_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_STATUS_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_REACTIVATION_RESULT_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_REACTIVATION_RESULT_ERROR_CAUSE_FIELD_NUMBER: _ClassVar[int]
    LADN_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    MICO_INDICATION_FIELD_NUMBER: _ClassVar[int]
    NETWORK_SLICING_INDICATION_FIELD_NUMBER: _ClassVar[int]
    SERVICE_AREA_LIST_FIELD_NUMBER: _ClassVar[int]
    T3512_VALUE_FIELD_NUMBER: _ClassVar[int]
    NON_3GPP_DE_REGISTRATION_TIMER_VALUE_FIELD_NUMBER: _ClassVar[int]
    T3502_VALUE_FIELD_NUMBER: _ClassVar[int]
    EMERGENCY_NUMBER_LIST_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_EMERGENCY_NUMBER_LIST_FIELD_NUMBER: _ClassVar[int]
    SOR_TRANSPARENT_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    EAP_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    NSSAI_INCLUSION_MODE_FIELD_NUMBER: _ClassVar[int]
    OPERATOR_DEFINED_ACCESS_CATEGORY_DEFINITIONS_FIELD_NUMBER: _ClassVar[int]
    NEGOTIATED_DRX_PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    NON_3GPP_NW_POLICIES_FIELD_NUMBER: _ClassVar[int]
    EPS_BEARER_CONTEXT_STATUS_FIELD_NUMBER: _ClassVar[int]
    NEGOTIATED_EXTENDED_DRX_PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    T3447_VALUE_FIELD_NUMBER: _ClassVar[int]
    T3448_VALUE_FIELD_NUMBER: _ClassVar[int]
    T3324_VALUE_FIELD_NUMBER: _ClassVar[int]
    UE_RADIO_CAPABILITY_ID_FIELD_NUMBER: _ClassVar[int]
    UE_RADIO_CAPABILITY_ID_DELETION_INDICATION_FIELD_NUMBER: _ClassVar[int]
    PENDING_NSSAI_FIELD_NUMBER: _ClassVar[int]
    CIPHERING_KEY_DATA_FIELD_NUMBER: _ClassVar[int]
    CAG_INFORMATION_LIST_FIELD_NUMBER: _ClassVar[int]
    TRUNCATED_FIVE_G_S_TMSI_CONFIGURATION_FIELD_NUMBER: _ClassVar[int]
    NEGOTIATED_WUS_ASSISTANCE_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    NEGOTIATED_NB_N1_MODE_DRX_PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_REJECTED_NSSAI_FIELD_NUMBER: _ClassVar[int]
    SERVICE_LEVEL_AA_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    NEGOTIATED_PEIPS_ASSISTANCE_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    FIVE_GS_ADDITIONAL_REQUEST_RESULT_FIELD_NUMBER: _ClassVar[int]
    NSSRG_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    DISASTER_ROAMING_WAIT_RANGE_FIELD_NUMBER: _ClassVar[int]
    DISASTER_RETURN_WAIT_RANGE_FIELD_NUMBER: _ClassVar[int]
    LIST_OF_PLMNS_TO_BE_USED_IN_DISASTER_CONDITION_FIELD_NUMBER: _ClassVar[int]
    FORBIDDEN_TAIS_FOR_THE_LIST_OF_FIVE_GS_FORBIDDEN_TRACKING_AREAS_FOR_ROAMING_FIELD_NUMBER: _ClassVar[int]
    FORBIDDEN_TAIS_FOR_THE_LIST_OF_FIVE_GS_FORBIDDEN_TRACKING_AREAS_FOR_REGIONAL_PROVISION_OF_SERVICE_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_CAG_INFORMATION_LIST_FIELD_NUMBER: _ClassVar[int]
    NSAG_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    EQUIVALENT_SNPNS_FIELD_NUMBER: _ClassVar[int]
    NID_FIELD_NUMBER: _ClassVar[int]
    REGISTRATION_ACCEPT_TYPE_6_IE_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    RAN_TIMING_SYNCHRONIZATION_FIELD_NUMBER: _ClassVar[int]
    ALTERNATIVE_NSSAI_FIELD_NUMBER: _ClassVar[int]
    DISCONTINUOUS_COVERAGE_MAXIMUM_TIME_OFFSET_FIELD_NUMBER: _ClassVar[int]
    S_NSSAI_TIME_VALIDITY_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    UNAVAILABILITY_CONFIGURATION_FIELD_NUMBER: _ClassVar[int]
    FEATURE_AUTHORIZATION_INDICATION_FIELD_NUMBER: _ClassVar[int]
    ON_DEMAND_NSSAI_FIELD_NUMBER: _ClassVar[int]
    ACCESS_TECHNOLOGY_UTILIZATION_CONTROL_FIELD_NUMBER: _ClassVar[int]
    NEGOTIATED_LP_WUSPS_ASSISTANCE_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    LP_WUS_STATUS_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    five_gs_registration_result: _nas_5gmm_ies_pb2.FiveGsRegistrationResult
    five_g_guti: _nas_5gmm_ies_pb2.FiveGsMobileIdentity
    equivalent_plmns: _nas_5gmm_ies_pb2.PlmnList
    tai_list: _nas_5gmm_ies_pb2.FiveGsTrackingAreaIdentityList
    allowed_nssai: _nas_5gmm_ies_pb2.Nssai
    rejected_nssai: _nas_5gmm_ies_pb2.RejectedNssai
    configured_nssai: _nas_5gmm_ies_pb2.Nssai
    five_gs_network_feature_support: _nas_5gmm_ies_pb2.FiveGsNetworkFeatureSupport
    pdu_session_status: _nas_5gmm_ies_pb2.PduSessionStatus
    pdu_session_reactivation_result: _nas_5gmm_ies_pb2.PduSessionReactivationResult
    pdu_session_reactivation_result_error_cause: _nas_5gmm_ies_pb2.PduSessionReactivationResultErrorCause
    ladn_information: _nas_5gmm_ies_pb2.LadnInformation
    mico_indication: _nas_5gmm_ies_pb2.MicoIndication
    network_slicing_indication: _nas_5gmm_ies_pb2.NetworkSlicingIndication
    service_area_list: _nas_5gmm_ies_pb2.ServiceAreaList
    t3512_value: _nas_common_ies_pb2.GprsTimer3
    non_3gpp_de_registration_timer_value: _nas_common_ies_pb2.GprsTimer2
    t3502_value: _nas_common_ies_pb2.GprsTimer2
    emergency_number_list: _nas_5gmm_ies_pb2.EmergencyNumberList
    extended_emergency_number_list: _nas_5gmm_ies_pb2.ExtendedEmergencyNumberList
    sor_transparent_container: _nas_5gmm_ies_pb2.SorTransparentContainer
    eap_message: _nas_common_ies_pb2.EapMessage
    nssai_inclusion_mode: _nas_5gmm_ies_pb2.NssaiInclusionMode
    operator_defined_access_category_definitions: _nas_5gmm_ies_pb2.OperatorDefinedAccessCategoryDefinitions
    negotiated_drx_parameters: _nas_5gmm_ies_pb2.FiveGsDrxParameters
    non_3gpp_nw_policies: _nas_5gmm_ies_pb2.Non3gppNwProvidedPolicies
    eps_bearer_context_status: _nas_5gmm_ies_pb2.EpsBearerContextStatus
    negotiated_extended_drx_parameters: _nas_5gmm_ies_pb2.ExtendedDrxParameters
    t3447_value: _nas_common_ies_pb2.GprsTimer3
    t3448_value: _nas_common_ies_pb2.GprsTimer2
    t3324_value: _nas_common_ies_pb2.GprsTimer3
    ue_radio_capability_id: _nas_5gmm_ies_pb2.UeRadioCapabilityId
    ue_radio_capability_id_deletion_indication: _nas_5gmm_ies_pb2.UeRadioCapabilityIdDeletionIndication
    pending_nssai: _nas_5gmm_ies_pb2.Nssai
    ciphering_key_data: _nas_5gmm_ies_pb2.CipheringKeyData
    cag_information_list: _nas_5gmm_ies_pb2.CagInformationList
    truncated_five_g_s_tmsi_configuration: _nas_5gmm_ies_pb2.Truncated5gSTmsiConfiguration
    negotiated_wus_assistance_information: _nas_5gmm_ies_pb2.WusAssistanceInformation
    negotiated_nb_n1_mode_drx_parameters: _nas_5gmm_ies_pb2.NbN1ModeDrxParameters
    extended_rejected_nssai: _nas_5gmm_ies_pb2.ExtendedRejectedNssai
    service_level_aa_container: _nas_5gsm_ies_pb2.ServiceLevelAaContainer
    negotiated_peips_assistance_information: _nas_5gmm_ies_pb2.PeipsAssistanceInformation
    five_gs_additional_request_result: _nas_5gmm_ies_pb2.FiveGsAdditionalRequestResult
    nssrg_information: _nas_5gmm_ies_pb2.NssrgInformation
    disaster_roaming_wait_range: _nas_5gmm_ies_pb2.RegistrationWaitRange
    disaster_return_wait_range: _nas_5gmm_ies_pb2.RegistrationWaitRange
    list_of_plmns_to_be_used_in_disaster_condition: _nas_5gmm_ies_pb2.ListOfPlmnsToBeUsedInDisasterCondition
    forbidden_tais_for_the_list_of_five_gs_forbidden_tracking_areas_for_roaming: _nas_5gmm_ies_pb2.FiveGsTrackingAreaIdentityList
    forbidden_tais_for_the_list_of_five_gs_forbidden_tracking_areas_for_regional_provision_of_service: _nas_5gmm_ies_pb2.FiveGsTrackingAreaIdentityList
    extended_cag_information_list: _nas_5gmm_ies_pb2.ExtendedCagInformationList
    nsag_information: _nas_5gmm_ies_pb2.NsagInformation
    equivalent_snpns: _nas_5gmm_ies_pb2.SnpnList
    nid: _nas_5gmm_ies_pb2.Nid
    registration_accept_type_6_ie_container: _nas_5gmm_ies_pb2.Type6IeContainer
    ran_timing_synchronization: _nas_5gmm_ies_pb2.RanTimingSynchronization
    alternative_nssai: _nas_5gmm_ies_pb2.AlternativeNssai
    discontinuous_coverage_maximum_time_offset: _nas_common_ies_pb2.GprsTimer3
    s_nssai_time_validity_information: _nas_5gmm_ies_pb2.SnssaiTimeValidityInformation
    unavailability_configuration: _nas_common_ies_pb2.UnavailabilityConfiguration
    feature_authorization_indication: _nas_5gmm_ies_pb2.FeatureAuthorizationIndication
    on_demand_nssai: _nas_5gmm_ies_pb2.OnDemandNssai
    access_technology_utilization_control: _nas_5gmm_ies_pb2.AccessTechnologyUtilizationControl
    negotiated_lp_wusps_assistance_information: _nas_5gmm_ies_pb2.LpWuspsAssistanceInformation
    lp_wus_status: _nas_5gmm_ies_pb2.LpWusStatus
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., five_gs_registration_result: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsRegistrationResult, _Mapping[_Any, _Any]]] = ..., five_g_guti: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsMobileIdentity, _Mapping[_Any, _Any]]] = ..., equivalent_plmns: _Optional[_Union[_nas_5gmm_ies_pb2.PlmnList, _Mapping[_Any, _Any]]] = ..., tai_list: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsTrackingAreaIdentityList, _Mapping[_Any, _Any]]] = ..., allowed_nssai: _Optional[_Union[_nas_5gmm_ies_pb2.Nssai, _Mapping[_Any, _Any]]] = ..., rejected_nssai: _Optional[_Union[_nas_5gmm_ies_pb2.RejectedNssai, _Mapping[_Any, _Any]]] = ..., configured_nssai: _Optional[_Union[_nas_5gmm_ies_pb2.Nssai, _Mapping[_Any, _Any]]] = ..., five_gs_network_feature_support: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsNetworkFeatureSupport, _Mapping[_Any, _Any]]] = ..., pdu_session_status: _Optional[_Union[_nas_5gmm_ies_pb2.PduSessionStatus, _Mapping[_Any, _Any]]] = ..., pdu_session_reactivation_result: _Optional[_Union[_nas_5gmm_ies_pb2.PduSessionReactivationResult, _Mapping[_Any, _Any]]] = ..., pdu_session_reactivation_result_error_cause: _Optional[_Union[_nas_5gmm_ies_pb2.PduSessionReactivationResultErrorCause, _Mapping[_Any, _Any]]] = ..., ladn_information: _Optional[_Union[_nas_5gmm_ies_pb2.LadnInformation, _Mapping[_Any, _Any]]] = ..., mico_indication: _Optional[_Union[_nas_5gmm_ies_pb2.MicoIndication, _Mapping[_Any, _Any]]] = ..., network_slicing_indication: _Optional[_Union[_nas_5gmm_ies_pb2.NetworkSlicingIndication, _Mapping[_Any, _Any]]] = ..., service_area_list: _Optional[_Union[_nas_5gmm_ies_pb2.ServiceAreaList, _Mapping[_Any, _Any]]] = ..., t3512_value: _Optional[_Union[_nas_common_ies_pb2.GprsTimer3, _Mapping[_Any, _Any]]] = ..., non_3gpp_de_registration_timer_value: _Optional[_Union[_nas_common_ies_pb2.GprsTimer2, _Mapping[_Any, _Any]]] = ..., t3502_value: _Optional[_Union[_nas_common_ies_pb2.GprsTimer2, _Mapping[_Any, _Any]]] = ..., emergency_number_list: _Optional[_Union[_nas_5gmm_ies_pb2.EmergencyNumberList, _Mapping[_Any, _Any]]] = ..., extended_emergency_number_list: _Optional[_Union[_nas_5gmm_ies_pb2.ExtendedEmergencyNumberList, _Mapping[_Any, _Any]]] = ..., sor_transparent_container: _Optional[_Union[_nas_5gmm_ies_pb2.SorTransparentContainer, _Mapping[_Any, _Any]]] = ..., eap_message: _Optional[_Union[_nas_common_ies_pb2.EapMessage, _Mapping[_Any, _Any]]] = ..., nssai_inclusion_mode: _Optional[_Union[_nas_5gmm_ies_pb2.NssaiInclusionMode, _Mapping[_Any, _Any]]] = ..., operator_defined_access_category_definitions: _Optional[_Union[_nas_5gmm_ies_pb2.OperatorDefinedAccessCategoryDefinitions, _Mapping[_Any, _Any]]] = ..., negotiated_drx_parameters: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsDrxParameters, _Mapping[_Any, _Any]]] = ..., non_3gpp_nw_policies: _Optional[_Union[_nas_5gmm_ies_pb2.Non3gppNwProvidedPolicies, _Mapping[_Any, _Any]]] = ..., eps_bearer_context_status: _Optional[_Union[_nas_5gmm_ies_pb2.EpsBearerContextStatus, _Mapping[_Any, _Any]]] = ..., negotiated_extended_drx_parameters: _Optional[_Union[_nas_5gmm_ies_pb2.ExtendedDrxParameters, _Mapping[_Any, _Any]]] = ..., t3447_value: _Optional[_Union[_nas_common_ies_pb2.GprsTimer3, _Mapping[_Any, _Any]]] = ..., t3448_value: _Optional[_Union[_nas_common_ies_pb2.GprsTimer2, _Mapping[_Any, _Any]]] = ..., t3324_value: _Optional[_Union[_nas_common_ies_pb2.GprsTimer3, _Mapping[_Any, _Any]]] = ..., ue_radio_capability_id: _Optional[_Union[_nas_5gmm_ies_pb2.UeRadioCapabilityId, _Mapping[_Any, _Any]]] = ..., ue_radio_capability_id_deletion_indication: _Optional[_Union[_nas_5gmm_ies_pb2.UeRadioCapabilityIdDeletionIndication, _Mapping[_Any, _Any]]] = ..., pending_nssai: _Optional[_Union[_nas_5gmm_ies_pb2.Nssai, _Mapping[_Any, _Any]]] = ..., ciphering_key_data: _Optional[_Union[_nas_5gmm_ies_pb2.CipheringKeyData, _Mapping[_Any, _Any]]] = ..., cag_information_list: _Optional[_Union[_nas_5gmm_ies_pb2.CagInformationList, _Mapping[_Any, _Any]]] = ..., truncated_five_g_s_tmsi_configuration: _Optional[_Union[_nas_5gmm_ies_pb2.Truncated5gSTmsiConfiguration, _Mapping[_Any, _Any]]] = ..., negotiated_wus_assistance_information: _Optional[_Union[_nas_5gmm_ies_pb2.WusAssistanceInformation, _Mapping[_Any, _Any]]] = ..., negotiated_nb_n1_mode_drx_parameters: _Optional[_Union[_nas_5gmm_ies_pb2.NbN1ModeDrxParameters, _Mapping[_Any, _Any]]] = ..., extended_rejected_nssai: _Optional[_Union[_nas_5gmm_ies_pb2.ExtendedRejectedNssai, _Mapping[_Any, _Any]]] = ..., service_level_aa_container: _Optional[_Union[_nas_5gsm_ies_pb2.ServiceLevelAaContainer, _Mapping[_Any, _Any]]] = ..., negotiated_peips_assistance_information: _Optional[_Union[_nas_5gmm_ies_pb2.PeipsAssistanceInformation, _Mapping[_Any, _Any]]] = ..., five_gs_additional_request_result: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsAdditionalRequestResult, _Mapping[_Any, _Any]]] = ..., nssrg_information: _Optional[_Union[_nas_5gmm_ies_pb2.NssrgInformation, _Mapping[_Any, _Any]]] = ..., disaster_roaming_wait_range: _Optional[_Union[_nas_5gmm_ies_pb2.RegistrationWaitRange, _Mapping[_Any, _Any]]] = ..., disaster_return_wait_range: _Optional[_Union[_nas_5gmm_ies_pb2.RegistrationWaitRange, _Mapping[_Any, _Any]]] = ..., list_of_plmns_to_be_used_in_disaster_condition: _Optional[_Union[_nas_5gmm_ies_pb2.ListOfPlmnsToBeUsedInDisasterCondition, _Mapping[_Any, _Any]]] = ..., forbidden_tais_for_the_list_of_five_gs_forbidden_tracking_areas_for_roaming: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsTrackingAreaIdentityList, _Mapping[_Any, _Any]]] = ..., forbidden_tais_for_the_list_of_five_gs_forbidden_tracking_areas_for_regional_provision_of_service: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsTrackingAreaIdentityList, _Mapping[_Any, _Any]]] = ..., extended_cag_information_list: _Optional[_Union[_nas_5gmm_ies_pb2.ExtendedCagInformationList, _Mapping[_Any, _Any]]] = ..., nsag_information: _Optional[_Union[_nas_5gmm_ies_pb2.NsagInformation, _Mapping[_Any, _Any]]] = ..., equivalent_snpns: _Optional[_Union[_nas_5gmm_ies_pb2.SnpnList, _Mapping[_Any, _Any]]] = ..., nid: _Optional[_Union[_nas_5gmm_ies_pb2.Nid, _Mapping[_Any, _Any]]] = ..., registration_accept_type_6_ie_container: _Optional[_Union[_nas_5gmm_ies_pb2.Type6IeContainer, _Mapping[_Any, _Any]]] = ..., ran_timing_synchronization: _Optional[_Union[_nas_5gmm_ies_pb2.RanTimingSynchronization, _Mapping[_Any, _Any]]] = ..., alternative_nssai: _Optional[_Union[_nas_5gmm_ies_pb2.AlternativeNssai, _Mapping[_Any, _Any]]] = ..., discontinuous_coverage_maximum_time_offset: _Optional[_Union[_nas_common_ies_pb2.GprsTimer3, _Mapping[_Any, _Any]]] = ..., s_nssai_time_validity_information: _Optional[_Union[_nas_5gmm_ies_pb2.SnssaiTimeValidityInformation, _Mapping[_Any, _Any]]] = ..., unavailability_configuration: _Optional[_Union[_nas_common_ies_pb2.UnavailabilityConfiguration, _Mapping[_Any, _Any]]] = ..., feature_authorization_indication: _Optional[_Union[_nas_5gmm_ies_pb2.FeatureAuthorizationIndication, _Mapping[_Any, _Any]]] = ..., on_demand_nssai: _Optional[_Union[_nas_5gmm_ies_pb2.OnDemandNssai, _Mapping[_Any, _Any]]] = ..., access_technology_utilization_control: _Optional[_Union[_nas_5gmm_ies_pb2.AccessTechnologyUtilizationControl, _Mapping[_Any, _Any]]] = ..., negotiated_lp_wusps_assistance_information: _Optional[_Union[_nas_5gmm_ies_pb2.LpWuspsAssistanceInformation, _Mapping[_Any, _Any]]] = ..., lp_wus_status: _Optional[_Union[_nas_5gmm_ies_pb2.LpWusStatus, _Mapping[_Any, _Any]]] = ...) -> None: ...

class RegistrationComplete(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "sor_transparent_container")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    SOR_TRANSPARENT_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    sor_transparent_container: _nas_5gmm_ies_pb2.SorTransparentContainer
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., sor_transparent_container: _Optional[_Union[_nas_5gmm_ies_pb2.SorTransparentContainer, _Mapping[_Any, _Any]]] = ...) -> None: ...

class RegistrationReject(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "five_gmm_cause", "t3346_value", "t3502_value", "eap_message", "rejected_nssai", "cag_information_list", "extended_rejected_nssai", "disaster_return_wait_range", "extended_cag_information_list", "lower_bound_timer_value", "forbidden_tais_for_the_list_of_five_gs_forbidden_tracking_areas_for_roaming", "forbidden_tais_for_the_list_of_five_gs_forbidden_tracking_areas_for_regional_provision_of_service", "n3iwf_identifier", "tnan_information", "extended_five_gmm_cause", "access_technology_utilization_control")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    FIVE_GMM_CAUSE_FIELD_NUMBER: _ClassVar[int]
    T3346_VALUE_FIELD_NUMBER: _ClassVar[int]
    T3502_VALUE_FIELD_NUMBER: _ClassVar[int]
    EAP_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    REJECTED_NSSAI_FIELD_NUMBER: _ClassVar[int]
    CAG_INFORMATION_LIST_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_REJECTED_NSSAI_FIELD_NUMBER: _ClassVar[int]
    DISASTER_RETURN_WAIT_RANGE_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_CAG_INFORMATION_LIST_FIELD_NUMBER: _ClassVar[int]
    LOWER_BOUND_TIMER_VALUE_FIELD_NUMBER: _ClassVar[int]
    FORBIDDEN_TAIS_FOR_THE_LIST_OF_FIVE_GS_FORBIDDEN_TRACKING_AREAS_FOR_ROAMING_FIELD_NUMBER: _ClassVar[int]
    FORBIDDEN_TAIS_FOR_THE_LIST_OF_FIVE_GS_FORBIDDEN_TRACKING_AREAS_FOR_REGIONAL_PROVISION_OF_SERVICE_FIELD_NUMBER: _ClassVar[int]
    N3IWF_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    TNAN_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_FIVE_GMM_CAUSE_FIELD_NUMBER: _ClassVar[int]
    ACCESS_TECHNOLOGY_UTILIZATION_CONTROL_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    five_gmm_cause: _nas_5gmm_ies_pb2.FiveGmmCause
    t3346_value: _nas_common_ies_pb2.GprsTimer2
    t3502_value: _nas_common_ies_pb2.GprsTimer2
    eap_message: _nas_common_ies_pb2.EapMessage
    rejected_nssai: _nas_5gmm_ies_pb2.RejectedNssai
    cag_information_list: _nas_5gmm_ies_pb2.CagInformationList
    extended_rejected_nssai: _nas_5gmm_ies_pb2.ExtendedRejectedNssai
    disaster_return_wait_range: _nas_5gmm_ies_pb2.RegistrationWaitRange
    extended_cag_information_list: _nas_5gmm_ies_pb2.ExtendedCagInformationList
    lower_bound_timer_value: _nas_common_ies_pb2.GprsTimer3
    forbidden_tais_for_the_list_of_five_gs_forbidden_tracking_areas_for_roaming: _nas_5gmm_ies_pb2.FiveGsTrackingAreaIdentityList
    forbidden_tais_for_the_list_of_five_gs_forbidden_tracking_areas_for_regional_provision_of_service: _nas_5gmm_ies_pb2.FiveGsTrackingAreaIdentityList
    n3iwf_identifier: _nas_5gmm_ies_pb2.N3iwfIdentifier
    tnan_information: _nas_5gmm_ies_pb2.TnanInformation
    extended_five_gmm_cause: _nas_5gmm_ies_pb2.ExtendedFiveGmmCause
    access_technology_utilization_control: _nas_5gmm_ies_pb2.AccessTechnologyUtilizationControl
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., five_gmm_cause: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGmmCause, _Mapping[_Any, _Any]]] = ..., t3346_value: _Optional[_Union[_nas_common_ies_pb2.GprsTimer2, _Mapping[_Any, _Any]]] = ..., t3502_value: _Optional[_Union[_nas_common_ies_pb2.GprsTimer2, _Mapping[_Any, _Any]]] = ..., eap_message: _Optional[_Union[_nas_common_ies_pb2.EapMessage, _Mapping[_Any, _Any]]] = ..., rejected_nssai: _Optional[_Union[_nas_5gmm_ies_pb2.RejectedNssai, _Mapping[_Any, _Any]]] = ..., cag_information_list: _Optional[_Union[_nas_5gmm_ies_pb2.CagInformationList, _Mapping[_Any, _Any]]] = ..., extended_rejected_nssai: _Optional[_Union[_nas_5gmm_ies_pb2.ExtendedRejectedNssai, _Mapping[_Any, _Any]]] = ..., disaster_return_wait_range: _Optional[_Union[_nas_5gmm_ies_pb2.RegistrationWaitRange, _Mapping[_Any, _Any]]] = ..., extended_cag_information_list: _Optional[_Union[_nas_5gmm_ies_pb2.ExtendedCagInformationList, _Mapping[_Any, _Any]]] = ..., lower_bound_timer_value: _Optional[_Union[_nas_common_ies_pb2.GprsTimer3, _Mapping[_Any, _Any]]] = ..., forbidden_tais_for_the_list_of_five_gs_forbidden_tracking_areas_for_roaming: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsTrackingAreaIdentityList, _Mapping[_Any, _Any]]] = ..., forbidden_tais_for_the_list_of_five_gs_forbidden_tracking_areas_for_regional_provision_of_service: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsTrackingAreaIdentityList, _Mapping[_Any, _Any]]] = ..., n3iwf_identifier: _Optional[_Union[_nas_5gmm_ies_pb2.N3iwfIdentifier, _Mapping[_Any, _Any]]] = ..., tnan_information: _Optional[_Union[_nas_5gmm_ies_pb2.TnanInformation, _Mapping[_Any, _Any]]] = ..., extended_five_gmm_cause: _Optional[_Union[_nas_5gmm_ies_pb2.ExtendedFiveGmmCause, _Mapping[_Any, _Any]]] = ..., access_technology_utilization_control: _Optional[_Union[_nas_5gmm_ies_pb2.AccessTechnologyUtilizationControl, _Mapping[_Any, _Any]]] = ...) -> None: ...

class UlNasTransport(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "payload_container_type", "spare_half_octet_2", "payload_container", "pdu_session_id", "old_pdu_session_id", "request_type", "s_nssai", "dnn", "additional_information", "ma_pdu_session_information", "release_assistance_indication", "non_3gpp_access_path_switching_indication", "alternative_s_nssai", "payload_container_information")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_CONTAINER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_2_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    OLD_PDU_SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    REQUEST_TYPE_FIELD_NUMBER: _ClassVar[int]
    S_NSSAI_FIELD_NUMBER: _ClassVar[int]
    DNN_FIELD_NUMBER: _ClassVar[int]
    ADDITIONAL_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    MA_PDU_SESSION_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    RELEASE_ASSISTANCE_INDICATION_FIELD_NUMBER: _ClassVar[int]
    NON_3GPP_ACCESS_PATH_SWITCHING_INDICATION_FIELD_NUMBER: _ClassVar[int]
    ALTERNATIVE_S_NSSAI_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_CONTAINER_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    payload_container_type: _nas_5gmm_ies_pb2.PayloadContainerType
    spare_half_octet_2: int
    payload_container: _nas_5gmm_ies_pb2.PayloadContainer
    pdu_session_id: _nas_5gmm_ies_pb2.PduSessionIdentity2
    old_pdu_session_id: _nas_5gmm_ies_pb2.PduSessionIdentity2
    request_type: _nas_5gmm_ies_pb2.RequestType
    s_nssai: _nas_common_ies_pb2.Snssai
    dnn: _nas_common_ies_pb2.Dnn
    additional_information: _nas_common_ies_pb2.AdditionalInformation
    ma_pdu_session_information: _nas_5gmm_ies_pb2.MaPduSessionInformation
    release_assistance_indication: _nas_5gmm_ies_pb2.ReleaseAssistanceIndication
    non_3gpp_access_path_switching_indication: _nas_5gmm_ies_pb2.Non3gppAccessPathSwitchingIndication
    alternative_s_nssai: _nas_common_ies_pb2.Snssai
    payload_container_information: _nas_5gmm_ies_pb2.PayloadContainerInformation
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., payload_container_type: _Optional[_Union[_nas_5gmm_ies_pb2.PayloadContainerType, _Mapping[_Any, _Any]]] = ..., spare_half_octet_2: _Optional[int] = ..., payload_container: _Optional[_Union[_nas_5gmm_ies_pb2.PayloadContainer, _Mapping[_Any, _Any]]] = ..., pdu_session_id: _Optional[_Union[_nas_5gmm_ies_pb2.PduSessionIdentity2, _Mapping[_Any, _Any]]] = ..., old_pdu_session_id: _Optional[_Union[_nas_5gmm_ies_pb2.PduSessionIdentity2, _Mapping[_Any, _Any]]] = ..., request_type: _Optional[_Union[_nas_5gmm_ies_pb2.RequestType, _Mapping[_Any, _Any]]] = ..., s_nssai: _Optional[_Union[_nas_common_ies_pb2.Snssai, _Mapping[_Any, _Any]]] = ..., dnn: _Optional[_Union[_nas_common_ies_pb2.Dnn, _Mapping[_Any, _Any]]] = ..., additional_information: _Optional[_Union[_nas_common_ies_pb2.AdditionalInformation, _Mapping[_Any, _Any]]] = ..., ma_pdu_session_information: _Optional[_Union[_nas_5gmm_ies_pb2.MaPduSessionInformation, _Mapping[_Any, _Any]]] = ..., release_assistance_indication: _Optional[_Union[_nas_5gmm_ies_pb2.ReleaseAssistanceIndication, _Mapping[_Any, _Any]]] = ..., non_3gpp_access_path_switching_indication: _Optional[_Union[_nas_5gmm_ies_pb2.Non3gppAccessPathSwitchingIndication, _Mapping[_Any, _Any]]] = ..., alternative_s_nssai: _Optional[_Union[_nas_common_ies_pb2.Snssai, _Mapping[_Any, _Any]]] = ..., payload_container_information: _Optional[_Union[_nas_5gmm_ies_pb2.PayloadContainerInformation, _Mapping[_Any, _Any]]] = ...) -> None: ...

class DlNasTransport(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "payload_container_type", "spare_half_octet_2", "payload_container", "pdu_session_id", "additional_information", "five_gmm_cause", "back_off_timer_value", "lower_bound_timer_value")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_CONTAINER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_2_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    ADDITIONAL_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    FIVE_GMM_CAUSE_FIELD_NUMBER: _ClassVar[int]
    BACK_OFF_TIMER_VALUE_FIELD_NUMBER: _ClassVar[int]
    LOWER_BOUND_TIMER_VALUE_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    payload_container_type: _nas_5gmm_ies_pb2.PayloadContainerType
    spare_half_octet_2: int
    payload_container: _nas_5gmm_ies_pb2.PayloadContainer
    pdu_session_id: _nas_5gmm_ies_pb2.PduSessionIdentity2
    additional_information: _nas_common_ies_pb2.AdditionalInformation
    five_gmm_cause: _nas_5gmm_ies_pb2.FiveGmmCause
    back_off_timer_value: _nas_common_ies_pb2.GprsTimer3
    lower_bound_timer_value: _nas_common_ies_pb2.GprsTimer3
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., payload_container_type: _Optional[_Union[_nas_5gmm_ies_pb2.PayloadContainerType, _Mapping[_Any, _Any]]] = ..., spare_half_octet_2: _Optional[int] = ..., payload_container: _Optional[_Union[_nas_5gmm_ies_pb2.PayloadContainer, _Mapping[_Any, _Any]]] = ..., pdu_session_id: _Optional[_Union[_nas_5gmm_ies_pb2.PduSessionIdentity2, _Mapping[_Any, _Any]]] = ..., additional_information: _Optional[_Union[_nas_common_ies_pb2.AdditionalInformation, _Mapping[_Any, _Any]]] = ..., five_gmm_cause: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGmmCause, _Mapping[_Any, _Any]]] = ..., back_off_timer_value: _Optional[_Union[_nas_common_ies_pb2.GprsTimer3, _Mapping[_Any, _Any]]] = ..., lower_bound_timer_value: _Optional[_Union[_nas_common_ies_pb2.GprsTimer3, _Mapping[_Any, _Any]]] = ...) -> None: ...

class DeregistrationRequestUeOriginating(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "de_registration_type", "ng_ksi", "five_gs_mobile_identity", "unavailability_information", "nas_message_container")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    DE_REGISTRATION_TYPE_FIELD_NUMBER: _ClassVar[int]
    NG_KSI_FIELD_NUMBER: _ClassVar[int]
    FIVE_GS_MOBILE_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    UNAVAILABILITY_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    NAS_MESSAGE_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    de_registration_type: _nas_5gmm_ies_pb2.DeRegistrationType
    ng_ksi: _nas_5gmm_ies_pb2.NasKeySetIdentifier
    five_gs_mobile_identity: _nas_5gmm_ies_pb2.FiveGsMobileIdentity
    unavailability_information: _nas_common_ies_pb2.UnavailabilityInformation
    nas_message_container: _nas_5gmm_ies_pb2.NasMessageContainer
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., de_registration_type: _Optional[_Union[_nas_5gmm_ies_pb2.DeRegistrationType, _Mapping[_Any, _Any]]] = ..., ng_ksi: _Optional[_Union[_nas_5gmm_ies_pb2.NasKeySetIdentifier, _Mapping[_Any, _Any]]] = ..., five_gs_mobile_identity: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsMobileIdentity, _Mapping[_Any, _Any]]] = ..., unavailability_information: _Optional[_Union[_nas_common_ies_pb2.UnavailabilityInformation, _Mapping[_Any, _Any]]] = ..., nas_message_container: _Optional[_Union[_nas_5gmm_ies_pb2.NasMessageContainer, _Mapping[_Any, _Any]]] = ...) -> None: ...

class DeregistrationAcceptUeOriginating(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ...) -> None: ...

class DeregistrationRequestUeTerminated(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "de_registration_type", "spare_half_octet_2", "five_gmm_cause", "t3346_value", "rejected_nssai", "cag_information_list", "extended_rejected_nssai", "disaster_return_wait_range", "extended_cag_information_list", "lower_bound_timer_value", "forbidden_tais_for_the_list_of_five_gs_forbidden_tracking_areas_for_roaming", "forbidden_tais_for_the_list_of_five_gs_forbidden_tracking_areas_for_regional_provision_of_service", "access_technology_utilization_control")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    DE_REGISTRATION_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_2_FIELD_NUMBER: _ClassVar[int]
    FIVE_GMM_CAUSE_FIELD_NUMBER: _ClassVar[int]
    T3346_VALUE_FIELD_NUMBER: _ClassVar[int]
    REJECTED_NSSAI_FIELD_NUMBER: _ClassVar[int]
    CAG_INFORMATION_LIST_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_REJECTED_NSSAI_FIELD_NUMBER: _ClassVar[int]
    DISASTER_RETURN_WAIT_RANGE_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_CAG_INFORMATION_LIST_FIELD_NUMBER: _ClassVar[int]
    LOWER_BOUND_TIMER_VALUE_FIELD_NUMBER: _ClassVar[int]
    FORBIDDEN_TAIS_FOR_THE_LIST_OF_FIVE_GS_FORBIDDEN_TRACKING_AREAS_FOR_ROAMING_FIELD_NUMBER: _ClassVar[int]
    FORBIDDEN_TAIS_FOR_THE_LIST_OF_FIVE_GS_FORBIDDEN_TRACKING_AREAS_FOR_REGIONAL_PROVISION_OF_SERVICE_FIELD_NUMBER: _ClassVar[int]
    ACCESS_TECHNOLOGY_UTILIZATION_CONTROL_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    de_registration_type: _nas_5gmm_ies_pb2.DeRegistrationType
    spare_half_octet_2: int
    five_gmm_cause: _nas_5gmm_ies_pb2.FiveGmmCause
    t3346_value: _nas_common_ies_pb2.GprsTimer2
    rejected_nssai: _nas_5gmm_ies_pb2.RejectedNssai
    cag_information_list: _nas_5gmm_ies_pb2.CagInformationList
    extended_rejected_nssai: _nas_5gmm_ies_pb2.ExtendedRejectedNssai
    disaster_return_wait_range: _nas_5gmm_ies_pb2.RegistrationWaitRange
    extended_cag_information_list: _nas_5gmm_ies_pb2.ExtendedCagInformationList
    lower_bound_timer_value: _nas_common_ies_pb2.GprsTimer3
    forbidden_tais_for_the_list_of_five_gs_forbidden_tracking_areas_for_roaming: _nas_5gmm_ies_pb2.FiveGsTrackingAreaIdentityList
    forbidden_tais_for_the_list_of_five_gs_forbidden_tracking_areas_for_regional_provision_of_service: _nas_5gmm_ies_pb2.FiveGsTrackingAreaIdentityList
    access_technology_utilization_control: _nas_5gmm_ies_pb2.AccessTechnologyUtilizationControl
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., de_registration_type: _Optional[_Union[_nas_5gmm_ies_pb2.DeRegistrationType, _Mapping[_Any, _Any]]] = ..., spare_half_octet_2: _Optional[int] = ..., five_gmm_cause: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGmmCause, _Mapping[_Any, _Any]]] = ..., t3346_value: _Optional[_Union[_nas_common_ies_pb2.GprsTimer2, _Mapping[_Any, _Any]]] = ..., rejected_nssai: _Optional[_Union[_nas_5gmm_ies_pb2.RejectedNssai, _Mapping[_Any, _Any]]] = ..., cag_information_list: _Optional[_Union[_nas_5gmm_ies_pb2.CagInformationList, _Mapping[_Any, _Any]]] = ..., extended_rejected_nssai: _Optional[_Union[_nas_5gmm_ies_pb2.ExtendedRejectedNssai, _Mapping[_Any, _Any]]] = ..., disaster_return_wait_range: _Optional[_Union[_nas_5gmm_ies_pb2.RegistrationWaitRange, _Mapping[_Any, _Any]]] = ..., extended_cag_information_list: _Optional[_Union[_nas_5gmm_ies_pb2.ExtendedCagInformationList, _Mapping[_Any, _Any]]] = ..., lower_bound_timer_value: _Optional[_Union[_nas_common_ies_pb2.GprsTimer3, _Mapping[_Any, _Any]]] = ..., forbidden_tais_for_the_list_of_five_gs_forbidden_tracking_areas_for_roaming: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsTrackingAreaIdentityList, _Mapping[_Any, _Any]]] = ..., forbidden_tais_for_the_list_of_five_gs_forbidden_tracking_areas_for_regional_provision_of_service: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsTrackingAreaIdentityList, _Mapping[_Any, _Any]]] = ..., access_technology_utilization_control: _Optional[_Union[_nas_5gmm_ies_pb2.AccessTechnologyUtilizationControl, _Mapping[_Any, _Any]]] = ...) -> None: ...

class DeregistrationAcceptUeTerminated(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ...) -> None: ...

class ServiceRequest(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "ng_ksi", "service_type", "five_g_s_tmsi", "uplink_data_status", "pdu_session_status", "allowed_pdu_session_status", "nas_message_container", "ue_request_type", "paging_restriction")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    NG_KSI_FIELD_NUMBER: _ClassVar[int]
    SERVICE_TYPE_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_S_TMSI_FIELD_NUMBER: _ClassVar[int]
    UPLINK_DATA_STATUS_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_STATUS_FIELD_NUMBER: _ClassVar[int]
    ALLOWED_PDU_SESSION_STATUS_FIELD_NUMBER: _ClassVar[int]
    NAS_MESSAGE_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    UE_REQUEST_TYPE_FIELD_NUMBER: _ClassVar[int]
    PAGING_RESTRICTION_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    ng_ksi: _nas_5gmm_ies_pb2.NasKeySetIdentifier
    service_type: _nas_5gmm_ies_pb2.ServiceType
    five_g_s_tmsi: _nas_5gmm_ies_pb2.FiveGsMobileIdentity
    uplink_data_status: _nas_5gmm_ies_pb2.UplinkDataStatus
    pdu_session_status: _nas_5gmm_ies_pb2.PduSessionStatus
    allowed_pdu_session_status: _nas_5gmm_ies_pb2.AllowedPduSessionStatus
    nas_message_container: _nas_5gmm_ies_pb2.NasMessageContainer
    ue_request_type: _nas_5gmm_ies_pb2.UeRequestType
    paging_restriction: _nas_5gmm_ies_pb2.PagingRestriction
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., ng_ksi: _Optional[_Union[_nas_5gmm_ies_pb2.NasKeySetIdentifier, _Mapping[_Any, _Any]]] = ..., service_type: _Optional[_Union[_nas_5gmm_ies_pb2.ServiceType, _Mapping[_Any, _Any]]] = ..., five_g_s_tmsi: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsMobileIdentity, _Mapping[_Any, _Any]]] = ..., uplink_data_status: _Optional[_Union[_nas_5gmm_ies_pb2.UplinkDataStatus, _Mapping[_Any, _Any]]] = ..., pdu_session_status: _Optional[_Union[_nas_5gmm_ies_pb2.PduSessionStatus, _Mapping[_Any, _Any]]] = ..., allowed_pdu_session_status: _Optional[_Union[_nas_5gmm_ies_pb2.AllowedPduSessionStatus, _Mapping[_Any, _Any]]] = ..., nas_message_container: _Optional[_Union[_nas_5gmm_ies_pb2.NasMessageContainer, _Mapping[_Any, _Any]]] = ..., ue_request_type: _Optional[_Union[_nas_5gmm_ies_pb2.UeRequestType, _Mapping[_Any, _Any]]] = ..., paging_restriction: _Optional[_Union[_nas_5gmm_ies_pb2.PagingRestriction, _Mapping[_Any, _Any]]] = ...) -> None: ...

class ServiceAccept(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "pdu_session_status", "pdu_session_reactivation_result", "pdu_session_reactivation_result_error_cause", "eap_message", "t3448_value", "five_gs_additional_request_result", "forbidden_tais_for_the_list_of_five_gs_forbidden_tracking_areas_for_roaming", "forbidden_tais_for_the_list_of_five_gs_forbidden_tracking_areas_for_regional_provision_of_service")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_STATUS_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_REACTIVATION_RESULT_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_REACTIVATION_RESULT_ERROR_CAUSE_FIELD_NUMBER: _ClassVar[int]
    EAP_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    T3448_VALUE_FIELD_NUMBER: _ClassVar[int]
    FIVE_GS_ADDITIONAL_REQUEST_RESULT_FIELD_NUMBER: _ClassVar[int]
    FORBIDDEN_TAIS_FOR_THE_LIST_OF_FIVE_GS_FORBIDDEN_TRACKING_AREAS_FOR_ROAMING_FIELD_NUMBER: _ClassVar[int]
    FORBIDDEN_TAIS_FOR_THE_LIST_OF_FIVE_GS_FORBIDDEN_TRACKING_AREAS_FOR_REGIONAL_PROVISION_OF_SERVICE_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    pdu_session_status: _nas_5gmm_ies_pb2.PduSessionStatus
    pdu_session_reactivation_result: _nas_5gmm_ies_pb2.PduSessionReactivationResult
    pdu_session_reactivation_result_error_cause: _nas_5gmm_ies_pb2.PduSessionReactivationResultErrorCause
    eap_message: _nas_common_ies_pb2.EapMessage
    t3448_value: _nas_common_ies_pb2.GprsTimer2
    five_gs_additional_request_result: _nas_5gmm_ies_pb2.FiveGsAdditionalRequestResult
    forbidden_tais_for_the_list_of_five_gs_forbidden_tracking_areas_for_roaming: _nas_5gmm_ies_pb2.FiveGsTrackingAreaIdentityList
    forbidden_tais_for_the_list_of_five_gs_forbidden_tracking_areas_for_regional_provision_of_service: _nas_5gmm_ies_pb2.FiveGsTrackingAreaIdentityList
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., pdu_session_status: _Optional[_Union[_nas_5gmm_ies_pb2.PduSessionStatus, _Mapping[_Any, _Any]]] = ..., pdu_session_reactivation_result: _Optional[_Union[_nas_5gmm_ies_pb2.PduSessionReactivationResult, _Mapping[_Any, _Any]]] = ..., pdu_session_reactivation_result_error_cause: _Optional[_Union[_nas_5gmm_ies_pb2.PduSessionReactivationResultErrorCause, _Mapping[_Any, _Any]]] = ..., eap_message: _Optional[_Union[_nas_common_ies_pb2.EapMessage, _Mapping[_Any, _Any]]] = ..., t3448_value: _Optional[_Union[_nas_common_ies_pb2.GprsTimer2, _Mapping[_Any, _Any]]] = ..., five_gs_additional_request_result: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsAdditionalRequestResult, _Mapping[_Any, _Any]]] = ..., forbidden_tais_for_the_list_of_five_gs_forbidden_tracking_areas_for_roaming: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsTrackingAreaIdentityList, _Mapping[_Any, _Any]]] = ..., forbidden_tais_for_the_list_of_five_gs_forbidden_tracking_areas_for_regional_provision_of_service: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsTrackingAreaIdentityList, _Mapping[_Any, _Any]]] = ...) -> None: ...

class ServiceReject(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "five_gmm_cause", "pdu_session_status", "t3346_value", "eap_message", "t3448_value", "cag_information_list", "disaster_return_wait_range", "extended_cag_information_list", "lower_bound_timer_value", "forbidden_tais_for_the_list_of_five_gs_forbidden_tracking_areas_for_roaming", "forbidden_tais_for_the_list_of_five_gs_forbidden_tracking_areas_for_regional_provision_of_service", "access_technology_utilization_control")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    FIVE_GMM_CAUSE_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_STATUS_FIELD_NUMBER: _ClassVar[int]
    T3346_VALUE_FIELD_NUMBER: _ClassVar[int]
    EAP_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    T3448_VALUE_FIELD_NUMBER: _ClassVar[int]
    CAG_INFORMATION_LIST_FIELD_NUMBER: _ClassVar[int]
    DISASTER_RETURN_WAIT_RANGE_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_CAG_INFORMATION_LIST_FIELD_NUMBER: _ClassVar[int]
    LOWER_BOUND_TIMER_VALUE_FIELD_NUMBER: _ClassVar[int]
    FORBIDDEN_TAIS_FOR_THE_LIST_OF_FIVE_GS_FORBIDDEN_TRACKING_AREAS_FOR_ROAMING_FIELD_NUMBER: _ClassVar[int]
    FORBIDDEN_TAIS_FOR_THE_LIST_OF_FIVE_GS_FORBIDDEN_TRACKING_AREAS_FOR_REGIONAL_PROVISION_OF_SERVICE_FIELD_NUMBER: _ClassVar[int]
    ACCESS_TECHNOLOGY_UTILIZATION_CONTROL_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    five_gmm_cause: _nas_5gmm_ies_pb2.FiveGmmCause
    pdu_session_status: _nas_5gmm_ies_pb2.PduSessionStatus
    t3346_value: _nas_common_ies_pb2.GprsTimer2
    eap_message: _nas_common_ies_pb2.EapMessage
    t3448_value: _nas_common_ies_pb2.GprsTimer2
    cag_information_list: _nas_5gmm_ies_pb2.CagInformationList
    disaster_return_wait_range: _nas_5gmm_ies_pb2.RegistrationWaitRange
    extended_cag_information_list: _nas_5gmm_ies_pb2.ExtendedCagInformationList
    lower_bound_timer_value: _nas_common_ies_pb2.GprsTimer3
    forbidden_tais_for_the_list_of_five_gs_forbidden_tracking_areas_for_roaming: _nas_5gmm_ies_pb2.FiveGsTrackingAreaIdentityList
    forbidden_tais_for_the_list_of_five_gs_forbidden_tracking_areas_for_regional_provision_of_service: _nas_5gmm_ies_pb2.FiveGsTrackingAreaIdentityList
    access_technology_utilization_control: _nas_5gmm_ies_pb2.AccessTechnologyUtilizationControl
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., five_gmm_cause: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGmmCause, _Mapping[_Any, _Any]]] = ..., pdu_session_status: _Optional[_Union[_nas_5gmm_ies_pb2.PduSessionStatus, _Mapping[_Any, _Any]]] = ..., t3346_value: _Optional[_Union[_nas_common_ies_pb2.GprsTimer2, _Mapping[_Any, _Any]]] = ..., eap_message: _Optional[_Union[_nas_common_ies_pb2.EapMessage, _Mapping[_Any, _Any]]] = ..., t3448_value: _Optional[_Union[_nas_common_ies_pb2.GprsTimer2, _Mapping[_Any, _Any]]] = ..., cag_information_list: _Optional[_Union[_nas_5gmm_ies_pb2.CagInformationList, _Mapping[_Any, _Any]]] = ..., disaster_return_wait_range: _Optional[_Union[_nas_5gmm_ies_pb2.RegistrationWaitRange, _Mapping[_Any, _Any]]] = ..., extended_cag_information_list: _Optional[_Union[_nas_5gmm_ies_pb2.ExtendedCagInformationList, _Mapping[_Any, _Any]]] = ..., lower_bound_timer_value: _Optional[_Union[_nas_common_ies_pb2.GprsTimer3, _Mapping[_Any, _Any]]] = ..., forbidden_tais_for_the_list_of_five_gs_forbidden_tracking_areas_for_roaming: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsTrackingAreaIdentityList, _Mapping[_Any, _Any]]] = ..., forbidden_tais_for_the_list_of_five_gs_forbidden_tracking_areas_for_regional_provision_of_service: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsTrackingAreaIdentityList, _Mapping[_Any, _Any]]] = ..., access_technology_utilization_control: _Optional[_Union[_nas_5gmm_ies_pb2.AccessTechnologyUtilizationControl, _Mapping[_Any, _Any]]] = ...) -> None: ...

class ConfigurationUpdateCommand(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "configuration_update_indication", "five_g_guti", "tai_list", "allowed_nssai", "service_area_list", "full_name_for_network", "short_name_for_network", "local_time_zone", "universal_time_and_local_time_zone", "network_daylight_saving_time", "ladn_information", "mico_indication", "network_slicing_indication", "configured_nssai", "rejected_nssai", "operator_defined_access_category_definitions", "sms_indication", "t3447_value", "cag_information_list", "ue_radio_capability_id", "ue_radio_capability_id_deletion_indication", "five_gs_registration_result", "truncated_five_g_s_tmsi_configuration", "additional_configuration_indication", "extended_rejected_nssai", "service_level_aa_container", "nssrg_information", "disaster_roaming_wait_range", "disaster_return_wait_range", "list_of_plmns_to_be_used_in_disaster_condition", "extended_cag_information_list", "updated_peips_assistance_information", "nsag_information", "priority_indicator", "ran_timing_synchronization", "extended_ladn_information", "alternative_nssai", "s_nssai_location_validity_information", "s_nssai_time_validity_information", "discontinuous_coverage_maximum_time_offset", "partially_allowed_nssai", "partially_rejected_nssai", "feature_authorization_indication", "on_demand_nssai", "access_technology_utilization_control", "updated_lp_wusps_assistance_information", "lp_wus_status")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    CONFIGURATION_UPDATE_INDICATION_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_GUTI_FIELD_NUMBER: _ClassVar[int]
    TAI_LIST_FIELD_NUMBER: _ClassVar[int]
    ALLOWED_NSSAI_FIELD_NUMBER: _ClassVar[int]
    SERVICE_AREA_LIST_FIELD_NUMBER: _ClassVar[int]
    FULL_NAME_FOR_NETWORK_FIELD_NUMBER: _ClassVar[int]
    SHORT_NAME_FOR_NETWORK_FIELD_NUMBER: _ClassVar[int]
    LOCAL_TIME_ZONE_FIELD_NUMBER: _ClassVar[int]
    UNIVERSAL_TIME_AND_LOCAL_TIME_ZONE_FIELD_NUMBER: _ClassVar[int]
    NETWORK_DAYLIGHT_SAVING_TIME_FIELD_NUMBER: _ClassVar[int]
    LADN_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    MICO_INDICATION_FIELD_NUMBER: _ClassVar[int]
    NETWORK_SLICING_INDICATION_FIELD_NUMBER: _ClassVar[int]
    CONFIGURED_NSSAI_FIELD_NUMBER: _ClassVar[int]
    REJECTED_NSSAI_FIELD_NUMBER: _ClassVar[int]
    OPERATOR_DEFINED_ACCESS_CATEGORY_DEFINITIONS_FIELD_NUMBER: _ClassVar[int]
    SMS_INDICATION_FIELD_NUMBER: _ClassVar[int]
    T3447_VALUE_FIELD_NUMBER: _ClassVar[int]
    CAG_INFORMATION_LIST_FIELD_NUMBER: _ClassVar[int]
    UE_RADIO_CAPABILITY_ID_FIELD_NUMBER: _ClassVar[int]
    UE_RADIO_CAPABILITY_ID_DELETION_INDICATION_FIELD_NUMBER: _ClassVar[int]
    FIVE_GS_REGISTRATION_RESULT_FIELD_NUMBER: _ClassVar[int]
    TRUNCATED_FIVE_G_S_TMSI_CONFIGURATION_FIELD_NUMBER: _ClassVar[int]
    ADDITIONAL_CONFIGURATION_INDICATION_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_REJECTED_NSSAI_FIELD_NUMBER: _ClassVar[int]
    SERVICE_LEVEL_AA_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    NSSRG_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    DISASTER_ROAMING_WAIT_RANGE_FIELD_NUMBER: _ClassVar[int]
    DISASTER_RETURN_WAIT_RANGE_FIELD_NUMBER: _ClassVar[int]
    LIST_OF_PLMNS_TO_BE_USED_IN_DISASTER_CONDITION_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_CAG_INFORMATION_LIST_FIELD_NUMBER: _ClassVar[int]
    UPDATED_PEIPS_ASSISTANCE_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    NSAG_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    PRIORITY_INDICATOR_FIELD_NUMBER: _ClassVar[int]
    RAN_TIMING_SYNCHRONIZATION_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_LADN_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    ALTERNATIVE_NSSAI_FIELD_NUMBER: _ClassVar[int]
    S_NSSAI_LOCATION_VALIDITY_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    S_NSSAI_TIME_VALIDITY_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    DISCONTINUOUS_COVERAGE_MAXIMUM_TIME_OFFSET_FIELD_NUMBER: _ClassVar[int]
    PARTIALLY_ALLOWED_NSSAI_FIELD_NUMBER: _ClassVar[int]
    PARTIALLY_REJECTED_NSSAI_FIELD_NUMBER: _ClassVar[int]
    FEATURE_AUTHORIZATION_INDICATION_FIELD_NUMBER: _ClassVar[int]
    ON_DEMAND_NSSAI_FIELD_NUMBER: _ClassVar[int]
    ACCESS_TECHNOLOGY_UTILIZATION_CONTROL_FIELD_NUMBER: _ClassVar[int]
    UPDATED_LP_WUSPS_ASSISTANCE_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    LP_WUS_STATUS_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    configuration_update_indication: _nas_5gmm_ies_pb2.ConfigurationUpdateIndication
    five_g_guti: _nas_5gmm_ies_pb2.FiveGsMobileIdentity
    tai_list: _nas_5gmm_ies_pb2.FiveGsTrackingAreaIdentityList
    allowed_nssai: _nas_5gmm_ies_pb2.Nssai
    service_area_list: _nas_5gmm_ies_pb2.ServiceAreaList
    full_name_for_network: _nas_5gmm_ies_pb2.NetworkName
    short_name_for_network: _nas_5gmm_ies_pb2.NetworkName
    local_time_zone: _nas_5gmm_ies_pb2.TimeZone
    universal_time_and_local_time_zone: _nas_5gmm_ies_pb2.TimeZoneAndTime
    network_daylight_saving_time: _nas_5gmm_ies_pb2.DaylightSavingTime
    ladn_information: _nas_5gmm_ies_pb2.LadnInformation
    mico_indication: _nas_5gmm_ies_pb2.MicoIndication
    network_slicing_indication: _nas_5gmm_ies_pb2.NetworkSlicingIndication
    configured_nssai: _nas_5gmm_ies_pb2.Nssai
    rejected_nssai: _nas_5gmm_ies_pb2.RejectedNssai
    operator_defined_access_category_definitions: _nas_5gmm_ies_pb2.OperatorDefinedAccessCategoryDefinitions
    sms_indication: _nas_5gmm_ies_pb2.SmsIndication
    t3447_value: _nas_common_ies_pb2.GprsTimer3
    cag_information_list: _nas_5gmm_ies_pb2.CagInformationList
    ue_radio_capability_id: _nas_5gmm_ies_pb2.UeRadioCapabilityId
    ue_radio_capability_id_deletion_indication: _nas_5gmm_ies_pb2.UeRadioCapabilityIdDeletionIndication
    five_gs_registration_result: _nas_5gmm_ies_pb2.FiveGsRegistrationResult
    truncated_five_g_s_tmsi_configuration: _nas_5gmm_ies_pb2.Truncated5gSTmsiConfiguration
    additional_configuration_indication: _nas_5gmm_ies_pb2.AdditionalConfigurationIndication
    extended_rejected_nssai: _nas_5gmm_ies_pb2.ExtendedRejectedNssai
    service_level_aa_container: _nas_5gsm_ies_pb2.ServiceLevelAaContainer
    nssrg_information: _nas_5gmm_ies_pb2.NssrgInformation
    disaster_roaming_wait_range: _nas_5gmm_ies_pb2.RegistrationWaitRange
    disaster_return_wait_range: _nas_5gmm_ies_pb2.RegistrationWaitRange
    list_of_plmns_to_be_used_in_disaster_condition: _nas_5gmm_ies_pb2.ListOfPlmnsToBeUsedInDisasterCondition
    extended_cag_information_list: _nas_5gmm_ies_pb2.ExtendedCagInformationList
    updated_peips_assistance_information: _nas_5gmm_ies_pb2.PeipsAssistanceInformation
    nsag_information: _nas_5gmm_ies_pb2.NsagInformation
    priority_indicator: _nas_5gmm_ies_pb2.PriorityIndicator
    ran_timing_synchronization: _nas_5gmm_ies_pb2.RanTimingSynchronization
    extended_ladn_information: _nas_5gmm_ies_pb2.ExtendedLadnInformation
    alternative_nssai: _nas_5gmm_ies_pb2.AlternativeNssai
    s_nssai_location_validity_information: _nas_5gmm_ies_pb2.SnssaiLocationValidityInformation
    s_nssai_time_validity_information: _nas_5gmm_ies_pb2.SnssaiTimeValidityInformation
    discontinuous_coverage_maximum_time_offset: _nas_common_ies_pb2.GprsTimer3
    partially_allowed_nssai: _nas_5gmm_ies_pb2.PartialNssai
    partially_rejected_nssai: _nas_5gmm_ies_pb2.PartialNssai
    feature_authorization_indication: _nas_5gmm_ies_pb2.FeatureAuthorizationIndication
    on_demand_nssai: _nas_5gmm_ies_pb2.OnDemandNssai
    access_technology_utilization_control: _nas_5gmm_ies_pb2.AccessTechnologyUtilizationControl
    updated_lp_wusps_assistance_information: _nas_5gmm_ies_pb2.LpWuspsAssistanceInformation
    lp_wus_status: _nas_5gmm_ies_pb2.LpWusStatus
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., configuration_update_indication: _Optional[_Union[_nas_5gmm_ies_pb2.ConfigurationUpdateIndication, _Mapping[_Any, _Any]]] = ..., five_g_guti: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsMobileIdentity, _Mapping[_Any, _Any]]] = ..., tai_list: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsTrackingAreaIdentityList, _Mapping[_Any, _Any]]] = ..., allowed_nssai: _Optional[_Union[_nas_5gmm_ies_pb2.Nssai, _Mapping[_Any, _Any]]] = ..., service_area_list: _Optional[_Union[_nas_5gmm_ies_pb2.ServiceAreaList, _Mapping[_Any, _Any]]] = ..., full_name_for_network: _Optional[_Union[_nas_5gmm_ies_pb2.NetworkName, _Mapping[_Any, _Any]]] = ..., short_name_for_network: _Optional[_Union[_nas_5gmm_ies_pb2.NetworkName, _Mapping[_Any, _Any]]] = ..., local_time_zone: _Optional[_Union[_nas_5gmm_ies_pb2.TimeZone, _Mapping[_Any, _Any]]] = ..., universal_time_and_local_time_zone: _Optional[_Union[_nas_5gmm_ies_pb2.TimeZoneAndTime, _Mapping[_Any, _Any]]] = ..., network_daylight_saving_time: _Optional[_Union[_nas_5gmm_ies_pb2.DaylightSavingTime, _Mapping[_Any, _Any]]] = ..., ladn_information: _Optional[_Union[_nas_5gmm_ies_pb2.LadnInformation, _Mapping[_Any, _Any]]] = ..., mico_indication: _Optional[_Union[_nas_5gmm_ies_pb2.MicoIndication, _Mapping[_Any, _Any]]] = ..., network_slicing_indication: _Optional[_Union[_nas_5gmm_ies_pb2.NetworkSlicingIndication, _Mapping[_Any, _Any]]] = ..., configured_nssai: _Optional[_Union[_nas_5gmm_ies_pb2.Nssai, _Mapping[_Any, _Any]]] = ..., rejected_nssai: _Optional[_Union[_nas_5gmm_ies_pb2.RejectedNssai, _Mapping[_Any, _Any]]] = ..., operator_defined_access_category_definitions: _Optional[_Union[_nas_5gmm_ies_pb2.OperatorDefinedAccessCategoryDefinitions, _Mapping[_Any, _Any]]] = ..., sms_indication: _Optional[_Union[_nas_5gmm_ies_pb2.SmsIndication, _Mapping[_Any, _Any]]] = ..., t3447_value: _Optional[_Union[_nas_common_ies_pb2.GprsTimer3, _Mapping[_Any, _Any]]] = ..., cag_information_list: _Optional[_Union[_nas_5gmm_ies_pb2.CagInformationList, _Mapping[_Any, _Any]]] = ..., ue_radio_capability_id: _Optional[_Union[_nas_5gmm_ies_pb2.UeRadioCapabilityId, _Mapping[_Any, _Any]]] = ..., ue_radio_capability_id_deletion_indication: _Optional[_Union[_nas_5gmm_ies_pb2.UeRadioCapabilityIdDeletionIndication, _Mapping[_Any, _Any]]] = ..., five_gs_registration_result: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsRegistrationResult, _Mapping[_Any, _Any]]] = ..., truncated_five_g_s_tmsi_configuration: _Optional[_Union[_nas_5gmm_ies_pb2.Truncated5gSTmsiConfiguration, _Mapping[_Any, _Any]]] = ..., additional_configuration_indication: _Optional[_Union[_nas_5gmm_ies_pb2.AdditionalConfigurationIndication, _Mapping[_Any, _Any]]] = ..., extended_rejected_nssai: _Optional[_Union[_nas_5gmm_ies_pb2.ExtendedRejectedNssai, _Mapping[_Any, _Any]]] = ..., service_level_aa_container: _Optional[_Union[_nas_5gsm_ies_pb2.ServiceLevelAaContainer, _Mapping[_Any, _Any]]] = ..., nssrg_information: _Optional[_Union[_nas_5gmm_ies_pb2.NssrgInformation, _Mapping[_Any, _Any]]] = ..., disaster_roaming_wait_range: _Optional[_Union[_nas_5gmm_ies_pb2.RegistrationWaitRange, _Mapping[_Any, _Any]]] = ..., disaster_return_wait_range: _Optional[_Union[_nas_5gmm_ies_pb2.RegistrationWaitRange, _Mapping[_Any, _Any]]] = ..., list_of_plmns_to_be_used_in_disaster_condition: _Optional[_Union[_nas_5gmm_ies_pb2.ListOfPlmnsToBeUsedInDisasterCondition, _Mapping[_Any, _Any]]] = ..., extended_cag_information_list: _Optional[_Union[_nas_5gmm_ies_pb2.ExtendedCagInformationList, _Mapping[_Any, _Any]]] = ..., updated_peips_assistance_information: _Optional[_Union[_nas_5gmm_ies_pb2.PeipsAssistanceInformation, _Mapping[_Any, _Any]]] = ..., nsag_information: _Optional[_Union[_nas_5gmm_ies_pb2.NsagInformation, _Mapping[_Any, _Any]]] = ..., priority_indicator: _Optional[_Union[_nas_5gmm_ies_pb2.PriorityIndicator, _Mapping[_Any, _Any]]] = ..., ran_timing_synchronization: _Optional[_Union[_nas_5gmm_ies_pb2.RanTimingSynchronization, _Mapping[_Any, _Any]]] = ..., extended_ladn_information: _Optional[_Union[_nas_5gmm_ies_pb2.ExtendedLadnInformation, _Mapping[_Any, _Any]]] = ..., alternative_nssai: _Optional[_Union[_nas_5gmm_ies_pb2.AlternativeNssai, _Mapping[_Any, _Any]]] = ..., s_nssai_location_validity_information: _Optional[_Union[_nas_5gmm_ies_pb2.SnssaiLocationValidityInformation, _Mapping[_Any, _Any]]] = ..., s_nssai_time_validity_information: _Optional[_Union[_nas_5gmm_ies_pb2.SnssaiTimeValidityInformation, _Mapping[_Any, _Any]]] = ..., discontinuous_coverage_maximum_time_offset: _Optional[_Union[_nas_common_ies_pb2.GprsTimer3, _Mapping[_Any, _Any]]] = ..., partially_allowed_nssai: _Optional[_Union[_nas_5gmm_ies_pb2.PartialNssai, _Mapping[_Any, _Any]]] = ..., partially_rejected_nssai: _Optional[_Union[_nas_5gmm_ies_pb2.PartialNssai, _Mapping[_Any, _Any]]] = ..., feature_authorization_indication: _Optional[_Union[_nas_5gmm_ies_pb2.FeatureAuthorizationIndication, _Mapping[_Any, _Any]]] = ..., on_demand_nssai: _Optional[_Union[_nas_5gmm_ies_pb2.OnDemandNssai, _Mapping[_Any, _Any]]] = ..., access_technology_utilization_control: _Optional[_Union[_nas_5gmm_ies_pb2.AccessTechnologyUtilizationControl, _Mapping[_Any, _Any]]] = ..., updated_lp_wusps_assistance_information: _Optional[_Union[_nas_5gmm_ies_pb2.LpWuspsAssistanceInformation, _Mapping[_Any, _Any]]] = ..., lp_wus_status: _Optional[_Union[_nas_5gmm_ies_pb2.LpWusStatus, _Mapping[_Any, _Any]]] = ...) -> None: ...

class ConfigurationUpdateComplete(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ...) -> None: ...

class IdentityRequest(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "identity_type", "spare_half_octet_2")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    IDENTITY_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_2_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    identity_type: _nas_5gmm_ies_pb2.FiveGsIdentityType
    spare_half_octet_2: int
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., identity_type: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsIdentityType, _Mapping[_Any, _Any]]] = ..., spare_half_octet_2: _Optional[int] = ...) -> None: ...

class IdentityResponse(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "mobile_identity")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    MOBILE_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    mobile_identity: _nas_5gmm_ies_pb2.FiveGsMobileIdentity
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., mobile_identity: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsMobileIdentity, _Mapping[_Any, _Any]]] = ...) -> None: ...

class Notification(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "access_type", "spare_half_octet_2")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    ACCESS_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_2_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    access_type: _nas_common_ies_pb2.AccessType
    spare_half_octet_2: int
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., access_type: _Optional[_Union[_nas_common_ies_pb2.AccessType, _Mapping[_Any, _Any]]] = ..., spare_half_octet_2: _Optional[int] = ...) -> None: ...

class NotificationResponse(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "pdu_session_status")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_STATUS_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    pdu_session_status: _nas_5gmm_ies_pb2.PduSessionStatus
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., pdu_session_status: _Optional[_Union[_nas_5gmm_ies_pb2.PduSessionStatus, _Mapping[_Any, _Any]]] = ...) -> None: ...

class SecurityModeCommand(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "selected_nas_security_algorithms", "ng_ksi", "spare_half_octet_2", "replayed_ue_security_capabilities", "imeisv_request", "selected_eps_nas_security_algorithms", "additional_five_g_security_information", "eap_message", "abba", "replayed_s1_ue_security_capabilities", "aun3_device_security_key")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    SELECTED_NAS_SECURITY_ALGORITHMS_FIELD_NUMBER: _ClassVar[int]
    NG_KSI_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_2_FIELD_NUMBER: _ClassVar[int]
    REPLAYED_UE_SECURITY_CAPABILITIES_FIELD_NUMBER: _ClassVar[int]
    IMEISV_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SELECTED_EPS_NAS_SECURITY_ALGORITHMS_FIELD_NUMBER: _ClassVar[int]
    ADDITIONAL_FIVE_G_SECURITY_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    EAP_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    ABBA_FIELD_NUMBER: _ClassVar[int]
    REPLAYED_S1_UE_SECURITY_CAPABILITIES_FIELD_NUMBER: _ClassVar[int]
    AUN3_DEVICE_SECURITY_KEY_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    selected_nas_security_algorithms: _nas_5gmm_ies_pb2.NasSecurityAlgorithms
    ng_ksi: _nas_5gmm_ies_pb2.NasKeySetIdentifier
    spare_half_octet_2: int
    replayed_ue_security_capabilities: _nas_5gmm_ies_pb2.UeSecurityCapability
    imeisv_request: _nas_5gmm_ies_pb2.ImeisvRequest
    selected_eps_nas_security_algorithms: _nas_5gmm_ies_pb2.EpsNasSecurityAlgorithms
    additional_five_g_security_information: _nas_5gmm_ies_pb2.Additional5gSecurityInformation
    eap_message: _nas_common_ies_pb2.EapMessage
    abba: _nas_5gmm_ies_pb2.Abba
    replayed_s1_ue_security_capabilities: _nas_5gmm_ies_pb2.S1UeSecurityCapability
    aun3_device_security_key: _nas_5gmm_ies_pb2.Aun3DeviceSecurityKey
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., selected_nas_security_algorithms: _Optional[_Union[_nas_5gmm_ies_pb2.NasSecurityAlgorithms, _Mapping[_Any, _Any]]] = ..., ng_ksi: _Optional[_Union[_nas_5gmm_ies_pb2.NasKeySetIdentifier, _Mapping[_Any, _Any]]] = ..., spare_half_octet_2: _Optional[int] = ..., replayed_ue_security_capabilities: _Optional[_Union[_nas_5gmm_ies_pb2.UeSecurityCapability, _Mapping[_Any, _Any]]] = ..., imeisv_request: _Optional[_Union[_nas_5gmm_ies_pb2.ImeisvRequest, _Mapping[_Any, _Any]]] = ..., selected_eps_nas_security_algorithms: _Optional[_Union[_nas_5gmm_ies_pb2.EpsNasSecurityAlgorithms, _Mapping[_Any, _Any]]] = ..., additional_five_g_security_information: _Optional[_Union[_nas_5gmm_ies_pb2.Additional5gSecurityInformation, _Mapping[_Any, _Any]]] = ..., eap_message: _Optional[_Union[_nas_common_ies_pb2.EapMessage, _Mapping[_Any, _Any]]] = ..., abba: _Optional[_Union[_nas_5gmm_ies_pb2.Abba, _Mapping[_Any, _Any]]] = ..., replayed_s1_ue_security_capabilities: _Optional[_Union[_nas_5gmm_ies_pb2.S1UeSecurityCapability, _Mapping[_Any, _Any]]] = ..., aun3_device_security_key: _Optional[_Union[_nas_5gmm_ies_pb2.Aun3DeviceSecurityKey, _Mapping[_Any, _Any]]] = ...) -> None: ...

class SecurityModeComplete(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "imeisv", "nas_message_container", "non_imeisv_pei")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    IMEISV_FIELD_NUMBER: _ClassVar[int]
    NAS_MESSAGE_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    NON_IMEISV_PEI_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    imeisv: _nas_5gmm_ies_pb2.FiveGsMobileIdentity
    nas_message_container: _nas_5gmm_ies_pb2.NasMessageContainer
    non_imeisv_pei: _nas_5gmm_ies_pb2.FiveGsMobileIdentity
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., imeisv: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsMobileIdentity, _Mapping[_Any, _Any]]] = ..., nas_message_container: _Optional[_Union[_nas_5gmm_ies_pb2.NasMessageContainer, _Mapping[_Any, _Any]]] = ..., non_imeisv_pei: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGsMobileIdentity, _Mapping[_Any, _Any]]] = ...) -> None: ...

class SecurityModeReject(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "five_gmm_cause")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    FIVE_GMM_CAUSE_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    five_gmm_cause: _nas_5gmm_ies_pb2.FiveGmmCause
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., five_gmm_cause: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGmmCause, _Mapping[_Any, _Any]]] = ...) -> None: ...

class SecurityProtected5gsNasMessage(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_authentication_code", "sequence_number", "plain_5gs_nas_message")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_AUTHENTICATION_CODE_FIELD_NUMBER: _ClassVar[int]
    SEQUENCE_NUMBER_FIELD_NUMBER: _ClassVar[int]
    PLAIN_5GS_NAS_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_authentication_code: bytes
    sequence_number: int
    plain_5gs_nas_message: bytes
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_authentication_code: _Optional[bytes] = ..., sequence_number: _Optional[int] = ..., plain_5gs_nas_message: _Optional[bytes] = ...) -> None: ...

class FiveGmmStatus(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "five_gmm_cause")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    FIVE_GMM_CAUSE_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    five_gmm_cause: _nas_5gmm_ies_pb2.FiveGmmCause
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., five_gmm_cause: _Optional[_Union[_nas_5gmm_ies_pb2.FiveGmmCause, _Mapping[_Any, _Any]]] = ...) -> None: ...

class ControlPlaneServiceRequest(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "control_plane_service_type", "ng_ksi", "ciot_small_data_container", "payload_container_type", "payload_container", "pdu_session_id", "pdu_session_status", "release_assistance_indication", "uplink_data_status", "nas_message_container", "additional_information", "allowed_pdu_session_status", "ue_request_type", "paging_restriction")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    CONTROL_PLANE_SERVICE_TYPE_FIELD_NUMBER: _ClassVar[int]
    NG_KSI_FIELD_NUMBER: _ClassVar[int]
    CIOT_SMALL_DATA_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_CONTAINER_TYPE_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_STATUS_FIELD_NUMBER: _ClassVar[int]
    RELEASE_ASSISTANCE_INDICATION_FIELD_NUMBER: _ClassVar[int]
    UPLINK_DATA_STATUS_FIELD_NUMBER: _ClassVar[int]
    NAS_MESSAGE_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    ADDITIONAL_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    ALLOWED_PDU_SESSION_STATUS_FIELD_NUMBER: _ClassVar[int]
    UE_REQUEST_TYPE_FIELD_NUMBER: _ClassVar[int]
    PAGING_RESTRICTION_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    control_plane_service_type: _nas_5gmm_ies_pb2.ControlPlaneServiceType
    ng_ksi: _nas_5gmm_ies_pb2.NasKeySetIdentifier
    ciot_small_data_container: _nas_5gmm_ies_pb2.CiotSmallDataContainer
    payload_container_type: _nas_5gmm_ies_pb2.PayloadContainerType
    payload_container: _nas_5gmm_ies_pb2.PayloadContainer
    pdu_session_id: _nas_5gmm_ies_pb2.PduSessionIdentity2
    pdu_session_status: _nas_5gmm_ies_pb2.PduSessionStatus
    release_assistance_indication: _nas_5gmm_ies_pb2.ReleaseAssistanceIndication
    uplink_data_status: _nas_5gmm_ies_pb2.UplinkDataStatus
    nas_message_container: _nas_5gmm_ies_pb2.NasMessageContainer
    additional_information: _nas_common_ies_pb2.AdditionalInformation
    allowed_pdu_session_status: _nas_5gmm_ies_pb2.AllowedPduSessionStatus
    ue_request_type: _nas_5gmm_ies_pb2.UeRequestType
    paging_restriction: _nas_5gmm_ies_pb2.PagingRestriction
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., control_plane_service_type: _Optional[_Union[_nas_5gmm_ies_pb2.ControlPlaneServiceType, _Mapping[_Any, _Any]]] = ..., ng_ksi: _Optional[_Union[_nas_5gmm_ies_pb2.NasKeySetIdentifier, _Mapping[_Any, _Any]]] = ..., ciot_small_data_container: _Optional[_Union[_nas_5gmm_ies_pb2.CiotSmallDataContainer, _Mapping[_Any, _Any]]] = ..., payload_container_type: _Optional[_Union[_nas_5gmm_ies_pb2.PayloadContainerType, _Mapping[_Any, _Any]]] = ..., payload_container: _Optional[_Union[_nas_5gmm_ies_pb2.PayloadContainer, _Mapping[_Any, _Any]]] = ..., pdu_session_id: _Optional[_Union[_nas_5gmm_ies_pb2.PduSessionIdentity2, _Mapping[_Any, _Any]]] = ..., pdu_session_status: _Optional[_Union[_nas_5gmm_ies_pb2.PduSessionStatus, _Mapping[_Any, _Any]]] = ..., release_assistance_indication: _Optional[_Union[_nas_5gmm_ies_pb2.ReleaseAssistanceIndication, _Mapping[_Any, _Any]]] = ..., uplink_data_status: _Optional[_Union[_nas_5gmm_ies_pb2.UplinkDataStatus, _Mapping[_Any, _Any]]] = ..., nas_message_container: _Optional[_Union[_nas_5gmm_ies_pb2.NasMessageContainer, _Mapping[_Any, _Any]]] = ..., additional_information: _Optional[_Union[_nas_common_ies_pb2.AdditionalInformation, _Mapping[_Any, _Any]]] = ..., allowed_pdu_session_status: _Optional[_Union[_nas_5gmm_ies_pb2.AllowedPduSessionStatus, _Mapping[_Any, _Any]]] = ..., ue_request_type: _Optional[_Union[_nas_5gmm_ies_pb2.UeRequestType, _Mapping[_Any, _Any]]] = ..., paging_restriction: _Optional[_Union[_nas_5gmm_ies_pb2.PagingRestriction, _Mapping[_Any, _Any]]] = ...) -> None: ...

class NetworkSliceSpecificAuthenticationCommand(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "s_nssai", "eap_message")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    S_NSSAI_FIELD_NUMBER: _ClassVar[int]
    EAP_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    s_nssai: _nas_common_ies_pb2.Snssai
    eap_message: _nas_common_ies_pb2.EapMessage
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., s_nssai: _Optional[_Union[_nas_common_ies_pb2.Snssai, _Mapping[_Any, _Any]]] = ..., eap_message: _Optional[_Union[_nas_common_ies_pb2.EapMessage, _Mapping[_Any, _Any]]] = ...) -> None: ...

class NetworkSliceSpecificAuthenticationComplete(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "s_nssai", "eap_message")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    S_NSSAI_FIELD_NUMBER: _ClassVar[int]
    EAP_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    s_nssai: _nas_common_ies_pb2.Snssai
    eap_message: _nas_common_ies_pb2.EapMessage
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., s_nssai: _Optional[_Union[_nas_common_ies_pb2.Snssai, _Mapping[_Any, _Any]]] = ..., eap_message: _Optional[_Union[_nas_common_ies_pb2.EapMessage, _Mapping[_Any, _Any]]] = ...) -> None: ...

class NetworkSliceSpecificAuthenticationResult(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "s_nssai", "eap_message")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    S_NSSAI_FIELD_NUMBER: _ClassVar[int]
    EAP_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    s_nssai: _nas_common_ies_pb2.Snssai
    eap_message: _nas_common_ies_pb2.EapMessage
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., s_nssai: _Optional[_Union[_nas_common_ies_pb2.Snssai, _Mapping[_Any, _Any]]] = ..., eap_message: _Optional[_Union[_nas_common_ies_pb2.EapMessage, _Mapping[_Any, _Any]]] = ...) -> None: ...

class RelayKeyRequest(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "prti", "relay_key_request_parameters")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    PRTI_FIELD_NUMBER: _ClassVar[int]
    RELAY_KEY_REQUEST_PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    prti: _nas_5gmm_ies_pb2.ProSeRelayTransactionIdentity
    relay_key_request_parameters: _nas_5gmm_ies_pb2.RelayKeyRequestParameters
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., prti: _Optional[_Union[_nas_5gmm_ies_pb2.ProSeRelayTransactionIdentity, _Mapping[_Any, _Any]]] = ..., relay_key_request_parameters: _Optional[_Union[_nas_5gmm_ies_pb2.RelayKeyRequestParameters, _Mapping[_Any, _Any]]] = ...) -> None: ...

class RelayKeyAccept(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "prti", "relay_key_response_parameters", "eap_message")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    PRTI_FIELD_NUMBER: _ClassVar[int]
    RELAY_KEY_RESPONSE_PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    EAP_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    prti: _nas_5gmm_ies_pb2.ProSeRelayTransactionIdentity
    relay_key_response_parameters: _nas_5gmm_ies_pb2.RelayKeyResponseParameters
    eap_message: _nas_common_ies_pb2.EapMessage
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., prti: _Optional[_Union[_nas_5gmm_ies_pb2.ProSeRelayTransactionIdentity, _Mapping[_Any, _Any]]] = ..., relay_key_response_parameters: _Optional[_Union[_nas_5gmm_ies_pb2.RelayKeyResponseParameters, _Mapping[_Any, _Any]]] = ..., eap_message: _Optional[_Union[_nas_common_ies_pb2.EapMessage, _Mapping[_Any, _Any]]] = ...) -> None: ...

class RelayKeyReject(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "prti", "eap_message")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    PRTI_FIELD_NUMBER: _ClassVar[int]
    EAP_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    prti: _nas_5gmm_ies_pb2.ProSeRelayTransactionIdentity
    eap_message: _nas_common_ies_pb2.EapMessage
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., prti: _Optional[_Union[_nas_5gmm_ies_pb2.ProSeRelayTransactionIdentity, _Mapping[_Any, _Any]]] = ..., eap_message: _Optional[_Union[_nas_common_ies_pb2.EapMessage, _Mapping[_Any, _Any]]] = ...) -> None: ...

class RelayAuthenticationRequest(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "prti", "eap_message")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    PRTI_FIELD_NUMBER: _ClassVar[int]
    EAP_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    prti: _nas_5gmm_ies_pb2.ProSeRelayTransactionIdentity
    eap_message: _nas_common_ies_pb2.EapMessage
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., prti: _Optional[_Union[_nas_5gmm_ies_pb2.ProSeRelayTransactionIdentity, _Mapping[_Any, _Any]]] = ..., eap_message: _Optional[_Union[_nas_common_ies_pb2.EapMessage, _Mapping[_Any, _Any]]] = ...) -> None: ...

class RelayAuthenticationResponse(_message.Message):
    __slots__ = ("extended_protocol_discriminator", "security_header_type", "spare_half_octet", "message_type", "prti", "eap_message")
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    SECURITY_HEADER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SPARE_HALF_OCTET_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    PRTI_FIELD_NUMBER: _ClassVar[int]
    EAP_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    extended_protocol_discriminator: _nas_5gsm_common_pb2.ExtendedProtocolDiscriminator
    security_header_type: _nas_5gmm_common_pb2.SecurityHeaderType
    spare_half_octet: int
    message_type: _nas_5gmm_common_pb2.Nas5gmmMessageType
    prti: _nas_5gmm_ies_pb2.ProSeRelayTransactionIdentity
    eap_message: _nas_common_ies_pb2.EapMessage
    def __init__(self, extended_protocol_discriminator: _Optional[_Union[_nas_5gsm_common_pb2.ExtendedProtocolDiscriminator, str]] = ..., security_header_type: _Optional[_Union[_nas_5gmm_common_pb2.SecurityHeaderType, str]] = ..., spare_half_octet: _Optional[int] = ..., message_type: _Optional[_Union[_nas_5gmm_common_pb2.Nas5gmmMessageType, str]] = ..., prti: _Optional[_Union[_nas_5gmm_ies_pb2.ProSeRelayTransactionIdentity, _Mapping[_Any, _Any]]] = ..., eap_message: _Optional[_Union[_nas_common_ies_pb2.EapMessage, _Mapping[_Any, _Any]]] = ...) -> None: ...
