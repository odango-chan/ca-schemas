from nascodec.v1 import nas_options_pb2 as _nas_options_pb2
import nas_common_ies_pb2 as _nas_common_ies_pb2
import nas_5gmm_common_pb2 as _nas_5gmm_common_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import Any as _Any, ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class FiveGsMobileIdentityType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FIVE_GS_MOBILE_IDENTITY_TYPE_NO_IDENTITY: _ClassVar[FiveGsMobileIdentityType]
    FIVE_GS_MOBILE_IDENTITY_TYPE_SUCI: _ClassVar[FiveGsMobileIdentityType]
    FIVE_GS_MOBILE_IDENTITY_TYPE_5G_GUTI: _ClassVar[FiveGsMobileIdentityType]
    FIVE_GS_MOBILE_IDENTITY_TYPE_IMEI: _ClassVar[FiveGsMobileIdentityType]
    FIVE_GS_MOBILE_IDENTITY_TYPE_5G_S_TMSI: _ClassVar[FiveGsMobileIdentityType]
    FIVE_GS_MOBILE_IDENTITY_TYPE_IMEISV: _ClassVar[FiveGsMobileIdentityType]
    FIVE_GS_MOBILE_IDENTITY_TYPE_MAC_ADDRESS: _ClassVar[FiveGsMobileIdentityType]
    FIVE_GS_MOBILE_IDENTITY_TYPE_EUI_64: _ClassVar[FiveGsMobileIdentityType]

class SupiFormat(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SUPI_FORMAT_IMSI: _ClassVar[SupiFormat]
    SUPI_FORMAT_NETWORK_SPECIFIC_IDENTIFIER: _ClassVar[SupiFormat]
    SUPI_FORMAT_GCI: _ClassVar[SupiFormat]
    SUPI_FORMAT_GLI: _ClassVar[SupiFormat]

class ProtectionSchemeId(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PROTECTION_SCHEME_ID_NULL_SCHEME: _ClassVar[ProtectionSchemeId]
    PROTECTION_SCHEME_ID_ECIES_SCHEME_PROFILE_A: _ClassVar[ProtectionSchemeId]
    PROTECTION_SCHEME_ID_ECIES_SCHEME_PROFILE_B: _ClassVar[ProtectionSchemeId]
    PROTECTION_SCHEME_ID_OPERATOR_SPECIFIC_12: _ClassVar[ProtectionSchemeId]
    PROTECTION_SCHEME_ID_OPERATOR_SPECIFIC_13: _ClassVar[ProtectionSchemeId]
    PROTECTION_SCHEME_ID_OPERATOR_SPECIFIC_14: _ClassVar[ProtectionSchemeId]
    PROTECTION_SCHEME_ID_OPERATOR_SPECIFIC_15: _ClassVar[ProtectionSchemeId]

class TrackingAreaListType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TRACKING_AREA_LIST_TYPE_NON_CONSECUTIVE_TACS_ONE_PLMN: _ClassVar[TrackingAreaListType]
    TRACKING_AREA_LIST_TYPE_CONSECUTIVE_TACS_ONE_PLMN: _ClassVar[TrackingAreaListType]
    TRACKING_AREA_LIST_TYPE_DIFFERENT_PLMNS: _ClassVar[TrackingAreaListType]

class CiotDataContainerDataType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CIOT_DATA_CONTAINER_DATA_TYPE_CONTROL_PLANE_USER_DATA: _ClassVar[CiotDataContainerDataType]
    CIOT_DATA_CONTAINER_DATA_TYPE_SMS: _ClassVar[CiotDataContainerDataType]
    CIOT_DATA_CONTAINER_DATA_TYPE_LOCATION_SERVICES_MESSAGE_CONTAINER: _ClassVar[CiotDataContainerDataType]

class CiotDownlinkDataExpected(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CIOT_DOWNLINK_DATA_EXPECTED_NO_INFORMATION_AVAILABLE: _ClassVar[CiotDownlinkDataExpected]
    CIOT_DOWNLINK_DATA_EXPECTED_NO_FURTHER_UPLINK_AND_NO_FURTHER_DOWNLINK: _ClassVar[CiotDownlinkDataExpected]
    CIOT_DOWNLINK_DATA_EXPECTED_ONLY_SINGLE_DOWNLINK_AND_NO_FURTHER_UPLINK: _ClassVar[CiotDownlinkDataExpected]

class CiotPduSessionIdentity(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CIOT_PDU_SESSION_IDENTITY_NO_PDU_SESSION_IDENTITY_ASSIGNED: _ClassVar[CiotPduSessionIdentity]
    CIOT_PDU_SESSION_IDENTITY_PDU_SESSION_IDENTITY_VALUE_1: _ClassVar[CiotPduSessionIdentity]
    CIOT_PDU_SESSION_IDENTITY_PDU_SESSION_IDENTITY_VALUE_2: _ClassVar[CiotPduSessionIdentity]
    CIOT_PDU_SESSION_IDENTITY_PDU_SESSION_IDENTITY_VALUE_3: _ClassVar[CiotPduSessionIdentity]
    CIOT_PDU_SESSION_IDENTITY_PDU_SESSION_IDENTITY_VALUE_4: _ClassVar[CiotPduSessionIdentity]
    CIOT_PDU_SESSION_IDENTITY_PDU_SESSION_IDENTITY_VALUE_5: _ClassVar[CiotPduSessionIdentity]
    CIOT_PDU_SESSION_IDENTITY_PDU_SESSION_IDENTITY_VALUE_6: _ClassVar[CiotPduSessionIdentity]
    CIOT_PDU_SESSION_IDENTITY_PDU_SESSION_IDENTITY_VALUE_7: _ClassVar[CiotPduSessionIdentity]

class OperatorDefinedAccessCategoryCriteriaType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    OPERATOR_DEFINED_ACCESS_CATEGORY_CRITERIA_TYPE_DNN: _ClassVar[OperatorDefinedAccessCategoryCriteriaType]
    OPERATOR_DEFINED_ACCESS_CATEGORY_CRITERIA_TYPE_OS_ID_AND_OS_APP_ID: _ClassVar[OperatorDefinedAccessCategoryCriteriaType]
    OPERATOR_DEFINED_ACCESS_CATEGORY_CRITERIA_TYPE_SNSSAI: _ClassVar[OperatorDefinedAccessCategoryCriteriaType]

class OperatorDefinedStandardizedAccessCategory(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    OPERATOR_DEFINED_STANDARDIZED_ACCESS_CATEGORY_ACCESS_CATEGORY_NUMBER_0: _ClassVar[OperatorDefinedStandardizedAccessCategory]
    OPERATOR_DEFINED_STANDARDIZED_ACCESS_CATEGORY_ACCESS_CATEGORY_NUMBER_1: _ClassVar[OperatorDefinedStandardizedAccessCategory]
    OPERATOR_DEFINED_STANDARDIZED_ACCESS_CATEGORY_ACCESS_CATEGORY_NUMBER_2: _ClassVar[OperatorDefinedStandardizedAccessCategory]
    OPERATOR_DEFINED_STANDARDIZED_ACCESS_CATEGORY_ACCESS_CATEGORY_NUMBER_3: _ClassVar[OperatorDefinedStandardizedAccessCategory]
    OPERATOR_DEFINED_STANDARDIZED_ACCESS_CATEGORY_ACCESS_CATEGORY_NUMBER_4: _ClassVar[OperatorDefinedStandardizedAccessCategory]
    OPERATOR_DEFINED_STANDARDIZED_ACCESS_CATEGORY_ACCESS_CATEGORY_NUMBER_5: _ClassVar[OperatorDefinedStandardizedAccessCategory]
    OPERATOR_DEFINED_STANDARDIZED_ACCESS_CATEGORY_ACCESS_CATEGORY_NUMBER_6: _ClassVar[OperatorDefinedStandardizedAccessCategory]
    OPERATOR_DEFINED_STANDARDIZED_ACCESS_CATEGORY_ACCESS_CATEGORY_NUMBER_7: _ClassVar[OperatorDefinedStandardizedAccessCategory]
    OPERATOR_DEFINED_STANDARDIZED_ACCESS_CATEGORY_ACCESS_CATEGORY_NUMBER_9: _ClassVar[OperatorDefinedStandardizedAccessCategory]
    OPERATOR_DEFINED_STANDARDIZED_ACCESS_CATEGORY_ACCESS_CATEGORY_NUMBER_10: _ClassVar[OperatorDefinedStandardizedAccessCategory]

class PayloadContainerEventNotificationIndicatorType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PAYLOAD_CONTAINER_EVENT_NOTIFICATION_INDICATOR_TYPE_SRVCC_HANDOVER_CANCELLED_IMS_SESSION_REESTABLISHMENT_REQUIRED: _ClassVar[PayloadContainerEventNotificationIndicatorType]

class PayloadContainerOptionalIeType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PAYLOAD_CONTAINER_OPTIONAL_IE_TYPE_RESERVED_0: _ClassVar[PayloadContainerOptionalIeType]
    PAYLOAD_CONTAINER_OPTIONAL_IE_TYPE_PDU_SESSION_ID: _ClassVar[PayloadContainerOptionalIeType]
    PAYLOAD_CONTAINER_OPTIONAL_IE_TYPE_ADDITIONAL_INFORMATION: _ClassVar[PayloadContainerOptionalIeType]
    PAYLOAD_CONTAINER_OPTIONAL_IE_TYPE_5GMM_CAUSE: _ClassVar[PayloadContainerOptionalIeType]
    PAYLOAD_CONTAINER_OPTIONAL_IE_TYPE_BACK_OFF_TIMER_VALUE: _ClassVar[PayloadContainerOptionalIeType]
    PAYLOAD_CONTAINER_OPTIONAL_IE_TYPE_OLD_PDU_SESSION_ID: _ClassVar[PayloadContainerOptionalIeType]
    PAYLOAD_CONTAINER_OPTIONAL_IE_TYPE_REQUEST_TYPE: _ClassVar[PayloadContainerOptionalIeType]
    PAYLOAD_CONTAINER_OPTIONAL_IE_TYPE_SNSSAI: _ClassVar[PayloadContainerOptionalIeType]
    PAYLOAD_CONTAINER_OPTIONAL_IE_TYPE_DNN: _ClassVar[PayloadContainerOptionalIeType]
    PAYLOAD_CONTAINER_OPTIONAL_IE_TYPE_RELEASE_ASSISTANCE_INDICATION: _ClassVar[PayloadContainerOptionalIeType]
    PAYLOAD_CONTAINER_OPTIONAL_IE_TYPE_MA_PDU_SESSION_INFORMATION: _ClassVar[PayloadContainerOptionalIeType]

class RejectedNssaiCauseValue(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    REJECTED_NSSAI_CAUSE_VALUE_NOT_AVAILABLE_IN_CURRENT_PLMN_OR_SNPN: _ClassVar[RejectedNssaiCauseValue]
    REJECTED_NSSAI_CAUSE_VALUE_NOT_AVAILABLE_IN_CURRENT_REGISTRATION_AREA: _ClassVar[RejectedNssaiCauseValue]
    REJECTED_NSSAI_CAUSE_VALUE_NOT_AVAILABLE_DUE_TO_FAILED_OR_REVOKED_NSSAA: _ClassVar[RejectedNssaiCauseValue]

class ServiceAreaListTypeOfList(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SERVICE_AREA_LIST_TYPE_OF_LIST_NON_CONSECUTIVE_TACS_ONE_PLMN: _ClassVar[ServiceAreaListTypeOfList]
    SERVICE_AREA_LIST_TYPE_OF_LIST_CONSECUTIVE_TACS_ONE_PLMN: _ClassVar[ServiceAreaListTypeOfList]
    SERVICE_AREA_LIST_TYPE_OF_LIST_DIFFERENT_PLMNS: _ClassVar[ServiceAreaListTypeOfList]
    SERVICE_AREA_LIST_TYPE_OF_LIST_ALL_TAIS_IN_ALLOWED_AREA: _ClassVar[ServiceAreaListTypeOfList]

class SorDataType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SOR_DATA_TYPE_STEERING_OF_ROAMING_INFORMATION: _ClassVar[SorDataType]
    SOR_DATA_TYPE_ACKNOWLEDGEMENT: _ClassVar[SorDataType]

class SorCmciCriterionType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SOR_CMCI_CRITERION_TYPE_SPARE_0: _ClassVar[SorCmciCriterionType]
    SOR_CMCI_CRITERION_TYPE_DNN: _ClassVar[SorCmciCriterionType]
    SOR_CMCI_CRITERION_TYPE_SNSSAI_SST: _ClassVar[SorCmciCriterionType]
    SOR_CMCI_CRITERION_TYPE_SNSSAI_SST_AND_SD: _ClassVar[SorCmciCriterionType]
    SOR_CMCI_CRITERION_TYPE_IMS_REGISTRATION_RELATED_SIGNALLING: _ClassVar[SorCmciCriterionType]
    SOR_CMCI_CRITERION_TYPE_MMTEL_VOICE_CALL: _ClassVar[SorCmciCriterionType]
    SOR_CMCI_CRITERION_TYPE_MMTEL_VIDEO_CALL: _ClassVar[SorCmciCriterionType]
    SOR_CMCI_CRITERION_TYPE_SMS_OVER_NAS_OR_SMS_OVER_IP: _ClassVar[SorCmciCriterionType]
    SOR_CMCI_CRITERION_TYPE_SOR_SECURITY_CHECK_NOT_SUCCESSFUL: _ClassVar[SorCmciCriterionType]
    SOR_CMCI_CRITERION_TYPE_MATCH_ALL: _ClassVar[SorCmciCriterionType]

class UeParametersUpdateDataType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    UE_PARAMETERS_UPDATE_DATA_TYPE_UPDATE_LIST: _ClassVar[UeParametersUpdateDataType]
    UE_PARAMETERS_UPDATE_DATA_TYPE_ACKNOWLEDGEMENT: _ClassVar[UeParametersUpdateDataType]

class UeParametersUpdateDataSetType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    UE_PARAMETERS_UPDATE_DATA_SET_TYPE_RESERVED_0: _ClassVar[UeParametersUpdateDataSetType]
    UE_PARAMETERS_UPDATE_DATA_SET_TYPE_ROUTING_INDICATOR_UPDATE_DATA: _ClassVar[UeParametersUpdateDataSetType]
    UE_PARAMETERS_UPDATE_DATA_SET_TYPE_DEFAULT_CONFIGURED_NSSAI_UPDATE_DATA: _ClassVar[UeParametersUpdateDataSetType]
    UE_PARAMETERS_UPDATE_DATA_SET_TYPE_DISASTER_ROAMING_INFORMATION_UPDATE_DATA: _ClassVar[UeParametersUpdateDataSetType]
    UE_PARAMETERS_UPDATE_DATA_SET_TYPE_ME_ROUTING_INDICATOR_UPDATE_DATA: _ClassVar[UeParametersUpdateDataSetType]
    UE_PARAMETERS_UPDATE_DATA_SET_TYPE_PROTECTED_UE_PARAMETERS_UPDATE_HEADER_INFORMATION: _ClassVar[UeParametersUpdateDataSetType]

class ExtendedRejectedNssaiTypeOfList(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    EXTENDED_REJECTED_NSSAI_TYPE_OF_LIST_WITHOUT_BACK_OFF_TIMER: _ClassVar[ExtendedRejectedNssaiTypeOfList]
    EXTENDED_REJECTED_NSSAI_TYPE_OF_LIST_WITH_BACK_OFF_TIMER: _ClassVar[ExtendedRejectedNssaiTypeOfList]

class ExtendedRejectedNssaiCauseValue(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    EXTENDED_REJECTED_NSSAI_CAUSE_VALUE_NOT_AVAILABLE_IN_CURRENT_PLMN_OR_SNPN: _ClassVar[ExtendedRejectedNssaiCauseValue]
    EXTENDED_REJECTED_NSSAI_CAUSE_VALUE_NOT_AVAILABLE_IN_CURRENT_REGISTRATION_AREA: _ClassVar[ExtendedRejectedNssaiCauseValue]
    EXTENDED_REJECTED_NSSAI_CAUSE_VALUE_NOT_AVAILABLE_DUE_TO_FAILED_OR_REVOKED_NSSAA: _ClassVar[ExtendedRejectedNssaiCauseValue]
    EXTENDED_REJECTED_NSSAI_CAUSE_VALUE_NOT_AVAILABLE_DUE_TO_MAXIMUM_NUMBER_OF_UES_REACHED: _ClassVar[ExtendedRejectedNssaiCauseValue]

class PagingRestrictionType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PAGING_RESTRICTION_TYPE_RESERVED_0: _ClassVar[PagingRestrictionType]
    PAGING_RESTRICTION_TYPE_ALL_PAGING_RESTRICTED: _ClassVar[PagingRestrictionType]
    PAGING_RESTRICTION_TYPE_ALL_PAGING_RESTRICTED_EXCEPT_VOICE: _ClassVar[PagingRestrictionType]
    PAGING_RESTRICTION_TYPE_ALL_PAGING_RESTRICTED_EXCEPT_SPECIFIED_PDU_SESSIONS: _ClassVar[PagingRestrictionType]
    PAGING_RESTRICTION_TYPE_ALL_PAGING_RESTRICTED_EXCEPT_VOICE_AND_SPECIFIED_PDU_SESSIONS: _ClassVar[PagingRestrictionType]

class PeipsAssistanceInformationType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PEIPS_ASSISTANCE_INFORMATION_TYPE_PAGING_SUBGROUP_ID: _ClassVar[PeipsAssistanceInformationType]
    PEIPS_ASSISTANCE_INFORMATION_TYPE_UE_PAGING_PROBABILITY: _ClassVar[PeipsAssistanceInformationType]

class PeipsUePagingProbability(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PEIPS_UE_PAGING_PROBABILITY_P00: _ClassVar[PeipsUePagingProbability]
    PEIPS_UE_PAGING_PROBABILITY_P05: _ClassVar[PeipsUePagingProbability]
    PEIPS_UE_PAGING_PROBABILITY_P10: _ClassVar[PeipsUePagingProbability]
    PEIPS_UE_PAGING_PROBABILITY_P15: _ClassVar[PeipsUePagingProbability]
    PEIPS_UE_PAGING_PROBABILITY_P20: _ClassVar[PeipsUePagingProbability]
    PEIPS_UE_PAGING_PROBABILITY_P25: _ClassVar[PeipsUePagingProbability]
    PEIPS_UE_PAGING_PROBABILITY_P30: _ClassVar[PeipsUePagingProbability]
    PEIPS_UE_PAGING_PROBABILITY_P35: _ClassVar[PeipsUePagingProbability]
    PEIPS_UE_PAGING_PROBABILITY_P40: _ClassVar[PeipsUePagingProbability]
    PEIPS_UE_PAGING_PROBABILITY_P45: _ClassVar[PeipsUePagingProbability]
    PEIPS_UE_PAGING_PROBABILITY_P50: _ClassVar[PeipsUePagingProbability]
    PEIPS_UE_PAGING_PROBABILITY_P55: _ClassVar[PeipsUePagingProbability]
    PEIPS_UE_PAGING_PROBABILITY_P60: _ClassVar[PeipsUePagingProbability]
    PEIPS_UE_PAGING_PROBABILITY_P65: _ClassVar[PeipsUePagingProbability]
    PEIPS_UE_PAGING_PROBABILITY_P70: _ClassVar[PeipsUePagingProbability]
    PEIPS_UE_PAGING_PROBABILITY_P75: _ClassVar[PeipsUePagingProbability]
    PEIPS_UE_PAGING_PROBABILITY_P80: _ClassVar[PeipsUePagingProbability]
    PEIPS_UE_PAGING_PROBABILITY_P85: _ClassVar[PeipsUePagingProbability]
    PEIPS_UE_PAGING_PROBABILITY_P90: _ClassVar[PeipsUePagingProbability]
    PEIPS_UE_PAGING_PROBABILITY_P95: _ClassVar[PeipsUePagingProbability]
    PEIPS_UE_PAGING_PROBABILITY_P100: _ClassVar[PeipsUePagingProbability]

class ExtendedCagValidityInformationIndicator(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    EXTENDED_CAG_VALIDITY_INFORMATION_INDICATOR_ABSENT: _ClassVar[ExtendedCagValidityInformationIndicator]
    EXTENDED_CAG_VALIDITY_INFORMATION_INDICATOR_PRESENT: _ClassVar[ExtendedCagValidityInformationIndicator]

class RelayKeyUeIdType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RELAY_KEY_UE_ID_TYPE_SUCI: _ClassVar[RelayKeyUeIdType]
    RELAY_KEY_UE_ID_TYPE_CP_PRUK_ID: _ClassVar[RelayKeyUeIdType]

class N3iwfIdentifierType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    N3IWF_IDENTIFIER_TYPE_RESERVED_0: _ClassVar[N3iwfIdentifierType]
    N3IWF_IDENTIFIER_TYPE_IPV4: _ClassVar[N3iwfIdentifierType]
    N3IWF_IDENTIFIER_TYPE_IPV6: _ClassVar[N3iwfIdentifierType]
    N3IWF_IDENTIFIER_TYPE_IPV4V6: _ClassVar[N3iwfIdentifierType]
    N3IWF_IDENTIFIER_TYPE_FQDN: _ClassVar[N3iwfIdentifierType]
FIVE_GS_MOBILE_IDENTITY_TYPE_NO_IDENTITY: FiveGsMobileIdentityType
FIVE_GS_MOBILE_IDENTITY_TYPE_SUCI: FiveGsMobileIdentityType
FIVE_GS_MOBILE_IDENTITY_TYPE_5G_GUTI: FiveGsMobileIdentityType
FIVE_GS_MOBILE_IDENTITY_TYPE_IMEI: FiveGsMobileIdentityType
FIVE_GS_MOBILE_IDENTITY_TYPE_5G_S_TMSI: FiveGsMobileIdentityType
FIVE_GS_MOBILE_IDENTITY_TYPE_IMEISV: FiveGsMobileIdentityType
FIVE_GS_MOBILE_IDENTITY_TYPE_MAC_ADDRESS: FiveGsMobileIdentityType
FIVE_GS_MOBILE_IDENTITY_TYPE_EUI_64: FiveGsMobileIdentityType
SUPI_FORMAT_IMSI: SupiFormat
SUPI_FORMAT_NETWORK_SPECIFIC_IDENTIFIER: SupiFormat
SUPI_FORMAT_GCI: SupiFormat
SUPI_FORMAT_GLI: SupiFormat
PROTECTION_SCHEME_ID_NULL_SCHEME: ProtectionSchemeId
PROTECTION_SCHEME_ID_ECIES_SCHEME_PROFILE_A: ProtectionSchemeId
PROTECTION_SCHEME_ID_ECIES_SCHEME_PROFILE_B: ProtectionSchemeId
PROTECTION_SCHEME_ID_OPERATOR_SPECIFIC_12: ProtectionSchemeId
PROTECTION_SCHEME_ID_OPERATOR_SPECIFIC_13: ProtectionSchemeId
PROTECTION_SCHEME_ID_OPERATOR_SPECIFIC_14: ProtectionSchemeId
PROTECTION_SCHEME_ID_OPERATOR_SPECIFIC_15: ProtectionSchemeId
TRACKING_AREA_LIST_TYPE_NON_CONSECUTIVE_TACS_ONE_PLMN: TrackingAreaListType
TRACKING_AREA_LIST_TYPE_CONSECUTIVE_TACS_ONE_PLMN: TrackingAreaListType
TRACKING_AREA_LIST_TYPE_DIFFERENT_PLMNS: TrackingAreaListType
CIOT_DATA_CONTAINER_DATA_TYPE_CONTROL_PLANE_USER_DATA: CiotDataContainerDataType
CIOT_DATA_CONTAINER_DATA_TYPE_SMS: CiotDataContainerDataType
CIOT_DATA_CONTAINER_DATA_TYPE_LOCATION_SERVICES_MESSAGE_CONTAINER: CiotDataContainerDataType
CIOT_DOWNLINK_DATA_EXPECTED_NO_INFORMATION_AVAILABLE: CiotDownlinkDataExpected
CIOT_DOWNLINK_DATA_EXPECTED_NO_FURTHER_UPLINK_AND_NO_FURTHER_DOWNLINK: CiotDownlinkDataExpected
CIOT_DOWNLINK_DATA_EXPECTED_ONLY_SINGLE_DOWNLINK_AND_NO_FURTHER_UPLINK: CiotDownlinkDataExpected
CIOT_PDU_SESSION_IDENTITY_NO_PDU_SESSION_IDENTITY_ASSIGNED: CiotPduSessionIdentity
CIOT_PDU_SESSION_IDENTITY_PDU_SESSION_IDENTITY_VALUE_1: CiotPduSessionIdentity
CIOT_PDU_SESSION_IDENTITY_PDU_SESSION_IDENTITY_VALUE_2: CiotPduSessionIdentity
CIOT_PDU_SESSION_IDENTITY_PDU_SESSION_IDENTITY_VALUE_3: CiotPduSessionIdentity
CIOT_PDU_SESSION_IDENTITY_PDU_SESSION_IDENTITY_VALUE_4: CiotPduSessionIdentity
CIOT_PDU_SESSION_IDENTITY_PDU_SESSION_IDENTITY_VALUE_5: CiotPduSessionIdentity
CIOT_PDU_SESSION_IDENTITY_PDU_SESSION_IDENTITY_VALUE_6: CiotPduSessionIdentity
CIOT_PDU_SESSION_IDENTITY_PDU_SESSION_IDENTITY_VALUE_7: CiotPduSessionIdentity
OPERATOR_DEFINED_ACCESS_CATEGORY_CRITERIA_TYPE_DNN: OperatorDefinedAccessCategoryCriteriaType
OPERATOR_DEFINED_ACCESS_CATEGORY_CRITERIA_TYPE_OS_ID_AND_OS_APP_ID: OperatorDefinedAccessCategoryCriteriaType
OPERATOR_DEFINED_ACCESS_CATEGORY_CRITERIA_TYPE_SNSSAI: OperatorDefinedAccessCategoryCriteriaType
OPERATOR_DEFINED_STANDARDIZED_ACCESS_CATEGORY_ACCESS_CATEGORY_NUMBER_0: OperatorDefinedStandardizedAccessCategory
OPERATOR_DEFINED_STANDARDIZED_ACCESS_CATEGORY_ACCESS_CATEGORY_NUMBER_1: OperatorDefinedStandardizedAccessCategory
OPERATOR_DEFINED_STANDARDIZED_ACCESS_CATEGORY_ACCESS_CATEGORY_NUMBER_2: OperatorDefinedStandardizedAccessCategory
OPERATOR_DEFINED_STANDARDIZED_ACCESS_CATEGORY_ACCESS_CATEGORY_NUMBER_3: OperatorDefinedStandardizedAccessCategory
OPERATOR_DEFINED_STANDARDIZED_ACCESS_CATEGORY_ACCESS_CATEGORY_NUMBER_4: OperatorDefinedStandardizedAccessCategory
OPERATOR_DEFINED_STANDARDIZED_ACCESS_CATEGORY_ACCESS_CATEGORY_NUMBER_5: OperatorDefinedStandardizedAccessCategory
OPERATOR_DEFINED_STANDARDIZED_ACCESS_CATEGORY_ACCESS_CATEGORY_NUMBER_6: OperatorDefinedStandardizedAccessCategory
OPERATOR_DEFINED_STANDARDIZED_ACCESS_CATEGORY_ACCESS_CATEGORY_NUMBER_7: OperatorDefinedStandardizedAccessCategory
OPERATOR_DEFINED_STANDARDIZED_ACCESS_CATEGORY_ACCESS_CATEGORY_NUMBER_9: OperatorDefinedStandardizedAccessCategory
OPERATOR_DEFINED_STANDARDIZED_ACCESS_CATEGORY_ACCESS_CATEGORY_NUMBER_10: OperatorDefinedStandardizedAccessCategory
PAYLOAD_CONTAINER_EVENT_NOTIFICATION_INDICATOR_TYPE_SRVCC_HANDOVER_CANCELLED_IMS_SESSION_REESTABLISHMENT_REQUIRED: PayloadContainerEventNotificationIndicatorType
PAYLOAD_CONTAINER_OPTIONAL_IE_TYPE_RESERVED_0: PayloadContainerOptionalIeType
PAYLOAD_CONTAINER_OPTIONAL_IE_TYPE_PDU_SESSION_ID: PayloadContainerOptionalIeType
PAYLOAD_CONTAINER_OPTIONAL_IE_TYPE_ADDITIONAL_INFORMATION: PayloadContainerOptionalIeType
PAYLOAD_CONTAINER_OPTIONAL_IE_TYPE_5GMM_CAUSE: PayloadContainerOptionalIeType
PAYLOAD_CONTAINER_OPTIONAL_IE_TYPE_BACK_OFF_TIMER_VALUE: PayloadContainerOptionalIeType
PAYLOAD_CONTAINER_OPTIONAL_IE_TYPE_OLD_PDU_SESSION_ID: PayloadContainerOptionalIeType
PAYLOAD_CONTAINER_OPTIONAL_IE_TYPE_REQUEST_TYPE: PayloadContainerOptionalIeType
PAYLOAD_CONTAINER_OPTIONAL_IE_TYPE_SNSSAI: PayloadContainerOptionalIeType
PAYLOAD_CONTAINER_OPTIONAL_IE_TYPE_DNN: PayloadContainerOptionalIeType
PAYLOAD_CONTAINER_OPTIONAL_IE_TYPE_RELEASE_ASSISTANCE_INDICATION: PayloadContainerOptionalIeType
PAYLOAD_CONTAINER_OPTIONAL_IE_TYPE_MA_PDU_SESSION_INFORMATION: PayloadContainerOptionalIeType
REJECTED_NSSAI_CAUSE_VALUE_NOT_AVAILABLE_IN_CURRENT_PLMN_OR_SNPN: RejectedNssaiCauseValue
REJECTED_NSSAI_CAUSE_VALUE_NOT_AVAILABLE_IN_CURRENT_REGISTRATION_AREA: RejectedNssaiCauseValue
REJECTED_NSSAI_CAUSE_VALUE_NOT_AVAILABLE_DUE_TO_FAILED_OR_REVOKED_NSSAA: RejectedNssaiCauseValue
SERVICE_AREA_LIST_TYPE_OF_LIST_NON_CONSECUTIVE_TACS_ONE_PLMN: ServiceAreaListTypeOfList
SERVICE_AREA_LIST_TYPE_OF_LIST_CONSECUTIVE_TACS_ONE_PLMN: ServiceAreaListTypeOfList
SERVICE_AREA_LIST_TYPE_OF_LIST_DIFFERENT_PLMNS: ServiceAreaListTypeOfList
SERVICE_AREA_LIST_TYPE_OF_LIST_ALL_TAIS_IN_ALLOWED_AREA: ServiceAreaListTypeOfList
SOR_DATA_TYPE_STEERING_OF_ROAMING_INFORMATION: SorDataType
SOR_DATA_TYPE_ACKNOWLEDGEMENT: SorDataType
SOR_CMCI_CRITERION_TYPE_SPARE_0: SorCmciCriterionType
SOR_CMCI_CRITERION_TYPE_DNN: SorCmciCriterionType
SOR_CMCI_CRITERION_TYPE_SNSSAI_SST: SorCmciCriterionType
SOR_CMCI_CRITERION_TYPE_SNSSAI_SST_AND_SD: SorCmciCriterionType
SOR_CMCI_CRITERION_TYPE_IMS_REGISTRATION_RELATED_SIGNALLING: SorCmciCriterionType
SOR_CMCI_CRITERION_TYPE_MMTEL_VOICE_CALL: SorCmciCriterionType
SOR_CMCI_CRITERION_TYPE_MMTEL_VIDEO_CALL: SorCmciCriterionType
SOR_CMCI_CRITERION_TYPE_SMS_OVER_NAS_OR_SMS_OVER_IP: SorCmciCriterionType
SOR_CMCI_CRITERION_TYPE_SOR_SECURITY_CHECK_NOT_SUCCESSFUL: SorCmciCriterionType
SOR_CMCI_CRITERION_TYPE_MATCH_ALL: SorCmciCriterionType
UE_PARAMETERS_UPDATE_DATA_TYPE_UPDATE_LIST: UeParametersUpdateDataType
UE_PARAMETERS_UPDATE_DATA_TYPE_ACKNOWLEDGEMENT: UeParametersUpdateDataType
UE_PARAMETERS_UPDATE_DATA_SET_TYPE_RESERVED_0: UeParametersUpdateDataSetType
UE_PARAMETERS_UPDATE_DATA_SET_TYPE_ROUTING_INDICATOR_UPDATE_DATA: UeParametersUpdateDataSetType
UE_PARAMETERS_UPDATE_DATA_SET_TYPE_DEFAULT_CONFIGURED_NSSAI_UPDATE_DATA: UeParametersUpdateDataSetType
UE_PARAMETERS_UPDATE_DATA_SET_TYPE_DISASTER_ROAMING_INFORMATION_UPDATE_DATA: UeParametersUpdateDataSetType
UE_PARAMETERS_UPDATE_DATA_SET_TYPE_ME_ROUTING_INDICATOR_UPDATE_DATA: UeParametersUpdateDataSetType
UE_PARAMETERS_UPDATE_DATA_SET_TYPE_PROTECTED_UE_PARAMETERS_UPDATE_HEADER_INFORMATION: UeParametersUpdateDataSetType
EXTENDED_REJECTED_NSSAI_TYPE_OF_LIST_WITHOUT_BACK_OFF_TIMER: ExtendedRejectedNssaiTypeOfList
EXTENDED_REJECTED_NSSAI_TYPE_OF_LIST_WITH_BACK_OFF_TIMER: ExtendedRejectedNssaiTypeOfList
EXTENDED_REJECTED_NSSAI_CAUSE_VALUE_NOT_AVAILABLE_IN_CURRENT_PLMN_OR_SNPN: ExtendedRejectedNssaiCauseValue
EXTENDED_REJECTED_NSSAI_CAUSE_VALUE_NOT_AVAILABLE_IN_CURRENT_REGISTRATION_AREA: ExtendedRejectedNssaiCauseValue
EXTENDED_REJECTED_NSSAI_CAUSE_VALUE_NOT_AVAILABLE_DUE_TO_FAILED_OR_REVOKED_NSSAA: ExtendedRejectedNssaiCauseValue
EXTENDED_REJECTED_NSSAI_CAUSE_VALUE_NOT_AVAILABLE_DUE_TO_MAXIMUM_NUMBER_OF_UES_REACHED: ExtendedRejectedNssaiCauseValue
PAGING_RESTRICTION_TYPE_RESERVED_0: PagingRestrictionType
PAGING_RESTRICTION_TYPE_ALL_PAGING_RESTRICTED: PagingRestrictionType
PAGING_RESTRICTION_TYPE_ALL_PAGING_RESTRICTED_EXCEPT_VOICE: PagingRestrictionType
PAGING_RESTRICTION_TYPE_ALL_PAGING_RESTRICTED_EXCEPT_SPECIFIED_PDU_SESSIONS: PagingRestrictionType
PAGING_RESTRICTION_TYPE_ALL_PAGING_RESTRICTED_EXCEPT_VOICE_AND_SPECIFIED_PDU_SESSIONS: PagingRestrictionType
PEIPS_ASSISTANCE_INFORMATION_TYPE_PAGING_SUBGROUP_ID: PeipsAssistanceInformationType
PEIPS_ASSISTANCE_INFORMATION_TYPE_UE_PAGING_PROBABILITY: PeipsAssistanceInformationType
PEIPS_UE_PAGING_PROBABILITY_P00: PeipsUePagingProbability
PEIPS_UE_PAGING_PROBABILITY_P05: PeipsUePagingProbability
PEIPS_UE_PAGING_PROBABILITY_P10: PeipsUePagingProbability
PEIPS_UE_PAGING_PROBABILITY_P15: PeipsUePagingProbability
PEIPS_UE_PAGING_PROBABILITY_P20: PeipsUePagingProbability
PEIPS_UE_PAGING_PROBABILITY_P25: PeipsUePagingProbability
PEIPS_UE_PAGING_PROBABILITY_P30: PeipsUePagingProbability
PEIPS_UE_PAGING_PROBABILITY_P35: PeipsUePagingProbability
PEIPS_UE_PAGING_PROBABILITY_P40: PeipsUePagingProbability
PEIPS_UE_PAGING_PROBABILITY_P45: PeipsUePagingProbability
PEIPS_UE_PAGING_PROBABILITY_P50: PeipsUePagingProbability
PEIPS_UE_PAGING_PROBABILITY_P55: PeipsUePagingProbability
PEIPS_UE_PAGING_PROBABILITY_P60: PeipsUePagingProbability
PEIPS_UE_PAGING_PROBABILITY_P65: PeipsUePagingProbability
PEIPS_UE_PAGING_PROBABILITY_P70: PeipsUePagingProbability
PEIPS_UE_PAGING_PROBABILITY_P75: PeipsUePagingProbability
PEIPS_UE_PAGING_PROBABILITY_P80: PeipsUePagingProbability
PEIPS_UE_PAGING_PROBABILITY_P85: PeipsUePagingProbability
PEIPS_UE_PAGING_PROBABILITY_P90: PeipsUePagingProbability
PEIPS_UE_PAGING_PROBABILITY_P95: PeipsUePagingProbability
PEIPS_UE_PAGING_PROBABILITY_P100: PeipsUePagingProbability
EXTENDED_CAG_VALIDITY_INFORMATION_INDICATOR_ABSENT: ExtendedCagValidityInformationIndicator
EXTENDED_CAG_VALIDITY_INFORMATION_INDICATOR_PRESENT: ExtendedCagValidityInformationIndicator
RELAY_KEY_UE_ID_TYPE_SUCI: RelayKeyUeIdType
RELAY_KEY_UE_ID_TYPE_CP_PRUK_ID: RelayKeyUeIdType
N3IWF_IDENTIFIER_TYPE_RESERVED_0: N3iwfIdentifierType
N3IWF_IDENTIFIER_TYPE_IPV4: N3iwfIdentifierType
N3IWF_IDENTIFIER_TYPE_IPV6: N3iwfIdentifierType
N3IWF_IDENTIFIER_TYPE_IPV4V6: N3iwfIdentifierType
N3IWF_IDENTIFIER_TYPE_FQDN: N3iwfIdentifierType

class FiveGmmCapability(_message.Message):
    __slots__ = ("s1_mode", "ho_attach", "lpp", "restrict_ec", "five_g_cp_cio_t", "n3_data", "five_g_iphc_cp_cio_t", "sgc", "five_gs_rvcc", "five_g_up_cio_t", "v2_x_uu", "v2_xcepc5", "v2_xcnpc5", "five_g_lcs", "nssaa", "racs", "cag", "wusa", "multiple_up", "five_g_ehc_cp_cio_t", "er_nssai", "n_5_g_pro_se_dd", "n_5_g_pro_se_dc", "n_5_g_pro_se_l2relay", "n_5_g_pro_se_l3relay", "n_5_g_pro_se_l2rmt", "n_5_g_pro_se_l3rmt", "nr_pssi", "ncr", "piv", "rpr", "pr", "nssrg", "mint", "event_notification", "ssnpnsi", "ex_cag", "nsag", "uas", "mpsiu", "rcmap", "rcman", "esi", "eci", "rantiming", "ladn_ds", "nsr", "sbts", "a2_xepc5", "a2_xnpc5", "un_per", "sbns", "rslps", "n_5_g_pro_se_l2_u2_u_relay", "n_5_g_pro_se_l3_u2_u_relay", "n_5_g_pro_se_l2end", "n_5_g_pro_se_l3end", "rslp", "pns", "lcs_upp", "supl", "temp_ns", "slvi", "a2_x_uu", "mcsiu", "nvl_satnr", "rslpl", "nsuc", "rslpvu", "rslppu", "atuc", "lp_wuspsai_si", "ophpae", "n_5_g_pro_se_mci", "mlcsup", "n_5_g_pro_se_l3_imrelay", "n_5_g_pro_se_l2_imrelay", "mint_eps", "ef5_l", "lwd")
    S1_MODE_FIELD_NUMBER: _ClassVar[int]
    HO_ATTACH_FIELD_NUMBER: _ClassVar[int]
    LPP_FIELD_NUMBER: _ClassVar[int]
    RESTRICT_EC_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_CP_CIO_T_FIELD_NUMBER: _ClassVar[int]
    N3_DATA_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_IPHC_CP_CIO_T_FIELD_NUMBER: _ClassVar[int]
    SGC_FIELD_NUMBER: _ClassVar[int]
    FIVE_GS_RVCC_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_UP_CIO_T_FIELD_NUMBER: _ClassVar[int]
    V2_X_UU_FIELD_NUMBER: _ClassVar[int]
    V2_XCEPC5_FIELD_NUMBER: _ClassVar[int]
    V2_XCNPC5_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_LCS_FIELD_NUMBER: _ClassVar[int]
    NSSAA_FIELD_NUMBER: _ClassVar[int]
    RACS_FIELD_NUMBER: _ClassVar[int]
    CAG_FIELD_NUMBER: _ClassVar[int]
    WUSA_FIELD_NUMBER: _ClassVar[int]
    MULTIPLE_UP_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_EHC_CP_CIO_T_FIELD_NUMBER: _ClassVar[int]
    ER_NSSAI_FIELD_NUMBER: _ClassVar[int]
    N_5_G_PRO_SE_DD_FIELD_NUMBER: _ClassVar[int]
    N_5_G_PRO_SE_DC_FIELD_NUMBER: _ClassVar[int]
    N_5_G_PRO_SE_L2RELAY_FIELD_NUMBER: _ClassVar[int]
    N_5_G_PRO_SE_L3RELAY_FIELD_NUMBER: _ClassVar[int]
    N_5_G_PRO_SE_L2RMT_FIELD_NUMBER: _ClassVar[int]
    N_5_G_PRO_SE_L3RMT_FIELD_NUMBER: _ClassVar[int]
    NR_PSSI_FIELD_NUMBER: _ClassVar[int]
    NCR_FIELD_NUMBER: _ClassVar[int]
    PIV_FIELD_NUMBER: _ClassVar[int]
    RPR_FIELD_NUMBER: _ClassVar[int]
    PR_FIELD_NUMBER: _ClassVar[int]
    NSSRG_FIELD_NUMBER: _ClassVar[int]
    MINT_FIELD_NUMBER: _ClassVar[int]
    EVENT_NOTIFICATION_FIELD_NUMBER: _ClassVar[int]
    SSNPNSI_FIELD_NUMBER: _ClassVar[int]
    EX_CAG_FIELD_NUMBER: _ClassVar[int]
    NSAG_FIELD_NUMBER: _ClassVar[int]
    UAS_FIELD_NUMBER: _ClassVar[int]
    MPSIU_FIELD_NUMBER: _ClassVar[int]
    RCMAP_FIELD_NUMBER: _ClassVar[int]
    RCMAN_FIELD_NUMBER: _ClassVar[int]
    ESI_FIELD_NUMBER: _ClassVar[int]
    ECI_FIELD_NUMBER: _ClassVar[int]
    RANTIMING_FIELD_NUMBER: _ClassVar[int]
    LADN_DS_FIELD_NUMBER: _ClassVar[int]
    NSR_FIELD_NUMBER: _ClassVar[int]
    SBTS_FIELD_NUMBER: _ClassVar[int]
    A2_XEPC5_FIELD_NUMBER: _ClassVar[int]
    A2_XNPC5_FIELD_NUMBER: _ClassVar[int]
    UN_PER_FIELD_NUMBER: _ClassVar[int]
    SBNS_FIELD_NUMBER: _ClassVar[int]
    RSLPS_FIELD_NUMBER: _ClassVar[int]
    N_5_G_PRO_SE_L2_U2_U_RELAY_FIELD_NUMBER: _ClassVar[int]
    N_5_G_PRO_SE_L3_U2_U_RELAY_FIELD_NUMBER: _ClassVar[int]
    N_5_G_PRO_SE_L2END_FIELD_NUMBER: _ClassVar[int]
    N_5_G_PRO_SE_L3END_FIELD_NUMBER: _ClassVar[int]
    RSLP_FIELD_NUMBER: _ClassVar[int]
    PNS_FIELD_NUMBER: _ClassVar[int]
    LCS_UPP_FIELD_NUMBER: _ClassVar[int]
    SUPL_FIELD_NUMBER: _ClassVar[int]
    TEMP_NS_FIELD_NUMBER: _ClassVar[int]
    SLVI_FIELD_NUMBER: _ClassVar[int]
    A2_X_UU_FIELD_NUMBER: _ClassVar[int]
    MCSIU_FIELD_NUMBER: _ClassVar[int]
    NVL_SATNR_FIELD_NUMBER: _ClassVar[int]
    RSLPL_FIELD_NUMBER: _ClassVar[int]
    NSUC_FIELD_NUMBER: _ClassVar[int]
    RSLPVU_FIELD_NUMBER: _ClassVar[int]
    RSLPPU_FIELD_NUMBER: _ClassVar[int]
    ATUC_FIELD_NUMBER: _ClassVar[int]
    LP_WUSPSAI_SI_FIELD_NUMBER: _ClassVar[int]
    OPHPAE_FIELD_NUMBER: _ClassVar[int]
    N_5_G_PRO_SE_MCI_FIELD_NUMBER: _ClassVar[int]
    MLCSUP_FIELD_NUMBER: _ClassVar[int]
    N_5_G_PRO_SE_L3_IMRELAY_FIELD_NUMBER: _ClassVar[int]
    N_5_G_PRO_SE_L2_IMRELAY_FIELD_NUMBER: _ClassVar[int]
    MINT_EPS_FIELD_NUMBER: _ClassVar[int]
    EF5_L_FIELD_NUMBER: _ClassVar[int]
    LWD_FIELD_NUMBER: _ClassVar[int]
    s1_mode: bool
    ho_attach: bool
    lpp: bool
    restrict_ec: bool
    five_g_cp_cio_t: bool
    n3_data: bool
    five_g_iphc_cp_cio_t: bool
    sgc: bool
    five_gs_rvcc: bool
    five_g_up_cio_t: bool
    v2_x_uu: bool
    v2_xcepc5: bool
    v2_xcnpc5: bool
    five_g_lcs: bool
    nssaa: bool
    racs: bool
    cag: bool
    wusa: bool
    multiple_up: bool
    five_g_ehc_cp_cio_t: bool
    er_nssai: bool
    n_5_g_pro_se_dd: bool
    n_5_g_pro_se_dc: bool
    n_5_g_pro_se_l2relay: bool
    n_5_g_pro_se_l3relay: bool
    n_5_g_pro_se_l2rmt: bool
    n_5_g_pro_se_l3rmt: bool
    nr_pssi: bool
    ncr: bool
    piv: bool
    rpr: bool
    pr: bool
    nssrg: bool
    mint: bool
    event_notification: bool
    ssnpnsi: bool
    ex_cag: bool
    nsag: bool
    uas: bool
    mpsiu: bool
    rcmap: bool
    rcman: bool
    esi: bool
    eci: bool
    rantiming: bool
    ladn_ds: bool
    nsr: bool
    sbts: bool
    a2_xepc5: bool
    a2_xnpc5: bool
    un_per: bool
    sbns: bool
    rslps: bool
    n_5_g_pro_se_l2_u2_u_relay: bool
    n_5_g_pro_se_l3_u2_u_relay: bool
    n_5_g_pro_se_l2end: bool
    n_5_g_pro_se_l3end: bool
    rslp: bool
    pns: bool
    lcs_upp: bool
    supl: bool
    temp_ns: bool
    slvi: bool
    a2_x_uu: bool
    mcsiu: bool
    nvl_satnr: bool
    rslpl: bool
    nsuc: bool
    rslpvu: bool
    rslppu: bool
    atuc: bool
    lp_wuspsai_si: bool
    ophpae: bool
    n_5_g_pro_se_mci: bool
    mlcsup: bool
    n_5_g_pro_se_l3_imrelay: bool
    n_5_g_pro_se_l2_imrelay: bool
    mint_eps: bool
    ef5_l: bool
    lwd: bool
    def __init__(self, s1_mode: _Optional[bool] = ..., ho_attach: _Optional[bool] = ..., lpp: _Optional[bool] = ..., restrict_ec: _Optional[bool] = ..., five_g_cp_cio_t: _Optional[bool] = ..., n3_data: _Optional[bool] = ..., five_g_iphc_cp_cio_t: _Optional[bool] = ..., sgc: _Optional[bool] = ..., five_gs_rvcc: _Optional[bool] = ..., five_g_up_cio_t: _Optional[bool] = ..., v2_x_uu: _Optional[bool] = ..., v2_xcepc5: _Optional[bool] = ..., v2_xcnpc5: _Optional[bool] = ..., five_g_lcs: _Optional[bool] = ..., nssaa: _Optional[bool] = ..., racs: _Optional[bool] = ..., cag: _Optional[bool] = ..., wusa: _Optional[bool] = ..., multiple_up: _Optional[bool] = ..., five_g_ehc_cp_cio_t: _Optional[bool] = ..., er_nssai: _Optional[bool] = ..., n_5_g_pro_se_dd: _Optional[bool] = ..., n_5_g_pro_se_dc: _Optional[bool] = ..., n_5_g_pro_se_l2relay: _Optional[bool] = ..., n_5_g_pro_se_l3relay: _Optional[bool] = ..., n_5_g_pro_se_l2rmt: _Optional[bool] = ..., n_5_g_pro_se_l3rmt: _Optional[bool] = ..., nr_pssi: _Optional[bool] = ..., ncr: _Optional[bool] = ..., piv: _Optional[bool] = ..., rpr: _Optional[bool] = ..., pr: _Optional[bool] = ..., nssrg: _Optional[bool] = ..., mint: _Optional[bool] = ..., event_notification: _Optional[bool] = ..., ssnpnsi: _Optional[bool] = ..., ex_cag: _Optional[bool] = ..., nsag: _Optional[bool] = ..., uas: _Optional[bool] = ..., mpsiu: _Optional[bool] = ..., rcmap: _Optional[bool] = ..., rcman: _Optional[bool] = ..., esi: _Optional[bool] = ..., eci: _Optional[bool] = ..., rantiming: _Optional[bool] = ..., ladn_ds: _Optional[bool] = ..., nsr: _Optional[bool] = ..., sbts: _Optional[bool] = ..., a2_xepc5: _Optional[bool] = ..., a2_xnpc5: _Optional[bool] = ..., un_per: _Optional[bool] = ..., sbns: _Optional[bool] = ..., rslps: _Optional[bool] = ..., n_5_g_pro_se_l2_u2_u_relay: _Optional[bool] = ..., n_5_g_pro_se_l3_u2_u_relay: _Optional[bool] = ..., n_5_g_pro_se_l2end: _Optional[bool] = ..., n_5_g_pro_se_l3end: _Optional[bool] = ..., rslp: _Optional[bool] = ..., pns: _Optional[bool] = ..., lcs_upp: _Optional[bool] = ..., supl: _Optional[bool] = ..., temp_ns: _Optional[bool] = ..., slvi: _Optional[bool] = ..., a2_x_uu: _Optional[bool] = ..., mcsiu: _Optional[bool] = ..., nvl_satnr: _Optional[bool] = ..., rslpl: _Optional[bool] = ..., nsuc: _Optional[bool] = ..., rslpvu: _Optional[bool] = ..., rslppu: _Optional[bool] = ..., atuc: _Optional[bool] = ..., lp_wuspsai_si: _Optional[bool] = ..., ophpae: _Optional[bool] = ..., n_5_g_pro_se_mci: _Optional[bool] = ..., mlcsup: _Optional[bool] = ..., n_5_g_pro_se_l3_imrelay: _Optional[bool] = ..., n_5_g_pro_se_l2_imrelay: _Optional[bool] = ..., mint_eps: _Optional[bool] = ..., ef5_l: _Optional[bool] = ..., lwd: _Optional[bool] = ...) -> None: ...

class FiveGmmCause(_message.Message):
    __slots__ = ("cause_value",)
    CAUSE_VALUE_FIELD_NUMBER: _ClassVar[int]
    cause_value: _nas_5gmm_common_pb2.FiveGmmCauseValue
    def __init__(self, cause_value: _Optional[_Union[_nas_5gmm_common_pb2.FiveGmmCauseValue, str]] = ...) -> None: ...

class FiveGsDrxParameters(_message.Message):
    __slots__ = ("drx_value",)
    DRX_VALUE_FIELD_NUMBER: _ClassVar[int]
    drx_value: _nas_5gmm_common_pb2.FiveGsDrxValue
    def __init__(self, drx_value: _Optional[_Union[_nas_5gmm_common_pb2.FiveGsDrxValue, str]] = ...) -> None: ...

class FiveGsIdentityType(_message.Message):
    __slots__ = ("type_ofidentity",)
    TYPE_OFIDENTITY_FIELD_NUMBER: _ClassVar[int]
    type_ofidentity: _nas_5gmm_common_pb2.FiveGsIdentityTypeValue
    def __init__(self, type_ofidentity: _Optional[_Union[_nas_5gmm_common_pb2.FiveGsIdentityTypeValue, str]] = ...) -> None: ...

class FiveGsMobileIdentity(_message.Message):
    __slots__ = ("type_of_identity", "guti_or_stmsi_fixed_bits", "identity_digit_1", "odd_even_indication", "supi_format", "suci_spare_bit8", "suci_spare_bit4", "mauri", "mac_spare_bits", "no_identity_spare_bits", "eui64_spare_bits", "five_g_guti", "imei_or_imeisv", "suci", "five_g_s_tmsi", "mac_address", "eui64", "no_identity")
    TYPE_OF_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    GUTI_OR_STMSI_FIXED_BITS_FIELD_NUMBER: _ClassVar[int]
    IDENTITY_DIGIT_1_FIELD_NUMBER: _ClassVar[int]
    ODD_EVEN_INDICATION_FIELD_NUMBER: _ClassVar[int]
    SUPI_FORMAT_FIELD_NUMBER: _ClassVar[int]
    SUCI_SPARE_BIT8_FIELD_NUMBER: _ClassVar[int]
    SUCI_SPARE_BIT4_FIELD_NUMBER: _ClassVar[int]
    MAURI_FIELD_NUMBER: _ClassVar[int]
    MAC_SPARE_BITS_FIELD_NUMBER: _ClassVar[int]
    NO_IDENTITY_SPARE_BITS_FIELD_NUMBER: _ClassVar[int]
    EUI64_SPARE_BITS_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_GUTI_FIELD_NUMBER: _ClassVar[int]
    IMEI_OR_IMEISV_FIELD_NUMBER: _ClassVar[int]
    SUCI_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_S_TMSI_FIELD_NUMBER: _ClassVar[int]
    MAC_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    EUI64_FIELD_NUMBER: _ClassVar[int]
    NO_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    type_of_identity: FiveGsMobileIdentityType
    guti_or_stmsi_fixed_bits: int
    identity_digit_1: int
    odd_even_indication: bool
    supi_format: SupiFormat
    suci_spare_bit8: int
    suci_spare_bit4: int
    mauri: bool
    mac_spare_bits: int
    no_identity_spare_bits: int
    eui64_spare_bits: int
    five_g_guti: FiveGsGutiIdentity
    imei_or_imeisv: ImeiOrImeisvIdentity
    suci: SuciIdentity
    five_g_s_tmsi: FiveGsSTmsiIdentity
    mac_address: MacAddressIdentity
    eui64: Eui64Identity
    no_identity: NoIdentity
    def __init__(self, type_of_identity: _Optional[_Union[FiveGsMobileIdentityType, str]] = ..., guti_or_stmsi_fixed_bits: _Optional[int] = ..., identity_digit_1: _Optional[int] = ..., odd_even_indication: _Optional[bool] = ..., supi_format: _Optional[_Union[SupiFormat, str]] = ..., suci_spare_bit8: _Optional[int] = ..., suci_spare_bit4: _Optional[int] = ..., mauri: _Optional[bool] = ..., mac_spare_bits: _Optional[int] = ..., no_identity_spare_bits: _Optional[int] = ..., eui64_spare_bits: _Optional[int] = ..., five_g_guti: _Optional[_Union[FiveGsGutiIdentity, _Mapping[_Any, _Any]]] = ..., imei_or_imeisv: _Optional[_Union[ImeiOrImeisvIdentity, _Mapping[_Any, _Any]]] = ..., suci: _Optional[_Union[SuciIdentity, _Mapping[_Any, _Any]]] = ..., five_g_s_tmsi: _Optional[_Union[FiveGsSTmsiIdentity, _Mapping[_Any, _Any]]] = ..., mac_address: _Optional[_Union[MacAddressIdentity, _Mapping[_Any, _Any]]] = ..., eui64: _Optional[_Union[Eui64Identity, _Mapping[_Any, _Any]]] = ..., no_identity: _Optional[_Union[NoIdentity, _Mapping[_Any, _Any]]] = ...) -> None: ...

class FiveGsGutiIdentity(_message.Message):
    __slots__ = ("mcc_digit_1", "mcc_digit_2", "mcc_digit_3", "mnc_digit_3", "mnc_digit_1", "mnc_digit_2", "amf_region_id", "amf_set_id", "amf_pointer", "five_g_tmsi")
    MCC_DIGIT_1_FIELD_NUMBER: _ClassVar[int]
    MCC_DIGIT_2_FIELD_NUMBER: _ClassVar[int]
    MCC_DIGIT_3_FIELD_NUMBER: _ClassVar[int]
    MNC_DIGIT_3_FIELD_NUMBER: _ClassVar[int]
    MNC_DIGIT_1_FIELD_NUMBER: _ClassVar[int]
    MNC_DIGIT_2_FIELD_NUMBER: _ClassVar[int]
    AMF_REGION_ID_FIELD_NUMBER: _ClassVar[int]
    AMF_SET_ID_FIELD_NUMBER: _ClassVar[int]
    AMF_POINTER_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_TMSI_FIELD_NUMBER: _ClassVar[int]
    mcc_digit_1: int
    mcc_digit_2: int
    mcc_digit_3: int
    mnc_digit_3: int
    mnc_digit_1: int
    mnc_digit_2: int
    amf_region_id: int
    amf_set_id: int
    amf_pointer: int
    five_g_tmsi: int
    def __init__(self, mcc_digit_1: _Optional[int] = ..., mcc_digit_2: _Optional[int] = ..., mcc_digit_3: _Optional[int] = ..., mnc_digit_3: _Optional[int] = ..., mnc_digit_1: _Optional[int] = ..., mnc_digit_2: _Optional[int] = ..., amf_region_id: _Optional[int] = ..., amf_set_id: _Optional[int] = ..., amf_pointer: _Optional[int] = ..., five_g_tmsi: _Optional[int] = ...) -> None: ...

class FiveGsSTmsiIdentity(_message.Message):
    __slots__ = ("amf_set_id", "amf_pointer", "five_g_tmsi")
    AMF_SET_ID_FIELD_NUMBER: _ClassVar[int]
    AMF_POINTER_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_TMSI_FIELD_NUMBER: _ClassVar[int]
    amf_set_id: int
    amf_pointer: int
    five_g_tmsi: int
    def __init__(self, amf_set_id: _Optional[int] = ..., amf_pointer: _Optional[int] = ..., five_g_tmsi: _Optional[int] = ...) -> None: ...

class ImeiOrImeisvIdentity(_message.Message):
    __slots__ = ("identity_digits",)
    IDENTITY_DIGITS_FIELD_NUMBER: _ClassVar[int]
    identity_digits: bytes
    def __init__(self, identity_digits: _Optional[bytes] = ...) -> None: ...

class SuciIdentity(_message.Message):
    __slots__ = ("suci_imsi", "suci_nai")
    SUCI_IMSI_FIELD_NUMBER: _ClassVar[int]
    SUCI_NAI_FIELD_NUMBER: _ClassVar[int]
    suci_imsi: SuciImsiContent
    suci_nai: SuciNaiContent
    def __init__(self, suci_imsi: _Optional[_Union[SuciImsiContent, _Mapping[_Any, _Any]]] = ..., suci_nai: _Optional[_Union[SuciNaiContent, _Mapping[_Any, _Any]]] = ...) -> None: ...

class SuciImsiContent(_message.Message):
    __slots__ = ("mcc_digit_1", "mcc_digit_2", "mcc_digit_3", "mnc_digit_3", "mnc_digit_1", "mnc_digit_2", "routing_indicator_digit_1", "routing_indicator_digit_2", "routing_indicator_digit_3", "routing_indicator_digit_4", "protection_scheme_id", "home_network_public_key_identifier", "msin_digits", "encrypted_scheme_output")
    MCC_DIGIT_1_FIELD_NUMBER: _ClassVar[int]
    MCC_DIGIT_2_FIELD_NUMBER: _ClassVar[int]
    MCC_DIGIT_3_FIELD_NUMBER: _ClassVar[int]
    MNC_DIGIT_3_FIELD_NUMBER: _ClassVar[int]
    MNC_DIGIT_1_FIELD_NUMBER: _ClassVar[int]
    MNC_DIGIT_2_FIELD_NUMBER: _ClassVar[int]
    ROUTING_INDICATOR_DIGIT_1_FIELD_NUMBER: _ClassVar[int]
    ROUTING_INDICATOR_DIGIT_2_FIELD_NUMBER: _ClassVar[int]
    ROUTING_INDICATOR_DIGIT_3_FIELD_NUMBER: _ClassVar[int]
    ROUTING_INDICATOR_DIGIT_4_FIELD_NUMBER: _ClassVar[int]
    PROTECTION_SCHEME_ID_FIELD_NUMBER: _ClassVar[int]
    HOME_NETWORK_PUBLIC_KEY_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    MSIN_DIGITS_FIELD_NUMBER: _ClassVar[int]
    ENCRYPTED_SCHEME_OUTPUT_FIELD_NUMBER: _ClassVar[int]
    mcc_digit_1: int
    mcc_digit_2: int
    mcc_digit_3: int
    mnc_digit_3: int
    mnc_digit_1: int
    mnc_digit_2: int
    routing_indicator_digit_1: int
    routing_indicator_digit_2: int
    routing_indicator_digit_3: int
    routing_indicator_digit_4: int
    protection_scheme_id: ProtectionSchemeId
    home_network_public_key_identifier: int
    msin_digits: bytes
    encrypted_scheme_output: bytes
    def __init__(self, mcc_digit_1: _Optional[int] = ..., mcc_digit_2: _Optional[int] = ..., mcc_digit_3: _Optional[int] = ..., mnc_digit_3: _Optional[int] = ..., mnc_digit_1: _Optional[int] = ..., mnc_digit_2: _Optional[int] = ..., routing_indicator_digit_1: _Optional[int] = ..., routing_indicator_digit_2: _Optional[int] = ..., routing_indicator_digit_3: _Optional[int] = ..., routing_indicator_digit_4: _Optional[int] = ..., protection_scheme_id: _Optional[_Union[ProtectionSchemeId, str]] = ..., home_network_public_key_identifier: _Optional[int] = ..., msin_digits: _Optional[bytes] = ..., encrypted_scheme_output: _Optional[bytes] = ...) -> None: ...

class SuciNaiContent(_message.Message):
    __slots__ = ("suci_nai",)
    SUCI_NAI_FIELD_NUMBER: _ClassVar[int]
    suci_nai: bytes
    def __init__(self, suci_nai: _Optional[bytes] = ...) -> None: ...

class MacAddressIdentity(_message.Message):
    __slots__ = ("mac_address",)
    MAC_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    mac_address: bytes
    def __init__(self, mac_address: _Optional[bytes] = ...) -> None: ...

class Eui64Identity(_message.Message):
    __slots__ = ("eui64",)
    EUI64_FIELD_NUMBER: _ClassVar[int]
    eui64: bytes
    def __init__(self, eui64: _Optional[bytes] = ...) -> None: ...

class NoIdentity(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class FiveGsNetworkFeatureSupport(_message.Message):
    __slots__ = ("ims_vo_ps_3_gpp", "ims_vo_ps_n3_gpp", "emc", "emf", "iwk_n26", "mpsi", "emcn3", "mcsi", "restrict_ec", "five_g_cp_cio_t", "n3_data", "five_g_iphc_cp_cio_t", "five_g_up_cio_t", "five_g_lcs", "ats_ind", "five_g_ehc_cp_cio_t", "ncr", "piv", "rpr", "pr", "un_per", "naps", "lcs_upp", "supl", "rslp", "mlcsup", "ef5_l")
    IMS_VO_PS_3_GPP_FIELD_NUMBER: _ClassVar[int]
    IMS_VO_PS_N3_GPP_FIELD_NUMBER: _ClassVar[int]
    EMC_FIELD_NUMBER: _ClassVar[int]
    EMF_FIELD_NUMBER: _ClassVar[int]
    IWK_N26_FIELD_NUMBER: _ClassVar[int]
    MPSI_FIELD_NUMBER: _ClassVar[int]
    EMCN3_FIELD_NUMBER: _ClassVar[int]
    MCSI_FIELD_NUMBER: _ClassVar[int]
    RESTRICT_EC_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_CP_CIO_T_FIELD_NUMBER: _ClassVar[int]
    N3_DATA_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_IPHC_CP_CIO_T_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_UP_CIO_T_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_LCS_FIELD_NUMBER: _ClassVar[int]
    ATS_IND_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_EHC_CP_CIO_T_FIELD_NUMBER: _ClassVar[int]
    NCR_FIELD_NUMBER: _ClassVar[int]
    PIV_FIELD_NUMBER: _ClassVar[int]
    RPR_FIELD_NUMBER: _ClassVar[int]
    PR_FIELD_NUMBER: _ClassVar[int]
    UN_PER_FIELD_NUMBER: _ClassVar[int]
    NAPS_FIELD_NUMBER: _ClassVar[int]
    LCS_UPP_FIELD_NUMBER: _ClassVar[int]
    SUPL_FIELD_NUMBER: _ClassVar[int]
    RSLP_FIELD_NUMBER: _ClassVar[int]
    MLCSUP_FIELD_NUMBER: _ClassVar[int]
    EF5_L_FIELD_NUMBER: _ClassVar[int]
    ims_vo_ps_3_gpp: bool
    ims_vo_ps_n3_gpp: bool
    emc: _nas_5gmm_common_pb2.FiveGsEmcValue
    emf: _nas_5gmm_common_pb2.FiveGsEmfValue
    iwk_n26: bool
    mpsi: bool
    emcn3: bool
    mcsi: bool
    restrict_ec: _nas_5gmm_common_pb2.RestrictEcValue
    five_g_cp_cio_t: bool
    n3_data: bool
    five_g_iphc_cp_cio_t: bool
    five_g_up_cio_t: bool
    five_g_lcs: bool
    ats_ind: bool
    five_g_ehc_cp_cio_t: bool
    ncr: bool
    piv: bool
    rpr: bool
    pr: bool
    un_per: bool
    naps: bool
    lcs_upp: bool
    supl: bool
    rslp: bool
    mlcsup: bool
    ef5_l: bool
    def __init__(self, ims_vo_ps_3_gpp: _Optional[bool] = ..., ims_vo_ps_n3_gpp: _Optional[bool] = ..., emc: _Optional[_Union[_nas_5gmm_common_pb2.FiveGsEmcValue, str]] = ..., emf: _Optional[_Union[_nas_5gmm_common_pb2.FiveGsEmfValue, str]] = ..., iwk_n26: _Optional[bool] = ..., mpsi: _Optional[bool] = ..., emcn3: _Optional[bool] = ..., mcsi: _Optional[bool] = ..., restrict_ec: _Optional[_Union[_nas_5gmm_common_pb2.RestrictEcValue, str]] = ..., five_g_cp_cio_t: _Optional[bool] = ..., n3_data: _Optional[bool] = ..., five_g_iphc_cp_cio_t: _Optional[bool] = ..., five_g_up_cio_t: _Optional[bool] = ..., five_g_lcs: _Optional[bool] = ..., ats_ind: _Optional[bool] = ..., five_g_ehc_cp_cio_t: _Optional[bool] = ..., ncr: _Optional[bool] = ..., piv: _Optional[bool] = ..., rpr: _Optional[bool] = ..., pr: _Optional[bool] = ..., un_per: _Optional[bool] = ..., naps: _Optional[bool] = ..., lcs_upp: _Optional[bool] = ..., supl: _Optional[bool] = ..., rslp: _Optional[bool] = ..., mlcsup: _Optional[bool] = ..., ef5_l: _Optional[bool] = ...) -> None: ...

class FiveGsRegistrationResult(_message.Message):
    __slots__ = ("five_gs_registration_result_value", "sms_allowed", "nssaa_performed", "emergency_registered", "disaster_roaming_registration_result_value")
    FIVE_GS_REGISTRATION_RESULT_VALUE_FIELD_NUMBER: _ClassVar[int]
    SMS_ALLOWED_FIELD_NUMBER: _ClassVar[int]
    NSSAA_PERFORMED_FIELD_NUMBER: _ClassVar[int]
    EMERGENCY_REGISTERED_FIELD_NUMBER: _ClassVar[int]
    DISASTER_ROAMING_REGISTRATION_RESULT_VALUE_FIELD_NUMBER: _ClassVar[int]
    five_gs_registration_result_value: _nas_5gmm_common_pb2.FiveGsRegistrationResultValue
    sms_allowed: bool
    nssaa_performed: bool
    emergency_registered: bool
    disaster_roaming_registration_result_value: bool
    def __init__(self, five_gs_registration_result_value: _Optional[_Union[_nas_5gmm_common_pb2.FiveGsRegistrationResultValue, str]] = ..., sms_allowed: _Optional[bool] = ..., nssaa_performed: _Optional[bool] = ..., emergency_registered: _Optional[bool] = ..., disaster_roaming_registration_result_value: _Optional[bool] = ...) -> None: ...

class FiveGsRegistrationType(_message.Message):
    __slots__ = ("five_gs_registration_type_value",)
    FIVE_GS_REGISTRATION_TYPE_VALUE_FIELD_NUMBER: _ClassVar[int]
    FOR_FIELD_NUMBER: _ClassVar[int]
    five_gs_registration_type_value: _nas_5gmm_common_pb2.FiveGsRegistrationTypeValue
    def __init__(self, five_gs_registration_type_value: _Optional[_Union[_nas_5gmm_common_pb2.FiveGsRegistrationTypeValue, str]] = ..., **kwargs) -> None: ...

class FiveGsTrackingAreaIdentity(_message.Message):
    __slots__ = ("mcc_digit_1", "mcc_digit_2", "mcc_digit_3", "mnc_digit_3", "mnc_digit_1", "mnc_digit_2", "tac")
    MCC_DIGIT_1_FIELD_NUMBER: _ClassVar[int]
    MCC_DIGIT_2_FIELD_NUMBER: _ClassVar[int]
    MCC_DIGIT_3_FIELD_NUMBER: _ClassVar[int]
    MNC_DIGIT_3_FIELD_NUMBER: _ClassVar[int]
    MNC_DIGIT_1_FIELD_NUMBER: _ClassVar[int]
    MNC_DIGIT_2_FIELD_NUMBER: _ClassVar[int]
    TAC_FIELD_NUMBER: _ClassVar[int]
    mcc_digit_1: int
    mcc_digit_2: int
    mcc_digit_3: int
    mnc_digit_3: int
    mnc_digit_1: int
    mnc_digit_2: int
    tac: int
    def __init__(self, mcc_digit_1: _Optional[int] = ..., mcc_digit_2: _Optional[int] = ..., mcc_digit_3: _Optional[int] = ..., mnc_digit_3: _Optional[int] = ..., mnc_digit_1: _Optional[int] = ..., mnc_digit_2: _Optional[int] = ..., tac: _Optional[int] = ...) -> None: ...

class TrackingAreaCode(_message.Message):
    __slots__ = ("tac",)
    TAC_FIELD_NUMBER: _ClassVar[int]
    tac: int
    def __init__(self, tac: _Optional[int] = ...) -> None: ...

class FiveGsTrackingAreaIdentityList(_message.Message):
    __slots__ = ("partial_tracking_area_identity_lists",)
    PARTIAL_TRACKING_AREA_IDENTITY_LISTS_FIELD_NUMBER: _ClassVar[int]
    partial_tracking_area_identity_lists: _containers.RepeatedCompositeFieldContainer[PartialTrackingAreaIdentityList]
    def __init__(self, partial_tracking_area_identity_lists: _Optional[_Iterable[_Union[PartialTrackingAreaIdentityList, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class PartialTrackingAreaIdentityList(_message.Message):
    __slots__ = ("type_of_list", "number_of_elements", "non_consecutive_tac_list", "consecutive_tac_list", "different_plmn_tai_list")
    TYPE_OF_LIST_FIELD_NUMBER: _ClassVar[int]
    NUMBER_OF_ELEMENTS_FIELD_NUMBER: _ClassVar[int]
    NON_CONSECUTIVE_TAC_LIST_FIELD_NUMBER: _ClassVar[int]
    CONSECUTIVE_TAC_LIST_FIELD_NUMBER: _ClassVar[int]
    DIFFERENT_PLMN_TAI_LIST_FIELD_NUMBER: _ClassVar[int]
    type_of_list: TrackingAreaListType
    number_of_elements: int
    non_consecutive_tac_list: NonConsecutiveTacList
    consecutive_tac_list: ConsecutiveTacList
    different_plmn_tai_list: DifferentPlmnTaiList
    def __init__(self, type_of_list: _Optional[_Union[TrackingAreaListType, str]] = ..., number_of_elements: _Optional[int] = ..., non_consecutive_tac_list: _Optional[_Union[NonConsecutiveTacList, _Mapping[_Any, _Any]]] = ..., consecutive_tac_list: _Optional[_Union[ConsecutiveTacList, _Mapping[_Any, _Any]]] = ..., different_plmn_tai_list: _Optional[_Union[DifferentPlmnTaiList, _Mapping[_Any, _Any]]] = ...) -> None: ...

class NonConsecutiveTacList(_message.Message):
    __slots__ = ("plmn", "tacs")
    PLMN_FIELD_NUMBER: _ClassVar[int]
    TACS_FIELD_NUMBER: _ClassVar[int]
    plmn: PlmnIdentity
    tacs: _containers.RepeatedCompositeFieldContainer[TrackingAreaCode]
    def __init__(self, plmn: _Optional[_Union[PlmnIdentity, _Mapping[_Any, _Any]]] = ..., tacs: _Optional[_Iterable[_Union[TrackingAreaCode, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class ConsecutiveTacList(_message.Message):
    __slots__ = ("plmn", "first_tac")
    PLMN_FIELD_NUMBER: _ClassVar[int]
    FIRST_TAC_FIELD_NUMBER: _ClassVar[int]
    plmn: PlmnIdentity
    first_tac: TrackingAreaCode
    def __init__(self, plmn: _Optional[_Union[PlmnIdentity, _Mapping[_Any, _Any]]] = ..., first_tac: _Optional[_Union[TrackingAreaCode, _Mapping[_Any, _Any]]] = ...) -> None: ...

class DifferentPlmnTaiList(_message.Message):
    __slots__ = ("tai_entries",)
    TAI_ENTRIES_FIELD_NUMBER: _ClassVar[int]
    tai_entries: _containers.RepeatedCompositeFieldContainer[FiveGsTrackingAreaIdentity]
    def __init__(self, tai_entries: _Optional[_Iterable[_Union[FiveGsTrackingAreaIdentity, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class FiveGsUpdateType(_message.Message):
    __slots__ = ("sms_requested", "ng_ran_rcu", "five_gs_pnb_cio_t", "eps_pnb_cio_t")
    SMS_REQUESTED_FIELD_NUMBER: _ClassVar[int]
    NG_RAN_RCU_FIELD_NUMBER: _ClassVar[int]
    FIVE_GS_PNB_CIO_T_FIELD_NUMBER: _ClassVar[int]
    EPS_PNB_CIO_T_FIELD_NUMBER: _ClassVar[int]
    sms_requested: bool
    ng_ran_rcu: bool
    five_gs_pnb_cio_t: _nas_5gmm_common_pb2.FiveGsPnbCiotValue
    eps_pnb_cio_t: int
    def __init__(self, sms_requested: _Optional[bool] = ..., ng_ran_rcu: _Optional[bool] = ..., five_gs_pnb_cio_t: _Optional[_Union[_nas_5gmm_common_pb2.FiveGsPnbCiotValue, str]] = ..., eps_pnb_cio_t: _Optional[int] = ...) -> None: ...

class Abba(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class Additional5gSecurityInformation(_message.Message):
    __slots__ = ("hdp", "rinmr")
    HDP_FIELD_NUMBER: _ClassVar[int]
    RINMR_FIELD_NUMBER: _ClassVar[int]
    hdp: bool
    rinmr: bool
    def __init__(self, hdp: _Optional[bool] = ..., rinmr: _Optional[bool] = ...) -> None: ...

class AdditionalInformationRequested(_message.Message):
    __slots__ = ("cipher_key",)
    CIPHER_KEY_FIELD_NUMBER: _ClassVar[int]
    cipher_key: bool
    def __init__(self, cipher_key: _Optional[bool] = ...) -> None: ...

class AllowedPduSessionStatus(_message.Message):
    __slots__ = ("psi_0", "psi_1", "psi_2", "psi_3", "psi_4", "psi_5", "psi_6", "psi_7", "psi_8", "psi_9", "psi_10", "psi_11", "psi_12", "psi_13", "psi_14", "psi_15")
    PSI_0_FIELD_NUMBER: _ClassVar[int]
    PSI_1_FIELD_NUMBER: _ClassVar[int]
    PSI_2_FIELD_NUMBER: _ClassVar[int]
    PSI_3_FIELD_NUMBER: _ClassVar[int]
    PSI_4_FIELD_NUMBER: _ClassVar[int]
    PSI_5_FIELD_NUMBER: _ClassVar[int]
    PSI_6_FIELD_NUMBER: _ClassVar[int]
    PSI_7_FIELD_NUMBER: _ClassVar[int]
    PSI_8_FIELD_NUMBER: _ClassVar[int]
    PSI_9_FIELD_NUMBER: _ClassVar[int]
    PSI_10_FIELD_NUMBER: _ClassVar[int]
    PSI_11_FIELD_NUMBER: _ClassVar[int]
    PSI_12_FIELD_NUMBER: _ClassVar[int]
    PSI_13_FIELD_NUMBER: _ClassVar[int]
    PSI_14_FIELD_NUMBER: _ClassVar[int]
    PSI_15_FIELD_NUMBER: _ClassVar[int]
    psi_0: bool
    psi_1: bool
    psi_2: bool
    psi_3: bool
    psi_4: bool
    psi_5: bool
    psi_6: bool
    psi_7: bool
    psi_8: bool
    psi_9: bool
    psi_10: bool
    psi_11: bool
    psi_12: bool
    psi_13: bool
    psi_14: bool
    psi_15: bool
    def __init__(self, psi_0: _Optional[bool] = ..., psi_1: _Optional[bool] = ..., psi_2: _Optional[bool] = ..., psi_3: _Optional[bool] = ..., psi_4: _Optional[bool] = ..., psi_5: _Optional[bool] = ..., psi_6: _Optional[bool] = ..., psi_7: _Optional[bool] = ..., psi_8: _Optional[bool] = ..., psi_9: _Optional[bool] = ..., psi_10: _Optional[bool] = ..., psi_11: _Optional[bool] = ..., psi_12: _Optional[bool] = ..., psi_13: _Optional[bool] = ..., psi_14: _Optional[bool] = ..., psi_15: _Optional[bool] = ...) -> None: ...

class AuthenticationFailureParameter(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class AuthenticationParameterAutn(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class AuthenticationParameterRand(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class AuthenticationResponseParameter(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class ConfigurationUpdateIndication(_message.Message):
    __slots__ = ("ack", "red")
    ACK_FIELD_NUMBER: _ClassVar[int]
    RED_FIELD_NUMBER: _ClassVar[int]
    ack: bool
    red: bool
    def __init__(self, ack: _Optional[bool] = ..., red: _Optional[bool] = ...) -> None: ...

class CagInformationList(_message.Message):
    __slots__ = ("entries",)
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    entries: _containers.RepeatedCompositeFieldContainer[CagInformationListEntry]
    def __init__(self, entries: _Optional[_Iterable[_Union[CagInformationListEntry, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class CagInformationListEntry(_message.Message):
    __slots__ = ("length_of_entry_contents", "mcc_digit_1", "mcc_digit_2", "mcc_digit_3", "mnc_digit_3", "mnc_digit_1", "mnc_digit_2", "spare_bit_2", "cag_only", "cag_ids")
    LENGTH_OF_ENTRY_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    MCC_DIGIT_1_FIELD_NUMBER: _ClassVar[int]
    MCC_DIGIT_2_FIELD_NUMBER: _ClassVar[int]
    MCC_DIGIT_3_FIELD_NUMBER: _ClassVar[int]
    MNC_DIGIT_3_FIELD_NUMBER: _ClassVar[int]
    MNC_DIGIT_1_FIELD_NUMBER: _ClassVar[int]
    MNC_DIGIT_2_FIELD_NUMBER: _ClassVar[int]
    SPARE_BIT_2_FIELD_NUMBER: _ClassVar[int]
    CAG_ONLY_FIELD_NUMBER: _ClassVar[int]
    CAG_IDS_FIELD_NUMBER: _ClassVar[int]
    length_of_entry_contents: int
    mcc_digit_1: int
    mcc_digit_2: int
    mcc_digit_3: int
    mnc_digit_3: int
    mnc_digit_1: int
    mnc_digit_2: int
    spare_bit_2: int
    cag_only: bool
    cag_ids: _containers.RepeatedCompositeFieldContainer[CagId]
    def __init__(self, length_of_entry_contents: _Optional[int] = ..., mcc_digit_1: _Optional[int] = ..., mcc_digit_2: _Optional[int] = ..., mcc_digit_3: _Optional[int] = ..., mnc_digit_3: _Optional[int] = ..., mnc_digit_1: _Optional[int] = ..., mnc_digit_2: _Optional[int] = ..., spare_bit_2: _Optional[int] = ..., cag_only: _Optional[bool] = ..., cag_ids: _Optional[_Iterable[_Union[CagId, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class CagId(_message.Message):
    __slots__ = ("cag_id",)
    CAG_ID_FIELD_NUMBER: _ClassVar[int]
    cag_id: int
    def __init__(self, cag_id: _Optional[int] = ...) -> None: ...

class CiotSmallDataContainer(_message.Message):
    __slots__ = ("data_type", "control_plane_user_data", "sms_data", "location_services_message")
    DATA_TYPE_FIELD_NUMBER: _ClassVar[int]
    CONTROL_PLANE_USER_DATA_FIELD_NUMBER: _ClassVar[int]
    SMS_DATA_FIELD_NUMBER: _ClassVar[int]
    LOCATION_SERVICES_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    data_type: CiotDataContainerDataType
    control_plane_user_data: CiotControlPlaneUserData
    sms_data: CiotSmsData
    location_services_message: CiotLocationServicesMessage
    def __init__(self, data_type: _Optional[_Union[CiotDataContainerDataType, str]] = ..., control_plane_user_data: _Optional[_Union[CiotControlPlaneUserData, _Mapping[_Any, _Any]]] = ..., sms_data: _Optional[_Union[CiotSmsData, _Mapping[_Any, _Any]]] = ..., location_services_message: _Optional[_Union[CiotLocationServicesMessage, _Mapping[_Any, _Any]]] = ...) -> None: ...

class CiotControlPlaneUserData(_message.Message):
    __slots__ = ("ddx", "pdu_session_identity", "control_plane_user_data")
    DDX_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    CONTROL_PLANE_USER_DATA_FIELD_NUMBER: _ClassVar[int]
    ddx: CiotDownlinkDataExpected
    pdu_session_identity: CiotPduSessionIdentity
    control_plane_user_data: bytes
    def __init__(self, ddx: _Optional[_Union[CiotDownlinkDataExpected, str]] = ..., pdu_session_identity: _Optional[_Union[CiotPduSessionIdentity, str]] = ..., control_plane_user_data: _Optional[bytes] = ...) -> None: ...

class CiotSmsData(_message.Message):
    __slots__ = ("spare_bits", "sms_message")
    SPARE_BITS_FIELD_NUMBER: _ClassVar[int]
    SMS_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    spare_bits: int
    sms_message: bytes
    def __init__(self, spare_bits: _Optional[int] = ..., sms_message: _Optional[bytes] = ...) -> None: ...

class CiotLocationServicesMessage(_message.Message):
    __slots__ = ("ddx", "spare_bits", "length_of_additional_information", "additional_information", "location_services_message")
    DDX_FIELD_NUMBER: _ClassVar[int]
    SPARE_BITS_FIELD_NUMBER: _ClassVar[int]
    LENGTH_OF_ADDITIONAL_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    ADDITIONAL_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    LOCATION_SERVICES_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    ddx: CiotDownlinkDataExpected
    spare_bits: int
    length_of_additional_information: int
    additional_information: bytes
    location_services_message: bytes
    def __init__(self, ddx: _Optional[_Union[CiotDownlinkDataExpected, str]] = ..., spare_bits: _Optional[int] = ..., length_of_additional_information: _Optional[int] = ..., additional_information: _Optional[bytes] = ..., location_services_message: _Optional[bytes] = ...) -> None: ...

class CipheringKeyData(_message.Message):
    __slots__ = ("ciphering_data_sets",)
    CIPHERING_DATA_SETS_FIELD_NUMBER: _ClassVar[int]
    ciphering_data_sets: _containers.RepeatedCompositeFieldContainer[CipheringDataSet]
    def __init__(self, ciphering_data_sets: _Optional[_Iterable[_Union[CipheringDataSet, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class CipheringDataSet(_message.Message):
    __slots__ = ("ciphering_set_id", "ciphering_key", "c0_length", "c0", "eutra_pos_sib_length_spare_bits", "eutra_pos_sib_length", "eutra_pos_sib_applicability", "nr_pos_sib_length_spare_bits", "nr_pos_sib_length", "nr_pos_sib_applicability", "validity_start_time", "validity_duration", "length_of_tais_list", "tais_list")
    CIPHERING_SET_ID_FIELD_NUMBER: _ClassVar[int]
    CIPHERING_KEY_FIELD_NUMBER: _ClassVar[int]
    C0_LENGTH_FIELD_NUMBER: _ClassVar[int]
    C0_FIELD_NUMBER: _ClassVar[int]
    EUTRA_POS_SIB_LENGTH_SPARE_BITS_FIELD_NUMBER: _ClassVar[int]
    EUTRA_POS_SIB_LENGTH_FIELD_NUMBER: _ClassVar[int]
    EUTRA_POS_SIB_APPLICABILITY_FIELD_NUMBER: _ClassVar[int]
    NR_POS_SIB_LENGTH_SPARE_BITS_FIELD_NUMBER: _ClassVar[int]
    NR_POS_SIB_LENGTH_FIELD_NUMBER: _ClassVar[int]
    NR_POS_SIB_APPLICABILITY_FIELD_NUMBER: _ClassVar[int]
    VALIDITY_START_TIME_FIELD_NUMBER: _ClassVar[int]
    VALIDITY_DURATION_FIELD_NUMBER: _ClassVar[int]
    LENGTH_OF_TAIS_LIST_FIELD_NUMBER: _ClassVar[int]
    TAIS_LIST_FIELD_NUMBER: _ClassVar[int]
    ciphering_set_id: int
    ciphering_key: bytes
    c0_length: int
    c0: bytes
    eutra_pos_sib_length_spare_bits: int
    eutra_pos_sib_length: int
    eutra_pos_sib_applicability: bytes
    nr_pos_sib_length_spare_bits: int
    nr_pos_sib_length: int
    nr_pos_sib_applicability: bytes
    validity_start_time: bytes
    validity_duration: int
    length_of_tais_list: int
    tais_list: FiveGsTrackingAreaIdentityList
    def __init__(self, ciphering_set_id: _Optional[int] = ..., ciphering_key: _Optional[bytes] = ..., c0_length: _Optional[int] = ..., c0: _Optional[bytes] = ..., eutra_pos_sib_length_spare_bits: _Optional[int] = ..., eutra_pos_sib_length: _Optional[int] = ..., eutra_pos_sib_applicability: _Optional[bytes] = ..., nr_pos_sib_length_spare_bits: _Optional[int] = ..., nr_pos_sib_length: _Optional[int] = ..., nr_pos_sib_applicability: _Optional[bytes] = ..., validity_start_time: _Optional[bytes] = ..., validity_duration: _Optional[int] = ..., length_of_tais_list: _Optional[int] = ..., tais_list: _Optional[_Union[FiveGsTrackingAreaIdentityList, _Mapping[_Any, _Any]]] = ...) -> None: ...

class ControlPlaneServiceType(_message.Message):
    __slots__ = ("control_plane_service_typevalue",)
    CONTROL_PLANE_SERVICE_TYPEVALUE_FIELD_NUMBER: _ClassVar[int]
    control_plane_service_typevalue: _nas_5gmm_common_pb2.ControlPlaneServiceTypeValue
    def __init__(self, control_plane_service_typevalue: _Optional[_Union[_nas_5gmm_common_pb2.ControlPlaneServiceTypeValue, str]] = ...) -> None: ...

class DaylightSavingTime(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class DeRegistrationType(_message.Message):
    __slots__ = ("access_type", "re_registration_required", "switchoff")
    ACCESS_TYPE_FIELD_NUMBER: _ClassVar[int]
    RE_REGISTRATION_REQUIRED_FIELD_NUMBER: _ClassVar[int]
    SWITCHOFF_FIELD_NUMBER: _ClassVar[int]
    access_type: _nas_5gmm_common_pb2.DeregistrationAccessTypeValue
    re_registration_required: bool
    switchoff: bool
    def __init__(self, access_type: _Optional[_Union[_nas_5gmm_common_pb2.DeregistrationAccessTypeValue, str]] = ..., re_registration_required: _Optional[bool] = ..., switchoff: _Optional[bool] = ...) -> None: ...

class EmergencyNumberList(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class EpsBearerContextStatus(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class EpsNasMessageContainer(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class EpsNasSecurityAlgorithms(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class ExtendedEmergencyNumberList(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class ExtendedDrxParameters(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class ImeisvRequest(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class LadnIndication(_message.Message):
    __slots__ = ("ladn_dnn_values",)
    LADN_DNN_VALUES_FIELD_NUMBER: _ClassVar[int]
    ladn_dnn_values: _containers.RepeatedCompositeFieldContainer[LadnDnnValue]
    def __init__(self, ladn_dnn_values: _Optional[_Iterable[_Union[LadnDnnValue, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class LadnDnnValue(_message.Message):
    __slots__ = ("length_of_dnn_value", "dnn_value")
    LENGTH_OF_DNN_VALUE_FIELD_NUMBER: _ClassVar[int]
    DNN_VALUE_FIELD_NUMBER: _ClassVar[int]
    length_of_dnn_value: int
    dnn_value: bytes
    def __init__(self, length_of_dnn_value: _Optional[int] = ..., dnn_value: _Optional[bytes] = ...) -> None: ...

class LadnInformation(_message.Message):
    __slots__ = ("entries",)
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    entries: _containers.RepeatedCompositeFieldContainer[LadnInformationEntry]
    def __init__(self, entries: _Optional[_Iterable[_Union[LadnInformationEntry, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class LadnInformationEntry(_message.Message):
    __slots__ = ("length_of_dnn_value", "dnn_value", "length_of_tracking_area_identity_list", "tracking_area_identity_list")
    LENGTH_OF_DNN_VALUE_FIELD_NUMBER: _ClassVar[int]
    DNN_VALUE_FIELD_NUMBER: _ClassVar[int]
    LENGTH_OF_TRACKING_AREA_IDENTITY_LIST_FIELD_NUMBER: _ClassVar[int]
    TRACKING_AREA_IDENTITY_LIST_FIELD_NUMBER: _ClassVar[int]
    length_of_dnn_value: int
    dnn_value: bytes
    length_of_tracking_area_identity_list: int
    tracking_area_identity_list: FiveGsTrackingAreaIdentityList
    def __init__(self, length_of_dnn_value: _Optional[int] = ..., dnn_value: _Optional[bytes] = ..., length_of_tracking_area_identity_list: _Optional[int] = ..., tracking_area_identity_list: _Optional[_Union[FiveGsTrackingAreaIdentityList, _Mapping[_Any, _Any]]] = ...) -> None: ...

class MicoIndication(_message.Message):
    __slots__ = ("raai", "sprti")
    RAAI_FIELD_NUMBER: _ClassVar[int]
    SPRTI_FIELD_NUMBER: _ClassVar[int]
    raai: bool
    sprti: bool
    def __init__(self, raai: _Optional[bool] = ..., sprti: _Optional[bool] = ...) -> None: ...

class MaPduSessionInformation(_message.Message):
    __slots__ = ("ma_pdu_session_information_value",)
    MA_PDU_SESSION_INFORMATION_VALUE_FIELD_NUMBER: _ClassVar[int]
    ma_pdu_session_information_value: _nas_5gmm_common_pb2.MaPduSessionInformationValue
    def __init__(self, ma_pdu_session_information_value: _Optional[_Union[_nas_5gmm_common_pb2.MaPduSessionInformationValue, str]] = ...) -> None: ...

class MappedNssai(_message.Message):
    __slots__ = ("mapped_snssai_contents",)
    MAPPED_SNSSAI_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    mapped_snssai_contents: _containers.RepeatedCompositeFieldContainer[MappedSnssaiContent]
    def __init__(self, mapped_snssai_contents: _Optional[_Iterable[_Union[MappedSnssaiContent, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class MappedSnssaiContent(_message.Message):
    __slots__ = ("length_of_mapped_snssai_content", "mapped_hplmn_sst", "mapped_hplmn_sd")
    LENGTH_OF_MAPPED_SNSSAI_CONTENT_FIELD_NUMBER: _ClassVar[int]
    MAPPED_HPLMN_SST_FIELD_NUMBER: _ClassVar[int]
    MAPPED_HPLMN_SD_FIELD_NUMBER: _ClassVar[int]
    length_of_mapped_snssai_content: int
    mapped_hplmn_sst: int
    mapped_hplmn_sd: int
    def __init__(self, length_of_mapped_snssai_content: _Optional[int] = ..., mapped_hplmn_sst: _Optional[int] = ..., mapped_hplmn_sd: _Optional[int] = ...) -> None: ...

class MobileStationClassmark2(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class NasKeySetIdentifier(_message.Message):
    __slots__ = ("nas_key_set_identifier", "tsc")
    NAS_KEY_SET_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    TSC_FIELD_NUMBER: _ClassVar[int]
    nas_key_set_identifier: int
    tsc: bool
    def __init__(self, nas_key_set_identifier: _Optional[int] = ..., tsc: _Optional[bool] = ...) -> None: ...

class NasMessageContainer(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class NasSecurityAlgorithms(_message.Message):
    __slots__ = ("type_of_integrity_protection_algorithm", "type_of_ciphering_algorithm")
    TYPE_OF_INTEGRITY_PROTECTION_ALGORITHM_FIELD_NUMBER: _ClassVar[int]
    TYPE_OF_CIPHERING_ALGORITHM_FIELD_NUMBER: _ClassVar[int]
    type_of_integrity_protection_algorithm: _nas_5gmm_common_pb2.FiveGIntegrityProtectionAlgorithm
    type_of_ciphering_algorithm: _nas_5gmm_common_pb2.FiveGCipheringAlgorithm
    def __init__(self, type_of_integrity_protection_algorithm: _Optional[_Union[_nas_5gmm_common_pb2.FiveGIntegrityProtectionAlgorithm, str]] = ..., type_of_ciphering_algorithm: _Optional[_Union[_nas_5gmm_common_pb2.FiveGCipheringAlgorithm, str]] = ...) -> None: ...

class NetworkName(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class NetworkSlicingIndication(_message.Message):
    __slots__ = ("nssci", "dcni")
    NSSCI_FIELD_NUMBER: _ClassVar[int]
    DCNI_FIELD_NUMBER: _ClassVar[int]
    nssci: bool
    dcni: bool
    def __init__(self, nssci: _Optional[bool] = ..., dcni: _Optional[bool] = ...) -> None: ...

class Non3gppNwProvidedPolicies(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class Nssai(_message.Message):
    __slots__ = ("snssai_values",)
    SNSSAI_VALUES_FIELD_NUMBER: _ClassVar[int]
    snssai_values: _containers.RepeatedCompositeFieldContainer[SnssaiValue]
    def __init__(self, snssai_values: _Optional[_Iterable[_Union[SnssaiValue, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class SnssaiValue(_message.Message):
    __slots__ = ("length_of_snssai_value", "snssai")
    LENGTH_OF_SNSSAI_VALUE_FIELD_NUMBER: _ClassVar[int]
    SNSSAI_FIELD_NUMBER: _ClassVar[int]
    length_of_snssai_value: int
    snssai: _nas_common_ies_pb2.Snssai
    def __init__(self, length_of_snssai_value: _Optional[int] = ..., snssai: _Optional[_Union[_nas_common_ies_pb2.Snssai, _Mapping[_Any, _Any]]] = ...) -> None: ...

class NssaiInclusionMode(_message.Message):
    __slots__ = ("nssai_inclusion_mode",)
    NSSAI_INCLUSION_MODE_FIELD_NUMBER: _ClassVar[int]
    nssai_inclusion_mode: _nas_5gmm_common_pb2.NssaiInclusionModeValue
    def __init__(self, nssai_inclusion_mode: _Optional[_Union[_nas_5gmm_common_pb2.NssaiInclusionModeValue, str]] = ...) -> None: ...

class OperatorDefinedAccessCategoryDefinitions(_message.Message):
    __slots__ = ("definitions",)
    DEFINITIONS_FIELD_NUMBER: _ClassVar[int]
    definitions: _containers.RepeatedCompositeFieldContainer[OperatorDefinedAccessCategoryDefinition]
    def __init__(self, definitions: _Optional[_Iterable[_Union[OperatorDefinedAccessCategoryDefinition, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class OperatorDefinedAccessCategoryDefinition(_message.Message):
    __slots__ = ("length_of_definition_contents", "precedence_value", "psac", "operator_defined_access_category_number", "length_of_criteria", "criteria", "standardized_access_category_octet")
    LENGTH_OF_DEFINITION_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    PRECEDENCE_VALUE_FIELD_NUMBER: _ClassVar[int]
    PSAC_FIELD_NUMBER: _ClassVar[int]
    OPERATOR_DEFINED_ACCESS_CATEGORY_NUMBER_FIELD_NUMBER: _ClassVar[int]
    LENGTH_OF_CRITERIA_FIELD_NUMBER: _ClassVar[int]
    CRITERIA_FIELD_NUMBER: _ClassVar[int]
    STANDARDIZED_ACCESS_CATEGORY_OCTET_FIELD_NUMBER: _ClassVar[int]
    length_of_definition_contents: int
    precedence_value: int
    psac: bool
    operator_defined_access_category_number: int
    length_of_criteria: int
    criteria: OperatorDefinedAccessCategoryCriteria
    standardized_access_category_octet: OperatorDefinedStandardizedAccessCategoryOctet
    def __init__(self, length_of_definition_contents: _Optional[int] = ..., precedence_value: _Optional[int] = ..., psac: _Optional[bool] = ..., operator_defined_access_category_number: _Optional[int] = ..., length_of_criteria: _Optional[int] = ..., criteria: _Optional[_Union[OperatorDefinedAccessCategoryCriteria, _Mapping[_Any, _Any]]] = ..., standardized_access_category_octet: _Optional[_Union[OperatorDefinedStandardizedAccessCategoryOctet, _Mapping[_Any, _Any]]] = ...) -> None: ...

class OperatorDefinedStandardizedAccessCategoryOctet(_message.Message):
    __slots__ = ("standardized_access_category",)
    STANDARDIZED_ACCESS_CATEGORY_FIELD_NUMBER: _ClassVar[int]
    standardized_access_category: OperatorDefinedStandardizedAccessCategory
    def __init__(self, standardized_access_category: _Optional[_Union[OperatorDefinedStandardizedAccessCategory, str]] = ...) -> None: ...

class OperatorDefinedAccessCategoryCriteria(_message.Message):
    __slots__ = ("components",)
    COMPONENTS_FIELD_NUMBER: _ClassVar[int]
    components: _containers.RepeatedCompositeFieldContainer[OperatorDefinedAccessCategoryCriteriaComponent]
    def __init__(self, components: _Optional[_Iterable[_Union[OperatorDefinedAccessCategoryCriteriaComponent, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class OperatorDefinedAccessCategoryCriteriaComponent(_message.Message):
    __slots__ = ("criteria_type", "dnn", "os_app", "snssai")
    CRITERIA_TYPE_FIELD_NUMBER: _ClassVar[int]
    DNN_FIELD_NUMBER: _ClassVar[int]
    OS_APP_FIELD_NUMBER: _ClassVar[int]
    SNSSAI_FIELD_NUMBER: _ClassVar[int]
    criteria_type: OperatorDefinedAccessCategoryCriteriaType
    dnn: OperatorDefinedDnnCriteria
    os_app: OperatorDefinedOsAppCriteria
    snssai: OperatorDefinedSnssaiCriteria
    def __init__(self, criteria_type: _Optional[_Union[OperatorDefinedAccessCategoryCriteriaType, str]] = ..., dnn: _Optional[_Union[OperatorDefinedDnnCriteria, _Mapping[_Any, _Any]]] = ..., os_app: _Optional[_Union[OperatorDefinedOsAppCriteria, _Mapping[_Any, _Any]]] = ..., snssai: _Optional[_Union[OperatorDefinedSnssaiCriteria, _Mapping[_Any, _Any]]] = ...) -> None: ...

class OperatorDefinedDnnCriteria(_message.Message):
    __slots__ = ("number_of_dnn_pairs", "dnn_pairs")
    NUMBER_OF_DNN_PAIRS_FIELD_NUMBER: _ClassVar[int]
    DNN_PAIRS_FIELD_NUMBER: _ClassVar[int]
    number_of_dnn_pairs: int
    dnn_pairs: _containers.RepeatedCompositeFieldContainer[OperatorDefinedDnnValue]
    def __init__(self, number_of_dnn_pairs: _Optional[int] = ..., dnn_pairs: _Optional[_Iterable[_Union[OperatorDefinedDnnValue, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class OperatorDefinedDnnValue(_message.Message):
    __slots__ = ("dnn_value_length", "dnn_value")
    DNN_VALUE_LENGTH_FIELD_NUMBER: _ClassVar[int]
    DNN_VALUE_FIELD_NUMBER: _ClassVar[int]
    dnn_value_length: int
    dnn_value: bytes
    def __init__(self, dnn_value_length: _Optional[int] = ..., dnn_value: _Optional[bytes] = ...) -> None: ...

class OperatorDefinedOsAppCriteria(_message.Message):
    __slots__ = ("number_of_app_ids", "app_ids")
    NUMBER_OF_APP_IDS_FIELD_NUMBER: _ClassVar[int]
    APP_IDS_FIELD_NUMBER: _ClassVar[int]
    number_of_app_ids: int
    app_ids: _containers.RepeatedCompositeFieldContainer[OperatorDefinedOsAppId]
    def __init__(self, number_of_app_ids: _Optional[int] = ..., app_ids: _Optional[_Iterable[_Union[OperatorDefinedOsAppId, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class OperatorDefinedOsAppId(_message.Message):
    __slots__ = ("os_id", "os_app_id_length", "os_app_id_value")
    OS_ID_FIELD_NUMBER: _ClassVar[int]
    OS_APP_ID_LENGTH_FIELD_NUMBER: _ClassVar[int]
    OS_APP_ID_VALUE_FIELD_NUMBER: _ClassVar[int]
    os_id: bytes
    os_app_id_length: int
    os_app_id_value: bytes
    def __init__(self, os_id: _Optional[bytes] = ..., os_app_id_length: _Optional[int] = ..., os_app_id_value: _Optional[bytes] = ...) -> None: ...

class OperatorDefinedSnssaiCriteria(_message.Message):
    __slots__ = ("number_of_snssai_pairs", "snssai_pairs")
    NUMBER_OF_SNSSAI_PAIRS_FIELD_NUMBER: _ClassVar[int]
    SNSSAI_PAIRS_FIELD_NUMBER: _ClassVar[int]
    number_of_snssai_pairs: int
    snssai_pairs: _containers.RepeatedCompositeFieldContainer[OperatorDefinedSnssaiValue]
    def __init__(self, number_of_snssai_pairs: _Optional[int] = ..., snssai_pairs: _Optional[_Iterable[_Union[OperatorDefinedSnssaiValue, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class OperatorDefinedSnssaiValue(_message.Message):
    __slots__ = ("snssai_value_length", "sst", "sd")
    SNSSAI_VALUE_LENGTH_FIELD_NUMBER: _ClassVar[int]
    SST_FIELD_NUMBER: _ClassVar[int]
    SD_FIELD_NUMBER: _ClassVar[int]
    snssai_value_length: int
    sst: int
    sd: int
    def __init__(self, snssai_value_length: _Optional[int] = ..., sst: _Optional[int] = ..., sd: _Optional[int] = ...) -> None: ...

class PayloadContainer(_message.Message):
    __slots__ = ("event_notification", "multiple_payloads", "payload_content")
    EVENT_NOTIFICATION_FIELD_NUMBER: _ClassVar[int]
    MULTIPLE_PAYLOADS_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_CONTENT_FIELD_NUMBER: _ClassVar[int]
    event_notification: PayloadContainerEventNotification
    multiple_payloads: PayloadContainerMultiplePayloads
    payload_content: bytes
    def __init__(self, event_notification: _Optional[_Union[PayloadContainerEventNotification, _Mapping[_Any, _Any]]] = ..., multiple_payloads: _Optional[_Union[PayloadContainerMultiplePayloads, _Mapping[_Any, _Any]]] = ..., payload_content: _Optional[bytes] = ...) -> None: ...

class PayloadContainerEventNotification(_message.Message):
    __slots__ = ("number_of_event_notification_indicators", "indicators")
    NUMBER_OF_EVENT_NOTIFICATION_INDICATORS_FIELD_NUMBER: _ClassVar[int]
    INDICATORS_FIELD_NUMBER: _ClassVar[int]
    number_of_event_notification_indicators: int
    indicators: _containers.RepeatedCompositeFieldContainer[PayloadContainerEventNotificationIndicator]
    def __init__(self, number_of_event_notification_indicators: _Optional[int] = ..., indicators: _Optional[_Iterable[_Union[PayloadContainerEventNotificationIndicator, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class PayloadContainerEventNotificationIndicator(_message.Message):
    __slots__ = ("type_of_event_notification_indicator", "length_of_event_notification_indicator", "indicator_value")
    TYPE_OF_EVENT_NOTIFICATION_INDICATOR_FIELD_NUMBER: _ClassVar[int]
    LENGTH_OF_EVENT_NOTIFICATION_INDICATOR_FIELD_NUMBER: _ClassVar[int]
    INDICATOR_VALUE_FIELD_NUMBER: _ClassVar[int]
    type_of_event_notification_indicator: PayloadContainerEventNotificationIndicatorType
    length_of_event_notification_indicator: int
    indicator_value: bytes
    def __init__(self, type_of_event_notification_indicator: _Optional[_Union[PayloadContainerEventNotificationIndicatorType, str]] = ..., length_of_event_notification_indicator: _Optional[int] = ..., indicator_value: _Optional[bytes] = ...) -> None: ...

class PayloadContainerMultiplePayloads(_message.Message):
    __slots__ = ("number_of_entries", "entries")
    NUMBER_OF_ENTRIES_FIELD_NUMBER: _ClassVar[int]
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    number_of_entries: int
    entries: _containers.RepeatedCompositeFieldContainer[PayloadContainerEntry]
    def __init__(self, number_of_entries: _Optional[int] = ..., entries: _Optional[_Iterable[_Union[PayloadContainerEntry, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class PayloadContainerEntry(_message.Message):
    __slots__ = ("length_of_entry", "number_of_optional_ies", "payload_container_type", "optional_ies", "payload_container_entry_contents")
    LENGTH_OF_ENTRY_FIELD_NUMBER: _ClassVar[int]
    NUMBER_OF_OPTIONAL_IES_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_CONTAINER_TYPE_FIELD_NUMBER: _ClassVar[int]
    OPTIONAL_IES_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_CONTAINER_ENTRY_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    length_of_entry: int
    number_of_optional_ies: int
    payload_container_type: _nas_5gmm_common_pb2.PayloadContainerTypeValue
    optional_ies: _containers.RepeatedCompositeFieldContainer[PayloadContainerOptionalIe]
    payload_container_entry_contents: bytes
    def __init__(self, length_of_entry: _Optional[int] = ..., number_of_optional_ies: _Optional[int] = ..., payload_container_type: _Optional[_Union[_nas_5gmm_common_pb2.PayloadContainerTypeValue, str]] = ..., optional_ies: _Optional[_Iterable[_Union[PayloadContainerOptionalIe, _Mapping[_Any, _Any]]]] = ..., payload_container_entry_contents: _Optional[bytes] = ...) -> None: ...

class PayloadContainerOptionalIe(_message.Message):
    __slots__ = ("type_of_optional_ie", "length_of_optional_ie", "ie_value")
    TYPE_OF_OPTIONAL_IE_FIELD_NUMBER: _ClassVar[int]
    LENGTH_OF_OPTIONAL_IE_FIELD_NUMBER: _ClassVar[int]
    IE_VALUE_FIELD_NUMBER: _ClassVar[int]
    type_of_optional_ie: PayloadContainerOptionalIeType
    length_of_optional_ie: int
    ie_value: bytes
    def __init__(self, type_of_optional_ie: _Optional[_Union[PayloadContainerOptionalIeType, str]] = ..., length_of_optional_ie: _Optional[int] = ..., ie_value: _Optional[bytes] = ...) -> None: ...

class PayloadContainerType(_message.Message):
    __slots__ = ("payload_container_type_value",)
    PAYLOAD_CONTAINER_TYPE_VALUE_FIELD_NUMBER: _ClassVar[int]
    payload_container_type_value: _nas_5gmm_common_pb2.PayloadContainerTypeValue
    def __init__(self, payload_container_type_value: _Optional[_Union[_nas_5gmm_common_pb2.PayloadContainerTypeValue, str]] = ...) -> None: ...

class PduSessionIdentity2(_message.Message):
    __slots__ = ("pdu_session_identity_2_value",)
    PDU_SESSION_IDENTITY_2_VALUE_FIELD_NUMBER: _ClassVar[int]
    pdu_session_identity_2_value: int
    def __init__(self, pdu_session_identity_2_value: _Optional[int] = ...) -> None: ...

class PduSessionReactivationResult(_message.Message):
    __slots__ = ("psi_0", "psi_1", "psi_2", "psi_3", "psi_4", "psi_5", "psi_6", "psi_7", "psi_8", "psi_9", "psi_10", "psi_11", "psi_12", "psi_13", "psi_14", "psi_15")
    PSI_0_FIELD_NUMBER: _ClassVar[int]
    PSI_1_FIELD_NUMBER: _ClassVar[int]
    PSI_2_FIELD_NUMBER: _ClassVar[int]
    PSI_3_FIELD_NUMBER: _ClassVar[int]
    PSI_4_FIELD_NUMBER: _ClassVar[int]
    PSI_5_FIELD_NUMBER: _ClassVar[int]
    PSI_6_FIELD_NUMBER: _ClassVar[int]
    PSI_7_FIELD_NUMBER: _ClassVar[int]
    PSI_8_FIELD_NUMBER: _ClassVar[int]
    PSI_9_FIELD_NUMBER: _ClassVar[int]
    PSI_10_FIELD_NUMBER: _ClassVar[int]
    PSI_11_FIELD_NUMBER: _ClassVar[int]
    PSI_12_FIELD_NUMBER: _ClassVar[int]
    PSI_13_FIELD_NUMBER: _ClassVar[int]
    PSI_14_FIELD_NUMBER: _ClassVar[int]
    PSI_15_FIELD_NUMBER: _ClassVar[int]
    psi_0: bool
    psi_1: bool
    psi_2: bool
    psi_3: bool
    psi_4: bool
    psi_5: bool
    psi_6: bool
    psi_7: bool
    psi_8: bool
    psi_9: bool
    psi_10: bool
    psi_11: bool
    psi_12: bool
    psi_13: bool
    psi_14: bool
    psi_15: bool
    def __init__(self, psi_0: _Optional[bool] = ..., psi_1: _Optional[bool] = ..., psi_2: _Optional[bool] = ..., psi_3: _Optional[bool] = ..., psi_4: _Optional[bool] = ..., psi_5: _Optional[bool] = ..., psi_6: _Optional[bool] = ..., psi_7: _Optional[bool] = ..., psi_8: _Optional[bool] = ..., psi_9: _Optional[bool] = ..., psi_10: _Optional[bool] = ..., psi_11: _Optional[bool] = ..., psi_12: _Optional[bool] = ..., psi_13: _Optional[bool] = ..., psi_14: _Optional[bool] = ..., psi_15: _Optional[bool] = ...) -> None: ...

class PduSessionReactivationResultErrorCause(_message.Message):
    __slots__ = ("entries",)
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    entries: _containers.RepeatedCompositeFieldContainer[PduSessionReactivationResultErrorCauseEntry]
    def __init__(self, entries: _Optional[_Iterable[_Union[PduSessionReactivationResultErrorCauseEntry, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class PduSessionReactivationResultErrorCauseEntry(_message.Message):
    __slots__ = ("pdu_session_id", "cause_value")
    PDU_SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    CAUSE_VALUE_FIELD_NUMBER: _ClassVar[int]
    pdu_session_id: int
    cause_value: int
    def __init__(self, pdu_session_id: _Optional[int] = ..., cause_value: _Optional[int] = ...) -> None: ...

class PduSessionStatus(_message.Message):
    __slots__ = ("psi_0", "psi_1", "psi_2", "psi_3", "psi_4", "psi_5", "psi_6", "psi_7", "psi_8", "psi_9", "psi_10", "psi_11", "psi_12", "psi_13", "psi_14", "psi_15")
    PSI_0_FIELD_NUMBER: _ClassVar[int]
    PSI_1_FIELD_NUMBER: _ClassVar[int]
    PSI_2_FIELD_NUMBER: _ClassVar[int]
    PSI_3_FIELD_NUMBER: _ClassVar[int]
    PSI_4_FIELD_NUMBER: _ClassVar[int]
    PSI_5_FIELD_NUMBER: _ClassVar[int]
    PSI_6_FIELD_NUMBER: _ClassVar[int]
    PSI_7_FIELD_NUMBER: _ClassVar[int]
    PSI_8_FIELD_NUMBER: _ClassVar[int]
    PSI_9_FIELD_NUMBER: _ClassVar[int]
    PSI_10_FIELD_NUMBER: _ClassVar[int]
    PSI_11_FIELD_NUMBER: _ClassVar[int]
    PSI_12_FIELD_NUMBER: _ClassVar[int]
    PSI_13_FIELD_NUMBER: _ClassVar[int]
    PSI_14_FIELD_NUMBER: _ClassVar[int]
    PSI_15_FIELD_NUMBER: _ClassVar[int]
    psi_0: bool
    psi_1: bool
    psi_2: bool
    psi_3: bool
    psi_4: bool
    psi_5: bool
    psi_6: bool
    psi_7: bool
    psi_8: bool
    psi_9: bool
    psi_10: bool
    psi_11: bool
    psi_12: bool
    psi_13: bool
    psi_14: bool
    psi_15: bool
    def __init__(self, psi_0: _Optional[bool] = ..., psi_1: _Optional[bool] = ..., psi_2: _Optional[bool] = ..., psi_3: _Optional[bool] = ..., psi_4: _Optional[bool] = ..., psi_5: _Optional[bool] = ..., psi_6: _Optional[bool] = ..., psi_7: _Optional[bool] = ..., psi_8: _Optional[bool] = ..., psi_9: _Optional[bool] = ..., psi_10: _Optional[bool] = ..., psi_11: _Optional[bool] = ..., psi_12: _Optional[bool] = ..., psi_13: _Optional[bool] = ..., psi_14: _Optional[bool] = ..., psi_15: _Optional[bool] = ...) -> None: ...

class PlmnList(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class RejectedNssai(_message.Message):
    __slots__ = ("rejected_snssais",)
    REJECTED_SNSSAIS_FIELD_NUMBER: _ClassVar[int]
    rejected_snssais: _containers.RepeatedCompositeFieldContainer[RejectedNssaiEntry]
    def __init__(self, rejected_snssais: _Optional[_Iterable[_Union[RejectedNssaiEntry, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class RejectedNssaiEntry(_message.Message):
    __slots__ = ("length_of_rejected_snssai", "cause_value", "sst", "sd")
    LENGTH_OF_REJECTED_SNSSAI_FIELD_NUMBER: _ClassVar[int]
    CAUSE_VALUE_FIELD_NUMBER: _ClassVar[int]
    SST_FIELD_NUMBER: _ClassVar[int]
    SD_FIELD_NUMBER: _ClassVar[int]
    length_of_rejected_snssai: int
    cause_value: RejectedNssaiCauseValue
    sst: int
    sd: int
    def __init__(self, length_of_rejected_snssai: _Optional[int] = ..., cause_value: _Optional[_Union[RejectedNssaiCauseValue, str]] = ..., sst: _Optional[int] = ..., sd: _Optional[int] = ...) -> None: ...

class ReleaseAssistanceIndication(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class RequestType(_message.Message):
    __slots__ = ("request_type_value",)
    REQUEST_TYPE_VALUE_FIELD_NUMBER: _ClassVar[int]
    request_type_value: _nas_5gmm_common_pb2.RequestTypeValue
    def __init__(self, request_type_value: _Optional[_Union[_nas_5gmm_common_pb2.RequestTypeValue, str]] = ...) -> None: ...

class S1UeNetworkCapability(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class S1UeSecurityCapability(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class ServiceAreaList(_message.Message):
    __slots__ = ("partial_lists",)
    PARTIAL_LISTS_FIELD_NUMBER: _ClassVar[int]
    partial_lists: _containers.RepeatedCompositeFieldContainer[ServiceAreaListPartialList]
    def __init__(self, partial_lists: _Optional[_Iterable[_Union[ServiceAreaListPartialList, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class ServiceAreaListPartialList(_message.Message):
    __slots__ = ("allowed_type", "type_of_list", "number_of_elements", "non_consecutive_tac_list", "consecutive_tac_list", "different_plmn_tai_list", "all_tais")
    ALLOWED_TYPE_FIELD_NUMBER: _ClassVar[int]
    TYPE_OF_LIST_FIELD_NUMBER: _ClassVar[int]
    NUMBER_OF_ELEMENTS_FIELD_NUMBER: _ClassVar[int]
    NON_CONSECUTIVE_TAC_LIST_FIELD_NUMBER: _ClassVar[int]
    CONSECUTIVE_TAC_LIST_FIELD_NUMBER: _ClassVar[int]
    DIFFERENT_PLMN_TAI_LIST_FIELD_NUMBER: _ClassVar[int]
    ALL_TAIS_FIELD_NUMBER: _ClassVar[int]
    allowed_type: bool
    type_of_list: ServiceAreaListTypeOfList
    number_of_elements: int
    non_consecutive_tac_list: ServiceAreaListPlmnTacs
    consecutive_tac_list: ServiceAreaListConsecutiveTacList
    different_plmn_tai_list: ServiceAreaListDifferentPlmnTais
    all_tais: ServiceAreaListAllTais
    def __init__(self, allowed_type: _Optional[bool] = ..., type_of_list: _Optional[_Union[ServiceAreaListTypeOfList, str]] = ..., number_of_elements: _Optional[int] = ..., non_consecutive_tac_list: _Optional[_Union[ServiceAreaListPlmnTacs, _Mapping[_Any, _Any]]] = ..., consecutive_tac_list: _Optional[_Union[ServiceAreaListConsecutiveTacList, _Mapping[_Any, _Any]]] = ..., different_plmn_tai_list: _Optional[_Union[ServiceAreaListDifferentPlmnTais, _Mapping[_Any, _Any]]] = ..., all_tais: _Optional[_Union[ServiceAreaListAllTais, _Mapping[_Any, _Any]]] = ...) -> None: ...

class ServiceAreaListPlmn(_message.Message):
    __slots__ = ("mcc_digit_1", "mcc_digit_2", "mcc_digit_3", "mnc_digit_3", "mnc_digit_1", "mnc_digit_2")
    MCC_DIGIT_1_FIELD_NUMBER: _ClassVar[int]
    MCC_DIGIT_2_FIELD_NUMBER: _ClassVar[int]
    MCC_DIGIT_3_FIELD_NUMBER: _ClassVar[int]
    MNC_DIGIT_3_FIELD_NUMBER: _ClassVar[int]
    MNC_DIGIT_1_FIELD_NUMBER: _ClassVar[int]
    MNC_DIGIT_2_FIELD_NUMBER: _ClassVar[int]
    mcc_digit_1: int
    mcc_digit_2: int
    mcc_digit_3: int
    mnc_digit_3: int
    mnc_digit_1: int
    mnc_digit_2: int
    def __init__(self, mcc_digit_1: _Optional[int] = ..., mcc_digit_2: _Optional[int] = ..., mcc_digit_3: _Optional[int] = ..., mnc_digit_3: _Optional[int] = ..., mnc_digit_1: _Optional[int] = ..., mnc_digit_2: _Optional[int] = ...) -> None: ...

class ServiceAreaListTac(_message.Message):
    __slots__ = ("tac",)
    TAC_FIELD_NUMBER: _ClassVar[int]
    tac: int
    def __init__(self, tac: _Optional[int] = ...) -> None: ...

class ServiceAreaListPlmnTacs(_message.Message):
    __slots__ = ("plmn", "tacs")
    PLMN_FIELD_NUMBER: _ClassVar[int]
    TACS_FIELD_NUMBER: _ClassVar[int]
    plmn: ServiceAreaListPlmn
    tacs: _containers.RepeatedCompositeFieldContainer[ServiceAreaListTac]
    def __init__(self, plmn: _Optional[_Union[ServiceAreaListPlmn, _Mapping[_Any, _Any]]] = ..., tacs: _Optional[_Iterable[_Union[ServiceAreaListTac, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class ServiceAreaListConsecutiveTacList(_message.Message):
    __slots__ = ("plmn", "first_tac")
    PLMN_FIELD_NUMBER: _ClassVar[int]
    FIRST_TAC_FIELD_NUMBER: _ClassVar[int]
    plmn: ServiceAreaListPlmn
    first_tac: ServiceAreaListTac
    def __init__(self, plmn: _Optional[_Union[ServiceAreaListPlmn, _Mapping[_Any, _Any]]] = ..., first_tac: _Optional[_Union[ServiceAreaListTac, _Mapping[_Any, _Any]]] = ...) -> None: ...

class ServiceAreaListTai(_message.Message):
    __slots__ = ("plmn", "tac")
    PLMN_FIELD_NUMBER: _ClassVar[int]
    TAC_FIELD_NUMBER: _ClassVar[int]
    plmn: ServiceAreaListPlmn
    tac: ServiceAreaListTac
    def __init__(self, plmn: _Optional[_Union[ServiceAreaListPlmn, _Mapping[_Any, _Any]]] = ..., tac: _Optional[_Union[ServiceAreaListTac, _Mapping[_Any, _Any]]] = ...) -> None: ...

class ServiceAreaListDifferentPlmnTais(_message.Message):
    __slots__ = ("tais",)
    TAIS_FIELD_NUMBER: _ClassVar[int]
    tais: _containers.RepeatedCompositeFieldContainer[ServiceAreaListTai]
    def __init__(self, tais: _Optional[_Iterable[_Union[ServiceAreaListTai, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class ServiceAreaListAllTais(_message.Message):
    __slots__ = ("plmn",)
    PLMN_FIELD_NUMBER: _ClassVar[int]
    plmn: ServiceAreaListPlmn
    def __init__(self, plmn: _Optional[_Union[ServiceAreaListPlmn, _Mapping[_Any, _Any]]] = ...) -> None: ...

class ServiceType(_message.Message):
    __slots__ = ("service_type_value",)
    SERVICE_TYPE_VALUE_FIELD_NUMBER: _ClassVar[int]
    service_type_value: _nas_5gmm_common_pb2.ServiceTypeValue
    def __init__(self, service_type_value: _Optional[_Union[_nas_5gmm_common_pb2.ServiceTypeValue, str]] = ...) -> None: ...

class SmsIndication(_message.Message):
    __slots__ = ("sai",)
    SAI_FIELD_NUMBER: _ClassVar[int]
    sai: bool
    def __init__(self, sai: _Optional[bool] = ...) -> None: ...

class SorTransparentContainer(_message.Message):
    __slots__ = ("sor_data_type", "ap", "ack", "msssnpnsils", "list_type", "mssnpnsi", "list_indication", "mssi", "update_data", "acknowledgement_data")
    SOR_DATA_TYPE_FIELD_NUMBER: _ClassVar[int]
    AP_FIELD_NUMBER: _ClassVar[int]
    ACK_FIELD_NUMBER: _ClassVar[int]
    MSSSNPNSILS_FIELD_NUMBER: _ClassVar[int]
    LIST_TYPE_FIELD_NUMBER: _ClassVar[int]
    MSSNPNSI_FIELD_NUMBER: _ClassVar[int]
    LIST_INDICATION_FIELD_NUMBER: _ClassVar[int]
    MSSI_FIELD_NUMBER: _ClassVar[int]
    UPDATE_DATA_FIELD_NUMBER: _ClassVar[int]
    ACKNOWLEDGEMENT_DATA_FIELD_NUMBER: _ClassVar[int]
    sor_data_type: SorDataType
    ap: bool
    ack: bool
    msssnpnsils: bool
    list_type: bool
    mssnpnsi: bool
    list_indication: bool
    mssi: bool
    update_data: SorUpdateData
    acknowledgement_data: SorAcknowledgementData
    def __init__(self, sor_data_type: _Optional[_Union[SorDataType, str]] = ..., ap: _Optional[bool] = ..., ack: _Optional[bool] = ..., msssnpnsils: _Optional[bool] = ..., list_type: _Optional[bool] = ..., mssnpnsi: _Optional[bool] = ..., list_indication: _Optional[bool] = ..., mssi: _Optional[bool] = ..., update_data: _Optional[_Union[SorUpdateData, _Mapping[_Any, _Any]]] = ..., acknowledgement_data: _Optional[_Union[SorAcknowledgementData, _Mapping[_Any, _Any]]] = ...) -> None: ...

class SorUpdateData(_message.Message):
    __slots__ = ("sor_mac_iausf", "counter_sor", "secured_packet", "plmn_id_and_access_technology_list", "additional_parameters")
    SOR_MAC_IAUSF_FIELD_NUMBER: _ClassVar[int]
    COUNTER_SOR_FIELD_NUMBER: _ClassVar[int]
    SECURED_PACKET_FIELD_NUMBER: _ClassVar[int]
    PLMN_ID_AND_ACCESS_TECHNOLOGY_LIST_FIELD_NUMBER: _ClassVar[int]
    ADDITIONAL_PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    sor_mac_iausf: bytes
    counter_sor: bytes
    secured_packet: bytes
    plmn_id_and_access_technology_list: SorPlmnAccessTechnologyList
    additional_parameters: SorAdditionalParameters
    def __init__(self, sor_mac_iausf: _Optional[bytes] = ..., counter_sor: _Optional[bytes] = ..., secured_packet: _Optional[bytes] = ..., plmn_id_and_access_technology_list: _Optional[_Union[SorPlmnAccessTechnologyList, _Mapping[_Any, _Any]]] = ..., additional_parameters: _Optional[_Union[SorAdditionalParameters, _Mapping[_Any, _Any]]] = ...) -> None: ...

class SorAcknowledgementData(_message.Message):
    __slots__ = ("sor_mac_iue",)
    SOR_MAC_IUE_FIELD_NUMBER: _ClassVar[int]
    sor_mac_iue: bytes
    def __init__(self, sor_mac_iue: _Optional[bytes] = ...) -> None: ...

class SorPlmnAccessTechnologyList(_message.Message):
    __slots__ = ("length_of_plmn_id_and_access_technology_list", "entries")
    LENGTH_OF_PLMN_ID_AND_ACCESS_TECHNOLOGY_LIST_FIELD_NUMBER: _ClassVar[int]
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    length_of_plmn_id_and_access_technology_list: int
    entries: _containers.RepeatedCompositeFieldContainer[SorPlmnAccessTechnologyEntry]
    def __init__(self, length_of_plmn_id_and_access_technology_list: _Optional[int] = ..., entries: _Optional[_Iterable[_Union[SorPlmnAccessTechnologyEntry, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class SorPlmnAccessTechnologyEntry(_message.Message):
    __slots__ = ("plmn_id", "access_technology_identifier")
    PLMN_ID_FIELD_NUMBER: _ClassVar[int]
    ACCESS_TECHNOLOGY_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    plmn_id: bytes
    access_technology_identifier: bytes
    def __init__(self, plmn_id: _Optional[bytes] = ..., access_technology_identifier: _Optional[bytes] = ...) -> None: ...

class SorAdditionalParameters(_message.Message):
    __slots__ = ("si", "sscmi", "sssi", "sssli", "sor_cmci", "sor_snpn_si", "sor_snpn_si_ls")
    SI_FIELD_NUMBER: _ClassVar[int]
    SSCMI_FIELD_NUMBER: _ClassVar[int]
    SSSI_FIELD_NUMBER: _ClassVar[int]
    SSSLI_FIELD_NUMBER: _ClassVar[int]
    SOR_CMCI_FIELD_NUMBER: _ClassVar[int]
    SOR_SNPN_SI_FIELD_NUMBER: _ClassVar[int]
    SOR_SNPN_SI_LS_FIELD_NUMBER: _ClassVar[int]
    si: bool
    sscmi: bool
    sssi: bool
    sssli: bool
    sor_cmci: SorCmci
    sor_snpn_si: SorSnpnSi
    sor_snpn_si_ls: SorSnpnSiLs
    def __init__(self, si: _Optional[bool] = ..., sscmi: _Optional[bool] = ..., sssi: _Optional[bool] = ..., sssli: _Optional[bool] = ..., sor_cmci: _Optional[_Union[SorCmci, _Mapping[_Any, _Any]]] = ..., sor_snpn_si: _Optional[_Union[SorSnpnSi, _Mapping[_Any, _Any]]] = ..., sor_snpn_si_ls: _Optional[_Union[SorSnpnSiLs, _Mapping[_Any, _Any]]] = ...) -> None: ...

class SorCmci(_message.Message):
    __slots__ = ("length_of_sor_cmci_contents", "rules")
    LENGTH_OF_SOR_CMCI_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    RULES_FIELD_NUMBER: _ClassVar[int]
    length_of_sor_cmci_contents: int
    rules: _containers.RepeatedCompositeFieldContainer[SorCmciRule]
    def __init__(self, length_of_sor_cmci_contents: _Optional[int] = ..., rules: _Optional[_Iterable[_Union[SorCmciRule, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class SorCmciRule(_message.Message):
    __slots__ = ("length_of_sor_cmci_rule_contents", "tsor_cm_timer_value", "criterion_type", "dnn", "snssai_sst", "snssai_sst_and_sd")
    LENGTH_OF_SOR_CMCI_RULE_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    TSOR_CM_TIMER_VALUE_FIELD_NUMBER: _ClassVar[int]
    CRITERION_TYPE_FIELD_NUMBER: _ClassVar[int]
    DNN_FIELD_NUMBER: _ClassVar[int]
    SNSSAI_SST_FIELD_NUMBER: _ClassVar[int]
    SNSSAI_SST_AND_SD_FIELD_NUMBER: _ClassVar[int]
    length_of_sor_cmci_rule_contents: int
    tsor_cm_timer_value: int
    criterion_type: SorCmciCriterionType
    dnn: SorCmciDnnCriterion
    snssai_sst: int
    snssai_sst_and_sd: SorCmciSnssaiSstSd
    def __init__(self, length_of_sor_cmci_rule_contents: _Optional[int] = ..., tsor_cm_timer_value: _Optional[int] = ..., criterion_type: _Optional[_Union[SorCmciCriterionType, str]] = ..., dnn: _Optional[_Union[SorCmciDnnCriterion, _Mapping[_Any, _Any]]] = ..., snssai_sst: _Optional[int] = ..., snssai_sst_and_sd: _Optional[_Union[SorCmciSnssaiSstSd, _Mapping[_Any, _Any]]] = ...) -> None: ...

class SorCmciDnnCriterion(_message.Message):
    __slots__ = ("dnn_length", "dnn_value")
    DNN_LENGTH_FIELD_NUMBER: _ClassVar[int]
    DNN_VALUE_FIELD_NUMBER: _ClassVar[int]
    dnn_length: int
    dnn_value: bytes
    def __init__(self, dnn_length: _Optional[int] = ..., dnn_value: _Optional[bytes] = ...) -> None: ...

class SorCmciSnssaiSstSd(_message.Message):
    __slots__ = ("sst", "sd")
    SST_FIELD_NUMBER: _ClassVar[int]
    SD_FIELD_NUMBER: _ClassVar[int]
    sst: int
    sd: int
    def __init__(self, sst: _Optional[int] = ..., sd: _Optional[int] = ...) -> None: ...

class SorSnpnSi(_message.Message):
    __slots__ = ("length_of_sor_snpn_si_contents", "clsi", "clgi", "ch_controlled_prioritized_list_of_preferred_snpns", "ch_controlled_prioritized_list_of_gins")
    LENGTH_OF_SOR_SNPN_SI_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    CLSI_FIELD_NUMBER: _ClassVar[int]
    CLGI_FIELD_NUMBER: _ClassVar[int]
    CH_CONTROLLED_PRIORITIZED_LIST_OF_PREFERRED_SNPNS_FIELD_NUMBER: _ClassVar[int]
    CH_CONTROLLED_PRIORITIZED_LIST_OF_GINS_FIELD_NUMBER: _ClassVar[int]
    length_of_sor_snpn_si_contents: int
    clsi: bool
    clgi: bool
    ch_controlled_prioritized_list_of_preferred_snpns: SorSnpnList
    ch_controlled_prioritized_list_of_gins: SorGinList
    def __init__(self, length_of_sor_snpn_si_contents: _Optional[int] = ..., clsi: _Optional[bool] = ..., clgi: _Optional[bool] = ..., ch_controlled_prioritized_list_of_preferred_snpns: _Optional[_Union[SorSnpnList, _Mapping[_Any, _Any]]] = ..., ch_controlled_prioritized_list_of_gins: _Optional[_Union[SorGinList, _Mapping[_Any, _Any]]] = ...) -> None: ...

class SorSnpnList(_message.Message):
    __slots__ = ("length_of_list_contents", "snpn_identities")
    LENGTH_OF_LIST_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    SNPN_IDENTITIES_FIELD_NUMBER: _ClassVar[int]
    length_of_list_contents: int
    snpn_identities: _containers.RepeatedCompositeFieldContainer[SorSnpnIdentity]
    def __init__(self, length_of_list_contents: _Optional[int] = ..., snpn_identities: _Optional[_Iterable[_Union[SorSnpnIdentity, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class SorGinList(_message.Message):
    __slots__ = ("length_of_list_contents", "gins")
    LENGTH_OF_LIST_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    GINS_FIELD_NUMBER: _ClassVar[int]
    length_of_list_contents: int
    gins: _containers.RepeatedCompositeFieldContainer[SorSnpnIdentity]
    def __init__(self, length_of_list_contents: _Optional[int] = ..., gins: _Optional[_Iterable[_Union[SorSnpnIdentity, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class SorSnpnIdentity(_message.Message):
    __slots__ = ("plmn", "nid_assignment_mode", "nid_value")
    PLMN_FIELD_NUMBER: _ClassVar[int]
    NID_ASSIGNMENT_MODE_FIELD_NUMBER: _ClassVar[int]
    NID_VALUE_FIELD_NUMBER: _ClassVar[int]
    plmn: ServiceAreaListPlmn
    nid_assignment_mode: int
    nid_value: bytes
    def __init__(self, plmn: _Optional[_Union[ServiceAreaListPlmn, _Mapping[_Any, _Any]]] = ..., nid_assignment_mode: _Optional[int] = ..., nid_value: _Optional[bytes] = ...) -> None: ...

class SorSnpnSiLs(_message.Message):
    __slots__ = ("length_of_sor_snpn_si_ls_contents", "clslsi", "clglsi", "ch_controlled_prioritized_list_of_preferred_snpns_for_localized_services", "ch_controlled_prioritized_list_of_preferred_gins_for_localized_services")
    LENGTH_OF_SOR_SNPN_SI_LS_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    CLSLSI_FIELD_NUMBER: _ClassVar[int]
    CLGLSI_FIELD_NUMBER: _ClassVar[int]
    CH_CONTROLLED_PRIORITIZED_LIST_OF_PREFERRED_SNPNS_FOR_LOCALIZED_SERVICES_FIELD_NUMBER: _ClassVar[int]
    CH_CONTROLLED_PRIORITIZED_LIST_OF_PREFERRED_GINS_FOR_LOCALIZED_SERVICES_FIELD_NUMBER: _ClassVar[int]
    length_of_sor_snpn_si_ls_contents: int
    clslsi: bool
    clglsi: bool
    ch_controlled_prioritized_list_of_preferred_snpns_for_localized_services: SorSnpnInfoList
    ch_controlled_prioritized_list_of_preferred_gins_for_localized_services: SorGinInfoList
    def __init__(self, length_of_sor_snpn_si_ls_contents: _Optional[int] = ..., clslsi: _Optional[bool] = ..., clglsi: _Optional[bool] = ..., ch_controlled_prioritized_list_of_preferred_snpns_for_localized_services: _Optional[_Union[SorSnpnInfoList, _Mapping[_Any, _Any]]] = ..., ch_controlled_prioritized_list_of_preferred_gins_for_localized_services: _Optional[_Union[SorGinInfoList, _Mapping[_Any, _Any]]] = ...) -> None: ...

class SorSnpnInfoList(_message.Message):
    __slots__ = ("length_of_list_contents", "snpn_infos")
    LENGTH_OF_LIST_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    SNPN_INFOS_FIELD_NUMBER: _ClassVar[int]
    length_of_list_contents: int
    snpn_infos: _containers.RepeatedCompositeFieldContainer[SorSnpnInfo]
    def __init__(self, length_of_list_contents: _Optional[int] = ..., snpn_infos: _Optional[_Iterable[_Union[SorSnpnInfo, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class SorGinInfoList(_message.Message):
    __slots__ = ("length_of_list_contents", "gin_infos")
    LENGTH_OF_LIST_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    GIN_INFOS_FIELD_NUMBER: _ClassVar[int]
    length_of_list_contents: int
    gin_infos: _containers.RepeatedCompositeFieldContainer[SorSnpnInfo]
    def __init__(self, length_of_list_contents: _Optional[int] = ..., gin_infos: _Optional[_Iterable[_Union[SorSnpnInfo, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class SorSnpnInfo(_message.Message):
    __slots__ = ("length_of_snpn_info", "time_ind", "laii", "lvii", "snpn_identity", "time_validity_information", "location_assistance_information", "location_validity_information")
    LENGTH_OF_SNPN_INFO_FIELD_NUMBER: _ClassVar[int]
    TIME_IND_FIELD_NUMBER: _ClassVar[int]
    LAII_FIELD_NUMBER: _ClassVar[int]
    LVII_FIELD_NUMBER: _ClassVar[int]
    SNPN_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    TIME_VALIDITY_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    LOCATION_ASSISTANCE_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    LOCATION_VALIDITY_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    length_of_snpn_info: int
    time_ind: bool
    laii: bool
    lvii: bool
    snpn_identity: SorSnpnIdentity
    time_validity_information: SorTimeValidityInformation
    location_assistance_information: SorLocationAssistanceInformation
    location_validity_information: SorLocationValidityInformation
    def __init__(self, length_of_snpn_info: _Optional[int] = ..., time_ind: _Optional[bool] = ..., laii: _Optional[bool] = ..., lvii: _Optional[bool] = ..., snpn_identity: _Optional[_Union[SorSnpnIdentity, _Mapping[_Any, _Any]]] = ..., time_validity_information: _Optional[_Union[SorTimeValidityInformation, _Mapping[_Any, _Any]]] = ..., location_assistance_information: _Optional[_Union[SorLocationAssistanceInformation, _Mapping[_Any, _Any]]] = ..., location_validity_information: _Optional[_Union[SorLocationValidityInformation, _Mapping[_Any, _Any]]] = ...) -> None: ...

class SorTimeValidityInformation(_message.Message):
    __slots__ = ("number_of_time_periods", "time_periods")
    NUMBER_OF_TIME_PERIODS_FIELD_NUMBER: _ClassVar[int]
    TIME_PERIODS_FIELD_NUMBER: _ClassVar[int]
    number_of_time_periods: int
    time_periods: _containers.RepeatedCompositeFieldContainer[SorTimePeriod]
    def __init__(self, number_of_time_periods: _Optional[int] = ..., time_periods: _Optional[_Iterable[_Union[SorTimePeriod, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class SorTimePeriod(_message.Message):
    __slots__ = ("time_period",)
    TIME_PERIOD_FIELD_NUMBER: _ClassVar[int]
    time_period: bytes
    def __init__(self, time_period: _Optional[bytes] = ...) -> None: ...

class SorLocationAssistanceInformation(_message.Message):
    __slots__ = ("gadi", "taipi", "taisi", "geographical_area_descriptions", "tracking_area_information_of_plmns", "tracking_area_information_of_snpns")
    GADI_FIELD_NUMBER: _ClassVar[int]
    TAIPI_FIELD_NUMBER: _ClassVar[int]
    TAISI_FIELD_NUMBER: _ClassVar[int]
    GEOGRAPHICAL_AREA_DESCRIPTIONS_FIELD_NUMBER: _ClassVar[int]
    TRACKING_AREA_INFORMATION_OF_PLMNS_FIELD_NUMBER: _ClassVar[int]
    TRACKING_AREA_INFORMATION_OF_SNPNS_FIELD_NUMBER: _ClassVar[int]
    gadi: bool
    taipi: bool
    taisi: bool
    geographical_area_descriptions: SorGeographicalAreaDescriptions
    tracking_area_information_of_plmns: SorTaiOfPlmnList
    tracking_area_information_of_snpns: SorTaiOfSnpnList
    def __init__(self, gadi: _Optional[bool] = ..., taipi: _Optional[bool] = ..., taisi: _Optional[bool] = ..., geographical_area_descriptions: _Optional[_Union[SorGeographicalAreaDescriptions, _Mapping[_Any, _Any]]] = ..., tracking_area_information_of_plmns: _Optional[_Union[SorTaiOfPlmnList, _Mapping[_Any, _Any]]] = ..., tracking_area_information_of_snpns: _Optional[_Union[SorTaiOfSnpnList, _Mapping[_Any, _Any]]] = ...) -> None: ...

class SorGeographicalAreaDescriptions(_message.Message):
    __slots__ = ("number_of_geographical_area_descriptions", "descriptions")
    NUMBER_OF_GEOGRAPHICAL_AREA_DESCRIPTIONS_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTIONS_FIELD_NUMBER: _ClassVar[int]
    number_of_geographical_area_descriptions: int
    descriptions: _containers.RepeatedCompositeFieldContainer[SorGeographicalAreaDescription]
    def __init__(self, number_of_geographical_area_descriptions: _Optional[int] = ..., descriptions: _Optional[_Iterable[_Union[SorGeographicalAreaDescription, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class SorGeographicalAreaDescription(_message.Message):
    __slots__ = ("type_of_shape", "shape_description")
    TYPE_OF_SHAPE_FIELD_NUMBER: _ClassVar[int]
    SHAPE_DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    type_of_shape: int
    shape_description: bytes
    def __init__(self, type_of_shape: _Optional[int] = ..., shape_description: _Optional[bytes] = ...) -> None: ...

class SorTaiOfPlmnList(_message.Message):
    __slots__ = ("number_of_tai_of_plmns", "tais")
    NUMBER_OF_TAI_OF_PLMNS_FIELD_NUMBER: _ClassVar[int]
    TAIS_FIELD_NUMBER: _ClassVar[int]
    number_of_tai_of_plmns: int
    tais: _containers.RepeatedCompositeFieldContainer[SorTaiOfPlmn]
    def __init__(self, number_of_tai_of_plmns: _Optional[int] = ..., tais: _Optional[_Iterable[_Union[SorTaiOfPlmn, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class SorTaiOfPlmn(_message.Message):
    __slots__ = ("plmn", "tac_list")
    PLMN_FIELD_NUMBER: _ClassVar[int]
    TAC_LIST_FIELD_NUMBER: _ClassVar[int]
    plmn: ServiceAreaListPlmn
    tac_list: SorTacList
    def __init__(self, plmn: _Optional[_Union[ServiceAreaListPlmn, _Mapping[_Any, _Any]]] = ..., tac_list: _Optional[_Union[SorTacList, _Mapping[_Any, _Any]]] = ...) -> None: ...

class SorTaiOfSnpnList(_message.Message):
    __slots__ = ("number_of_tai_of_snpns", "tais")
    NUMBER_OF_TAI_OF_SNPNS_FIELD_NUMBER: _ClassVar[int]
    TAIS_FIELD_NUMBER: _ClassVar[int]
    number_of_tai_of_snpns: int
    tais: _containers.RepeatedCompositeFieldContainer[SorTaiOfSnpn]
    def __init__(self, number_of_tai_of_snpns: _Optional[int] = ..., tais: _Optional[_Iterable[_Union[SorTaiOfSnpn, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class SorTaiOfSnpn(_message.Message):
    __slots__ = ("snpn_identity", "tac_list")
    SNPN_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    TAC_LIST_FIELD_NUMBER: _ClassVar[int]
    snpn_identity: SorSnpnIdentity
    tac_list: SorTacList
    def __init__(self, snpn_identity: _Optional[_Union[SorSnpnIdentity, _Mapping[_Any, _Any]]] = ..., tac_list: _Optional[_Union[SorTacList, _Mapping[_Any, _Any]]] = ...) -> None: ...

class SorTacList(_message.Message):
    __slots__ = ("number_of_tacs", "tacs")
    NUMBER_OF_TACS_FIELD_NUMBER: _ClassVar[int]
    TACS_FIELD_NUMBER: _ClassVar[int]
    number_of_tacs: int
    tacs: _containers.RepeatedCompositeFieldContainer[ServiceAreaListTac]
    def __init__(self, number_of_tacs: _Optional[int] = ..., tacs: _Optional[_Iterable[_Union[ServiceAreaListTac, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class SorLocationValidityInformation(_message.Message):
    __slots__ = ("taci", "tac_list")
    TACI_FIELD_NUMBER: _ClassVar[int]
    TAC_LIST_FIELD_NUMBER: _ClassVar[int]
    taci: bool
    tac_list: SorTacList
    def __init__(self, taci: _Optional[bool] = ..., tac_list: _Optional[_Union[SorTacList, _Mapping[_Any, _Any]]] = ...) -> None: ...

class SupportedCodecList(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class TimeZone(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class TimeZoneAndTime(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class UeParametersUpdateTransparentContainer(_message.Message):
    __slots__ = ("upu_data_type", "reg", "ack", "uhp", "list_data", "ack_data")
    UPU_DATA_TYPE_FIELD_NUMBER: _ClassVar[int]
    REG_FIELD_NUMBER: _ClassVar[int]
    ACK_FIELD_NUMBER: _ClassVar[int]
    UHP_FIELD_NUMBER: _ClassVar[int]
    LIST_DATA_FIELD_NUMBER: _ClassVar[int]
    ACK_DATA_FIELD_NUMBER: _ClassVar[int]
    upu_data_type: UeParametersUpdateDataType
    reg: bool
    ack: bool
    uhp: bool
    list_data: UeParametersUpdateListData
    ack_data: UeParametersUpdateAckData
    def __init__(self, upu_data_type: _Optional[_Union[UeParametersUpdateDataType, str]] = ..., reg: _Optional[bool] = ..., ack: _Optional[bool] = ..., uhp: _Optional[bool] = ..., list_data: _Optional[_Union[UeParametersUpdateListData, _Mapping[_Any, _Any]]] = ..., ack_data: _Optional[_Union[UeParametersUpdateAckData, _Mapping[_Any, _Any]]] = ...) -> None: ...

class UeParametersUpdateListData(_message.Message):
    __slots__ = ("upu_mac_iausf", "counter_upu", "update_data_sets")
    UPU_MAC_IAUSF_FIELD_NUMBER: _ClassVar[int]
    COUNTER_UPU_FIELD_NUMBER: _ClassVar[int]
    UPDATE_DATA_SETS_FIELD_NUMBER: _ClassVar[int]
    upu_mac_iausf: bytes
    counter_upu: bytes
    update_data_sets: _containers.RepeatedCompositeFieldContainer[UeParametersUpdateDataSet]
    def __init__(self, upu_mac_iausf: _Optional[bytes] = ..., counter_upu: _Optional[bytes] = ..., update_data_sets: _Optional[_Iterable[_Union[UeParametersUpdateDataSet, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class UeParametersUpdateAckData(_message.Message):
    __slots__ = ("upu_mac_iue",)
    UPU_MAC_IUE_FIELD_NUMBER: _ClassVar[int]
    upu_mac_iue: bytes
    def __init__(self, upu_mac_iue: _Optional[bytes] = ...) -> None: ...

class UeParametersUpdateDataSet(_message.Message):
    __slots__ = ("data_set_type", "length_of_data_set", "secured_packet", "default_configured_nssai", "disaster_roaming_information", "me_routing_indicator", "protected_header_information")
    DATA_SET_TYPE_FIELD_NUMBER: _ClassVar[int]
    LENGTH_OF_DATA_SET_FIELD_NUMBER: _ClassVar[int]
    SECURED_PACKET_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_CONFIGURED_NSSAI_FIELD_NUMBER: _ClassVar[int]
    DISASTER_ROAMING_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    ME_ROUTING_INDICATOR_FIELD_NUMBER: _ClassVar[int]
    PROTECTED_HEADER_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    data_set_type: UeParametersUpdateDataSetType
    length_of_data_set: int
    secured_packet: bytes
    default_configured_nssai: Nssai
    disaster_roaming_information: UeParametersUpdateDisasterRoamingInformation
    me_routing_indicator: UeParametersUpdateRoutingIndicator
    protected_header_information: UeParametersUpdateProtectedHeader
    def __init__(self, data_set_type: _Optional[_Union[UeParametersUpdateDataSetType, str]] = ..., length_of_data_set: _Optional[int] = ..., secured_packet: _Optional[bytes] = ..., default_configured_nssai: _Optional[_Union[Nssai, _Mapping[_Any, _Any]]] = ..., disaster_roaming_information: _Optional[_Union[UeParametersUpdateDisasterRoamingInformation, _Mapping[_Any, _Any]]] = ..., me_routing_indicator: _Optional[_Union[UeParametersUpdateRoutingIndicator, _Mapping[_Any, _Any]]] = ..., protected_header_information: _Optional[_Union[UeParametersUpdateProtectedHeader, _Mapping[_Any, _Any]]] = ...) -> None: ...

class UeParametersUpdateDisasterRoamingInformation(_message.Message):
    __slots__ = ("drei", "aol", "dreieps")
    DREI_FIELD_NUMBER: _ClassVar[int]
    AOL_FIELD_NUMBER: _ClassVar[int]
    DREIEPS_FIELD_NUMBER: _ClassVar[int]
    drei: bool
    aol: bool
    dreieps: bool
    def __init__(self, drei: _Optional[bool] = ..., aol: _Optional[bool] = ..., dreieps: _Optional[bool] = ...) -> None: ...

class UeParametersUpdateRoutingIndicator(_message.Message):
    __slots__ = ("routing_indicator_digit_1", "routing_indicator_digit_2", "routing_indicator_digit_3", "routing_indicator_digit_4")
    ROUTING_INDICATOR_DIGIT_1_FIELD_NUMBER: _ClassVar[int]
    ROUTING_INDICATOR_DIGIT_2_FIELD_NUMBER: _ClassVar[int]
    ROUTING_INDICATOR_DIGIT_3_FIELD_NUMBER: _ClassVar[int]
    ROUTING_INDICATOR_DIGIT_4_FIELD_NUMBER: _ClassVar[int]
    routing_indicator_digit_1: int
    routing_indicator_digit_2: int
    routing_indicator_digit_3: int
    routing_indicator_digit_4: int
    def __init__(self, routing_indicator_digit_1: _Optional[int] = ..., routing_indicator_digit_2: _Optional[int] = ..., routing_indicator_digit_3: _Optional[int] = ..., routing_indicator_digit_4: _Optional[int] = ...) -> None: ...

class UeParametersUpdateProtectedHeader(_message.Message):
    __slots__ = ("reg", "ack", "upu_data_type")
    REG_FIELD_NUMBER: _ClassVar[int]
    ACK_FIELD_NUMBER: _ClassVar[int]
    UPU_DATA_TYPE_FIELD_NUMBER: _ClassVar[int]
    reg: bool
    ack: bool
    upu_data_type: UeParametersUpdateDataType
    def __init__(self, reg: _Optional[bool] = ..., ack: _Optional[bool] = ..., upu_data_type: _Optional[_Union[UeParametersUpdateDataType, str]] = ...) -> None: ...

class UeSecurityCapability(_message.Message):
    __slots__ = ("five_g_ea7", "five_g_ea6", "five_g_ea5", "five_g_ea4", "n_128_five_g_ea3", "n_128_five_g_ea2", "n_128_five_g_ea1", "five_g_ea0", "five_g_ia7", "five_g_ia6", "five_g_ia5", "five_g_ia4", "n_128_five_g_ia3", "n_128_five_g_ia2", "n_128_five_g_ia1", "five_g_ia0", "eea7", "eea6", "eea5", "eea4", "n_128_eea3", "n_128_eea2", "n_128_eea1", "eea0", "eia7", "eia6", "eia5", "eia4", "n_128_eia3", "n_128_eia2", "n_128_eia1", "eia0", "spare_octet_5", "spare_octet_6", "spare_octet_7", "spare_octet_8")
    FIVE_G_EA7_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_EA6_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_EA5_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_EA4_FIELD_NUMBER: _ClassVar[int]
    N_128_FIVE_G_EA3_FIELD_NUMBER: _ClassVar[int]
    N_128_FIVE_G_EA2_FIELD_NUMBER: _ClassVar[int]
    N_128_FIVE_G_EA1_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_EA0_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_IA7_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_IA6_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_IA5_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_IA4_FIELD_NUMBER: _ClassVar[int]
    N_128_FIVE_G_IA3_FIELD_NUMBER: _ClassVar[int]
    N_128_FIVE_G_IA2_FIELD_NUMBER: _ClassVar[int]
    N_128_FIVE_G_IA1_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_IA0_FIELD_NUMBER: _ClassVar[int]
    EEA7_FIELD_NUMBER: _ClassVar[int]
    EEA6_FIELD_NUMBER: _ClassVar[int]
    EEA5_FIELD_NUMBER: _ClassVar[int]
    EEA4_FIELD_NUMBER: _ClassVar[int]
    N_128_EEA3_FIELD_NUMBER: _ClassVar[int]
    N_128_EEA2_FIELD_NUMBER: _ClassVar[int]
    N_128_EEA1_FIELD_NUMBER: _ClassVar[int]
    EEA0_FIELD_NUMBER: _ClassVar[int]
    EIA7_FIELD_NUMBER: _ClassVar[int]
    EIA6_FIELD_NUMBER: _ClassVar[int]
    EIA5_FIELD_NUMBER: _ClassVar[int]
    EIA4_FIELD_NUMBER: _ClassVar[int]
    N_128_EIA3_FIELD_NUMBER: _ClassVar[int]
    N_128_EIA2_FIELD_NUMBER: _ClassVar[int]
    N_128_EIA1_FIELD_NUMBER: _ClassVar[int]
    EIA0_FIELD_NUMBER: _ClassVar[int]
    SPARE_OCTET_5_FIELD_NUMBER: _ClassVar[int]
    SPARE_OCTET_6_FIELD_NUMBER: _ClassVar[int]
    SPARE_OCTET_7_FIELD_NUMBER: _ClassVar[int]
    SPARE_OCTET_8_FIELD_NUMBER: _ClassVar[int]
    five_g_ea7: bool
    five_g_ea6: bool
    five_g_ea5: bool
    five_g_ea4: bool
    n_128_five_g_ea3: bool
    n_128_five_g_ea2: bool
    n_128_five_g_ea1: bool
    five_g_ea0: bool
    five_g_ia7: bool
    five_g_ia6: bool
    five_g_ia5: bool
    five_g_ia4: bool
    n_128_five_g_ia3: bool
    n_128_five_g_ia2: bool
    n_128_five_g_ia1: bool
    five_g_ia0: bool
    eea7: bool
    eea6: bool
    eea5: bool
    eea4: bool
    n_128_eea3: bool
    n_128_eea2: bool
    n_128_eea1: bool
    eea0: bool
    eia7: bool
    eia6: bool
    eia5: bool
    eia4: bool
    n_128_eia3: bool
    n_128_eia2: bool
    n_128_eia1: bool
    eia0: bool
    spare_octet_5: int
    spare_octet_6: int
    spare_octet_7: int
    spare_octet_8: int
    def __init__(self, five_g_ea7: _Optional[bool] = ..., five_g_ea6: _Optional[bool] = ..., five_g_ea5: _Optional[bool] = ..., five_g_ea4: _Optional[bool] = ..., n_128_five_g_ea3: _Optional[bool] = ..., n_128_five_g_ea2: _Optional[bool] = ..., n_128_five_g_ea1: _Optional[bool] = ..., five_g_ea0: _Optional[bool] = ..., five_g_ia7: _Optional[bool] = ..., five_g_ia6: _Optional[bool] = ..., five_g_ia5: _Optional[bool] = ..., five_g_ia4: _Optional[bool] = ..., n_128_five_g_ia3: _Optional[bool] = ..., n_128_five_g_ia2: _Optional[bool] = ..., n_128_five_g_ia1: _Optional[bool] = ..., five_g_ia0: _Optional[bool] = ..., eea7: _Optional[bool] = ..., eea6: _Optional[bool] = ..., eea5: _Optional[bool] = ..., eea4: _Optional[bool] = ..., n_128_eea3: _Optional[bool] = ..., n_128_eea2: _Optional[bool] = ..., n_128_eea1: _Optional[bool] = ..., eea0: _Optional[bool] = ..., eia7: _Optional[bool] = ..., eia6: _Optional[bool] = ..., eia5: _Optional[bool] = ..., eia4: _Optional[bool] = ..., n_128_eia3: _Optional[bool] = ..., n_128_eia2: _Optional[bool] = ..., n_128_eia1: _Optional[bool] = ..., eia0: _Optional[bool] = ..., spare_octet_5: _Optional[int] = ..., spare_octet_6: _Optional[int] = ..., spare_octet_7: _Optional[int] = ..., spare_octet_8: _Optional[int] = ...) -> None: ...

class UeUsageSetting(_message.Message):
    __slots__ = ("ue_s_usage_setting",)
    UE_S_USAGE_SETTING_FIELD_NUMBER: _ClassVar[int]
    ue_s_usage_setting: bool
    def __init__(self, ue_s_usage_setting: _Optional[bool] = ...) -> None: ...

class UeStatus(_message.Message):
    __slots__ = ("s1_mode_reg", "n1_mode_reg")
    S1_MODE_REG_FIELD_NUMBER: _ClassVar[int]
    N1_MODE_REG_FIELD_NUMBER: _ClassVar[int]
    s1_mode_reg: bool
    n1_mode_reg: bool
    def __init__(self, s1_mode_reg: _Optional[bool] = ..., n1_mode_reg: _Optional[bool] = ...) -> None: ...

class UplinkDataStatus(_message.Message):
    __slots__ = ("psi_0", "psi_1", "psi_2", "psi_3", "psi_4", "psi_5", "psi_6", "psi_7", "psi_8", "psi_9", "psi_10", "psi_11", "psi_12", "psi_13", "psi_14", "psi_15")
    PSI_0_FIELD_NUMBER: _ClassVar[int]
    PSI_1_FIELD_NUMBER: _ClassVar[int]
    PSI_2_FIELD_NUMBER: _ClassVar[int]
    PSI_3_FIELD_NUMBER: _ClassVar[int]
    PSI_4_FIELD_NUMBER: _ClassVar[int]
    PSI_5_FIELD_NUMBER: _ClassVar[int]
    PSI_6_FIELD_NUMBER: _ClassVar[int]
    PSI_7_FIELD_NUMBER: _ClassVar[int]
    PSI_8_FIELD_NUMBER: _ClassVar[int]
    PSI_9_FIELD_NUMBER: _ClassVar[int]
    PSI_10_FIELD_NUMBER: _ClassVar[int]
    PSI_11_FIELD_NUMBER: _ClassVar[int]
    PSI_12_FIELD_NUMBER: _ClassVar[int]
    PSI_13_FIELD_NUMBER: _ClassVar[int]
    PSI_14_FIELD_NUMBER: _ClassVar[int]
    PSI_15_FIELD_NUMBER: _ClassVar[int]
    psi_0: bool
    psi_1: bool
    psi_2: bool
    psi_3: bool
    psi_4: bool
    psi_5: bool
    psi_6: bool
    psi_7: bool
    psi_8: bool
    psi_9: bool
    psi_10: bool
    psi_11: bool
    psi_12: bool
    psi_13: bool
    psi_14: bool
    psi_15: bool
    def __init__(self, psi_0: _Optional[bool] = ..., psi_1: _Optional[bool] = ..., psi_2: _Optional[bool] = ..., psi_3: _Optional[bool] = ..., psi_4: _Optional[bool] = ..., psi_5: _Optional[bool] = ..., psi_6: _Optional[bool] = ..., psi_7: _Optional[bool] = ..., psi_8: _Optional[bool] = ..., psi_9: _Optional[bool] = ..., psi_10: _Optional[bool] = ..., psi_11: _Optional[bool] = ..., psi_12: _Optional[bool] = ..., psi_13: _Optional[bool] = ..., psi_14: _Optional[bool] = ..., psi_15: _Optional[bool] = ...) -> None: ...

class UeRadioCapabilityId(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class UeRadioCapabilityIdDeletionIndication(_message.Message):
    __slots__ = ("deletion_request",)
    DELETION_REQUEST_FIELD_NUMBER: _ClassVar[int]
    deletion_request: _nas_5gmm_common_pb2.UeRadioCapabilityIdDeletionRequestValue
    def __init__(self, deletion_request: _Optional[_Union[_nas_5gmm_common_pb2.UeRadioCapabilityIdDeletionRequestValue, str]] = ...) -> None: ...

class Truncated5gSTmsiConfiguration(_message.Message):
    __slots__ = ("truncated_amf_pointer_value", "truncated_amf_set_id_value")
    TRUNCATED_AMF_POINTER_VALUE_FIELD_NUMBER: _ClassVar[int]
    TRUNCATED_AMF_SET_ID_VALUE_FIELD_NUMBER: _ClassVar[int]
    truncated_amf_pointer_value: int
    truncated_amf_set_id_value: int
    def __init__(self, truncated_amf_pointer_value: _Optional[int] = ..., truncated_amf_set_id_value: _Optional[int] = ...) -> None: ...

class WusAssistanceInformation(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class N5gcIndication(_message.Message):
    __slots__ = ("n5_gcreg",)
    N5_GCREG_FIELD_NUMBER: _ClassVar[int]
    n5_gcreg: bool
    def __init__(self, n5_gcreg: _Optional[bool] = ...) -> None: ...

class NbN1ModeDrxParameters(_message.Message):
    __slots__ = ("nb_n1_mode_drx_value",)
    NB_N1_MODE_DRX_VALUE_FIELD_NUMBER: _ClassVar[int]
    nb_n1_mode_drx_value: _nas_5gmm_common_pb2.NbN1ModeDrxValue
    def __init__(self, nb_n1_mode_drx_value: _Optional[_Union[_nas_5gmm_common_pb2.NbN1ModeDrxValue, str]] = ...) -> None: ...

class AdditionalConfigurationIndication(_message.Message):
    __slots__ = ("scmr",)
    SCMR_FIELD_NUMBER: _ClassVar[int]
    scmr: bool
    def __init__(self, scmr: _Optional[bool] = ...) -> None: ...

class ExtendedRejectedNssai(_message.Message):
    __slots__ = ("partial_lists",)
    PARTIAL_LISTS_FIELD_NUMBER: _ClassVar[int]
    partial_lists: _containers.RepeatedCompositeFieldContainer[ExtendedRejectedNssaiPartialList]
    def __init__(self, partial_lists: _Optional[_Iterable[_Union[ExtendedRejectedNssaiPartialList, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class ExtendedRejectedNssaiPartialList(_message.Message):
    __slots__ = ("type_of_list", "number_of_elements", "back_off_timer_value", "rejected_snssais")
    TYPE_OF_LIST_FIELD_NUMBER: _ClassVar[int]
    NUMBER_OF_ELEMENTS_FIELD_NUMBER: _ClassVar[int]
    BACK_OFF_TIMER_VALUE_FIELD_NUMBER: _ClassVar[int]
    REJECTED_SNSSAIS_FIELD_NUMBER: _ClassVar[int]
    type_of_list: ExtendedRejectedNssaiTypeOfList
    number_of_elements: int
    back_off_timer_value: int
    rejected_snssais: _containers.RepeatedCompositeFieldContainer[ExtendedRejectedNssaiRejectedSnssai]
    def __init__(self, type_of_list: _Optional[_Union[ExtendedRejectedNssaiTypeOfList, str]] = ..., number_of_elements: _Optional[int] = ..., back_off_timer_value: _Optional[int] = ..., rejected_snssais: _Optional[_Iterable[_Union[ExtendedRejectedNssaiRejectedSnssai, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class ExtendedRejectedNssaiRejectedSnssai(_message.Message):
    __slots__ = ("length_of_rejected_snssai", "cause_value", "sst", "sd", "mapped_hplmn_sst", "mapped_hplmn_sd")
    LENGTH_OF_REJECTED_SNSSAI_FIELD_NUMBER: _ClassVar[int]
    CAUSE_VALUE_FIELD_NUMBER: _ClassVar[int]
    SST_FIELD_NUMBER: _ClassVar[int]
    SD_FIELD_NUMBER: _ClassVar[int]
    MAPPED_HPLMN_SST_FIELD_NUMBER: _ClassVar[int]
    MAPPED_HPLMN_SD_FIELD_NUMBER: _ClassVar[int]
    length_of_rejected_snssai: int
    cause_value: ExtendedRejectedNssaiCauseValue
    sst: int
    sd: int
    mapped_hplmn_sst: int
    mapped_hplmn_sd: int
    def __init__(self, length_of_rejected_snssai: _Optional[int] = ..., cause_value: _Optional[_Union[ExtendedRejectedNssaiCauseValue, str]] = ..., sst: _Optional[int] = ..., sd: _Optional[int] = ..., mapped_hplmn_sst: _Optional[int] = ..., mapped_hplmn_sd: _Optional[int] = ...) -> None: ...

class UeRequestType(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class PagingRestriction(_message.Message):
    __slots__ = ("paging_restriction_type", "pdu_session_masks")
    PAGING_RESTRICTION_TYPE_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_MASKS_FIELD_NUMBER: _ClassVar[int]
    paging_restriction_type: PagingRestrictionType
    pdu_session_masks: PagingRestrictionPduSessionMasks
    def __init__(self, paging_restriction_type: _Optional[_Union[PagingRestrictionType, str]] = ..., pdu_session_masks: _Optional[_Union[PagingRestrictionPduSessionMasks, _Mapping[_Any, _Any]]] = ...) -> None: ...

class PagingRestrictionPduSessionMasks(_message.Message):
    __slots__ = ("psi_1", "psi_2", "psi_3", "psi_4", "psi_5", "psi_6", "psi_7", "psi_8", "psi_9", "psi_10", "psi_11", "psi_12", "psi_13", "psi_14", "psi_15", "trailing_spare_octets")
    PSI_1_FIELD_NUMBER: _ClassVar[int]
    PSI_2_FIELD_NUMBER: _ClassVar[int]
    PSI_3_FIELD_NUMBER: _ClassVar[int]
    PSI_4_FIELD_NUMBER: _ClassVar[int]
    PSI_5_FIELD_NUMBER: _ClassVar[int]
    PSI_6_FIELD_NUMBER: _ClassVar[int]
    PSI_7_FIELD_NUMBER: _ClassVar[int]
    PSI_8_FIELD_NUMBER: _ClassVar[int]
    PSI_9_FIELD_NUMBER: _ClassVar[int]
    PSI_10_FIELD_NUMBER: _ClassVar[int]
    PSI_11_FIELD_NUMBER: _ClassVar[int]
    PSI_12_FIELD_NUMBER: _ClassVar[int]
    PSI_13_FIELD_NUMBER: _ClassVar[int]
    PSI_14_FIELD_NUMBER: _ClassVar[int]
    PSI_15_FIELD_NUMBER: _ClassVar[int]
    TRAILING_SPARE_OCTETS_FIELD_NUMBER: _ClassVar[int]
    psi_1: bool
    psi_2: bool
    psi_3: bool
    psi_4: bool
    psi_5: bool
    psi_6: bool
    psi_7: bool
    psi_8: bool
    psi_9: bool
    psi_10: bool
    psi_11: bool
    psi_12: bool
    psi_13: bool
    psi_14: bool
    psi_15: bool
    trailing_spare_octets: bytes
    def __init__(self, psi_1: _Optional[bool] = ..., psi_2: _Optional[bool] = ..., psi_3: _Optional[bool] = ..., psi_4: _Optional[bool] = ..., psi_5: _Optional[bool] = ..., psi_6: _Optional[bool] = ..., psi_7: _Optional[bool] = ..., psi_8: _Optional[bool] = ..., psi_9: _Optional[bool] = ..., psi_10: _Optional[bool] = ..., psi_11: _Optional[bool] = ..., psi_12: _Optional[bool] = ..., psi_13: _Optional[bool] = ..., psi_14: _Optional[bool] = ..., psi_15: _Optional[bool] = ..., trailing_spare_octets: _Optional[bytes] = ...) -> None: ...

class Nid(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class PeipsAssistanceInformation(_message.Message):
    __slots__ = ("type_parameter",)
    TYPE_PARAMETER_FIELD_NUMBER: _ClassVar[int]
    type_parameter: PeipsAssistanceInformationTypeParameter
    def __init__(self, type_parameter: _Optional[_Union[PeipsAssistanceInformationTypeParameter, _Mapping[_Any, _Any]]] = ...) -> None: ...

class PeipsAssistanceInformationTypeParameter(_message.Message):
    __slots__ = ("type_of_information", "paging_subgroup_id", "ue_paging_probability")
    TYPE_OF_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    PAGING_SUBGROUP_ID_FIELD_NUMBER: _ClassVar[int]
    UE_PAGING_PROBABILITY_FIELD_NUMBER: _ClassVar[int]
    type_of_information: PeipsAssistanceInformationType
    paging_subgroup_id: int
    ue_paging_probability: PeipsUePagingProbability
    def __init__(self, type_of_information: _Optional[_Union[PeipsAssistanceInformationType, str]] = ..., paging_subgroup_id: _Optional[int] = ..., ue_paging_probability: _Optional[_Union[PeipsUePagingProbability, str]] = ...) -> None: ...

class FiveGsAdditionalRequestResult(_message.Message):
    __slots__ = ("prd",)
    PRD_FIELD_NUMBER: _ClassVar[int]
    prd: _nas_5gmm_common_pb2.PagingRestrictionDecisionValue
    def __init__(self, prd: _Optional[_Union[_nas_5gmm_common_pb2.PagingRestrictionDecisionValue, str]] = ...) -> None: ...

class NssrgInformation(_message.Message):
    __slots__ = ("nssrg_values_for_snssai",)
    NSSRG_VALUES_FOR_SNSSAI_FIELD_NUMBER: _ClassVar[int]
    nssrg_values_for_snssai: _containers.RepeatedCompositeFieldContainer[NssrgValuesForSnssai]
    def __init__(self, nssrg_values_for_snssai: _Optional[_Iterable[_Union[NssrgValuesForSnssai, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class NssrgValuesForSnssai(_message.Message):
    __slots__ = ("length", "snssai_length", "snssai", "nssrg_values")
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    SNSSAI_LENGTH_FIELD_NUMBER: _ClassVar[int]
    SNSSAI_FIELD_NUMBER: _ClassVar[int]
    NSSRG_VALUES_FIELD_NUMBER: _ClassVar[int]
    length: int
    snssai_length: int
    snssai: _nas_common_ies_pb2.Snssai
    nssrg_values: _containers.RepeatedCompositeFieldContainer[NssrgValue]
    def __init__(self, length: _Optional[int] = ..., snssai_length: _Optional[int] = ..., snssai: _Optional[_Union[_nas_common_ies_pb2.Snssai, _Mapping[_Any, _Any]]] = ..., nssrg_values: _Optional[_Iterable[_Union[NssrgValue, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class NssrgValue(_message.Message):
    __slots__ = ("nssrg_value",)
    NSSRG_VALUE_FIELD_NUMBER: _ClassVar[int]
    nssrg_value: int
    def __init__(self, nssrg_value: _Optional[int] = ...) -> None: ...

class ListOfPlmnsToBeUsedInDisasterCondition(_message.Message):
    __slots__ = ("plmn_ids",)
    PLMN_IDS_FIELD_NUMBER: _ClassVar[int]
    plmn_ids: _containers.RepeatedCompositeFieldContainer[PlmnIdentity]
    def __init__(self, plmn_ids: _Optional[_Iterable[_Union[PlmnIdentity, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class RegistrationWaitRange(_message.Message):
    __slots__ = ("minimum_registration_wait_time", "maximum_registration_wait_time")
    MINIMUM_REGISTRATION_WAIT_TIME_FIELD_NUMBER: _ClassVar[int]
    MAXIMUM_REGISTRATION_WAIT_TIME_FIELD_NUMBER: _ClassVar[int]
    minimum_registration_wait_time: int
    maximum_registration_wait_time: int
    def __init__(self, minimum_registration_wait_time: _Optional[int] = ..., maximum_registration_wait_time: _Optional[int] = ...) -> None: ...

class PlmnIdentity(_message.Message):
    __slots__ = ("mcc_digit_1", "mcc_digit_2", "mcc_digit_3", "mnc_digit_3", "mnc_digit_1", "mnc_digit_2")
    MCC_DIGIT_1_FIELD_NUMBER: _ClassVar[int]
    MCC_DIGIT_2_FIELD_NUMBER: _ClassVar[int]
    MCC_DIGIT_3_FIELD_NUMBER: _ClassVar[int]
    MNC_DIGIT_3_FIELD_NUMBER: _ClassVar[int]
    MNC_DIGIT_1_FIELD_NUMBER: _ClassVar[int]
    MNC_DIGIT_2_FIELD_NUMBER: _ClassVar[int]
    mcc_digit_1: int
    mcc_digit_2: int
    mcc_digit_3: int
    mnc_digit_3: int
    mnc_digit_1: int
    mnc_digit_2: int
    def __init__(self, mcc_digit_1: _Optional[int] = ..., mcc_digit_2: _Optional[int] = ..., mcc_digit_3: _Optional[int] = ..., mnc_digit_3: _Optional[int] = ..., mnc_digit_1: _Optional[int] = ..., mnc_digit_2: _Optional[int] = ...) -> None: ...

class ExtendedCagInformationList(_message.Message):
    __slots__ = ("entries",)
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    entries: _containers.RepeatedCompositeFieldContainer[ExtendedCagInformationListEntry]
    def __init__(self, entries: _Optional[_Iterable[_Union[ExtendedCagInformationListEntry, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class ExtendedCagInformationListEntry(_message.Message):
    __slots__ = ("length_of_entry_contents", "plmn_identity", "cag_only", "lci", "caili", "length_of_cag_id_list", "cag_ids", "length_of_additional_info_list", "additional_info_items")
    LENGTH_OF_ENTRY_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    PLMN_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    CAG_ONLY_FIELD_NUMBER: _ClassVar[int]
    LCI_FIELD_NUMBER: _ClassVar[int]
    CAILI_FIELD_NUMBER: _ClassVar[int]
    LENGTH_OF_CAG_ID_LIST_FIELD_NUMBER: _ClassVar[int]
    CAG_IDS_FIELD_NUMBER: _ClassVar[int]
    LENGTH_OF_ADDITIONAL_INFO_LIST_FIELD_NUMBER: _ClassVar[int]
    ADDITIONAL_INFO_ITEMS_FIELD_NUMBER: _ClassVar[int]
    length_of_entry_contents: int
    plmn_identity: PlmnIdentity
    cag_only: bool
    lci: bool
    caili: bool
    length_of_cag_id_list: int
    cag_ids: _containers.RepeatedCompositeFieldContainer[ExtendedCagId]
    length_of_additional_info_list: int
    additional_info_items: _containers.RepeatedCompositeFieldContainer[ExtendedCagIdWithAdditionalInfo]
    def __init__(self, length_of_entry_contents: _Optional[int] = ..., plmn_identity: _Optional[_Union[PlmnIdentity, _Mapping[_Any, _Any]]] = ..., cag_only: _Optional[bool] = ..., lci: _Optional[bool] = ..., caili: _Optional[bool] = ..., length_of_cag_id_list: _Optional[int] = ..., cag_ids: _Optional[_Iterable[_Union[ExtendedCagId, _Mapping[_Any, _Any]]]] = ..., length_of_additional_info_list: _Optional[int] = ..., additional_info_items: _Optional[_Iterable[_Union[ExtendedCagIdWithAdditionalInfo, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class ExtendedCagId(_message.Message):
    __slots__ = ("cag_id",)
    CAG_ID_FIELD_NUMBER: _ClassVar[int]
    cag_id: bytes
    def __init__(self, cag_id: _Optional[bytes] = ...) -> None: ...

class ExtendedCagIdWithAdditionalInfo(_message.Message):
    __slots__ = ("length_of_contents", "cag_id", "svii", "tvii", "time_validity_information")
    LENGTH_OF_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    CAG_ID_FIELD_NUMBER: _ClassVar[int]
    SVII_FIELD_NUMBER: _ClassVar[int]
    TVII_FIELD_NUMBER: _ClassVar[int]
    TIME_VALIDITY_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    length_of_contents: int
    cag_id: ExtendedCagId
    svii: ExtendedCagValidityInformationIndicator
    tvii: bool
    time_validity_information: ExtendedCagTimeValidityInformation
    def __init__(self, length_of_contents: _Optional[int] = ..., cag_id: _Optional[_Union[ExtendedCagId, _Mapping[_Any, _Any]]] = ..., svii: _Optional[_Union[ExtendedCagValidityInformationIndicator, str]] = ..., tvii: _Optional[bool] = ..., time_validity_information: _Optional[_Union[ExtendedCagTimeValidityInformation, _Mapping[_Any, _Any]]] = ...) -> None: ...

class ExtendedCagTimeValidityInformation(_message.Message):
    __slots__ = ("number_of_time_periods", "time_periods")
    NUMBER_OF_TIME_PERIODS_FIELD_NUMBER: _ClassVar[int]
    TIME_PERIODS_FIELD_NUMBER: _ClassVar[int]
    number_of_time_periods: int
    time_periods: _containers.RepeatedCompositeFieldContainer[ExtendedCagTimePeriod]
    def __init__(self, number_of_time_periods: _Optional[int] = ..., time_periods: _Optional[_Iterable[_Union[ExtendedCagTimePeriod, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class ExtendedCagTimePeriod(_message.Message):
    __slots__ = ("time_period",)
    TIME_PERIOD_FIELD_NUMBER: _ClassVar[int]
    time_period: bytes
    def __init__(self, time_period: _Optional[bytes] = ...) -> None: ...

class NsagInformation(_message.Message):
    __slots__ = ("nsag_entries",)
    NSAG_ENTRIES_FIELD_NUMBER: _ClassVar[int]
    nsag_entries: _containers.RepeatedCompositeFieldContainer[NsagEntry]
    def __init__(self, nsag_entries: _Optional[_Iterable[_Union[NsagEntry, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class NsagEntry(_message.Message):
    __slots__ = ("length_of_nsag", "nsag_identifier", "snssai_list", "nsag_priority", "tai_list")
    LENGTH_OF_NSAG_FIELD_NUMBER: _ClassVar[int]
    NSAG_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    SNSSAI_LIST_FIELD_NUMBER: _ClassVar[int]
    NSAG_PRIORITY_FIELD_NUMBER: _ClassVar[int]
    TAI_LIST_FIELD_NUMBER: _ClassVar[int]
    length_of_nsag: int
    nsag_identifier: int
    snssai_list: NsagSnssaiList
    nsag_priority: int
    tai_list: NsagTaiList
    def __init__(self, length_of_nsag: _Optional[int] = ..., nsag_identifier: _Optional[int] = ..., snssai_list: _Optional[_Union[NsagSnssaiList, _Mapping[_Any, _Any]]] = ..., nsag_priority: _Optional[int] = ..., tai_list: _Optional[_Union[NsagTaiList, _Mapping[_Any, _Any]]] = ...) -> None: ...

class NsagSnssaiList(_message.Message):
    __slots__ = ("length", "snssais")
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    SNSSAIS_FIELD_NUMBER: _ClassVar[int]
    length: int
    snssais: _containers.RepeatedCompositeFieldContainer[NsagSnssai]
    def __init__(self, length: _Optional[int] = ..., snssais: _Optional[_Iterable[_Union[NsagSnssai, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class NsagSnssai(_message.Message):
    __slots__ = ("length", "sst", "sd")
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    SST_FIELD_NUMBER: _ClassVar[int]
    SD_FIELD_NUMBER: _ClassVar[int]
    length: int
    sst: int
    sd: int
    def __init__(self, length: _Optional[int] = ..., sst: _Optional[int] = ..., sd: _Optional[int] = ...) -> None: ...

class NsagTaiList(_message.Message):
    __slots__ = ("length", "tai_list")
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    TAI_LIST_FIELD_NUMBER: _ClassVar[int]
    length: int
    tai_list: FiveGsTrackingAreaIdentityList
    def __init__(self, length: _Optional[int] = ..., tai_list: _Optional[_Union[FiveGsTrackingAreaIdentityList, _Mapping[_Any, _Any]]] = ...) -> None: ...

class ProSeRelayTransactionIdentity(_message.Message):
    __slots__ = ("pro_se_relay_transaction_identity_value",)
    PRO_SE_RELAY_TRANSACTION_IDENTITY_VALUE_FIELD_NUMBER: _ClassVar[int]
    pro_se_relay_transaction_identity_value: int
    def __init__(self, pro_se_relay_transaction_identity_value: _Optional[int] = ...) -> None: ...

class RelayKeyRequestParameters(_message.Message):
    __slots__ = ("relay_service_code", "nonce_1", "ue_id_type", "suci", "cp_pruk_id")
    RELAY_SERVICE_CODE_FIELD_NUMBER: _ClassVar[int]
    NONCE_1_FIELD_NUMBER: _ClassVar[int]
    UE_ID_TYPE_FIELD_NUMBER: _ClassVar[int]
    SUCI_FIELD_NUMBER: _ClassVar[int]
    CP_PRUK_ID_FIELD_NUMBER: _ClassVar[int]
    relay_service_code: bytes
    nonce_1: bytes
    ue_id_type: RelayKeyUeIdType
    suci: RelayKeySuciUeId
    cp_pruk_id: bytes
    def __init__(self, relay_service_code: _Optional[bytes] = ..., nonce_1: _Optional[bytes] = ..., ue_id_type: _Optional[_Union[RelayKeyUeIdType, str]] = ..., suci: _Optional[_Union[RelayKeySuciUeId, _Mapping[_Any, _Any]]] = ..., cp_pruk_id: _Optional[bytes] = ...) -> None: ...

class RelayKeySuciUeId(_message.Message):
    __slots__ = ("length", "mobile_identity")
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    MOBILE_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    length: int
    mobile_identity: FiveGsMobileIdentity
    def __init__(self, length: _Optional[int] = ..., mobile_identity: _Optional[_Union[FiveGsMobileIdentity, _Mapping[_Any, _Any]]] = ...) -> None: ...

class RelayKeyResponseParameters(_message.Message):
    __slots__ = ("key_knr_prose", "nonce_2", "cp_pruk_id")
    KEY_KNR_PROSE_FIELD_NUMBER: _ClassVar[int]
    NONCE_2_FIELD_NUMBER: _ClassVar[int]
    CP_PRUK_ID_FIELD_NUMBER: _ClassVar[int]
    key_knr_prose: bytes
    nonce_2: bytes
    cp_pruk_id: bytes
    def __init__(self, key_knr_prose: _Optional[bytes] = ..., nonce_2: _Optional[bytes] = ..., cp_pruk_id: _Optional[bytes] = ...) -> None: ...

class PriorityIndicator(_message.Message):
    __slots__ = ("mpsi", "mcsi")
    MPSI_FIELD_NUMBER: _ClassVar[int]
    MCSI_FIELD_NUMBER: _ClassVar[int]
    mpsi: bool
    mcsi: bool
    def __init__(self, mpsi: _Optional[bool] = ..., mcsi: _Optional[bool] = ...) -> None: ...

class SnpnList(_message.Message):
    __slots__ = ("snpn_identities",)
    SNPN_IDENTITIES_FIELD_NUMBER: _ClassVar[int]
    snpn_identities: _containers.RepeatedCompositeFieldContainer[SnpnIdentity]
    def __init__(self, snpn_identities: _Optional[_Iterable[_Union[SnpnIdentity, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class SnpnIdentity(_message.Message):
    __slots__ = ("plmn_identity", "nid")
    PLMN_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    NID_FIELD_NUMBER: _ClassVar[int]
    plmn_identity: PlmnIdentity
    nid: bytes
    def __init__(self, plmn_identity: _Optional[_Union[PlmnIdentity, _Mapping[_Any, _Any]]] = ..., nid: _Optional[bytes] = ...) -> None: ...

class N3iwfIdentifier(_message.Message):
    __slots__ = ("n3iwf_identifier_type", "ipv4_address", "ipv6_address", "ipv4v6_address", "fqdn")
    N3IWF_IDENTIFIER_TYPE_FIELD_NUMBER: _ClassVar[int]
    IPV4_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    IPV6_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    IPV4V6_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    FQDN_FIELD_NUMBER: _ClassVar[int]
    n3iwf_identifier_type: N3iwfIdentifierType
    ipv4_address: bytes
    ipv6_address: bytes
    ipv4v6_address: N3iwfIpv4v6Address
    fqdn: bytes
    def __init__(self, n3iwf_identifier_type: _Optional[_Union[N3iwfIdentifierType, str]] = ..., ipv4_address: _Optional[bytes] = ..., ipv6_address: _Optional[bytes] = ..., ipv4v6_address: _Optional[_Union[N3iwfIpv4v6Address, _Mapping[_Any, _Any]]] = ..., fqdn: _Optional[bytes] = ...) -> None: ...

class N3iwfIpv4v6Address(_message.Message):
    __slots__ = ("ipv4_address", "ipv6_address")
    IPV4_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    IPV6_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    ipv4_address: bytes
    ipv6_address: bytes
    def __init__(self, ipv4_address: _Optional[bytes] = ..., ipv6_address: _Optional[bytes] = ...) -> None: ...

class TnanInformation(_message.Message):
    __slots__ = ("tngf_id_ind", "ssid_ind", "tngf_id_length", "tngf_id", "ssid_length", "ssid")
    TNGF_ID_IND_FIELD_NUMBER: _ClassVar[int]
    SSID_IND_FIELD_NUMBER: _ClassVar[int]
    TNGF_ID_LENGTH_FIELD_NUMBER: _ClassVar[int]
    TNGF_ID_FIELD_NUMBER: _ClassVar[int]
    SSID_LENGTH_FIELD_NUMBER: _ClassVar[int]
    SSID_FIELD_NUMBER: _ClassVar[int]
    tngf_id_ind: bool
    ssid_ind: bool
    tngf_id_length: int
    tngf_id: bytes
    ssid_length: int
    ssid: bytes
    def __init__(self, tngf_id_ind: _Optional[bool] = ..., ssid_ind: _Optional[bool] = ..., tngf_id_length: _Optional[int] = ..., tngf_id: _Optional[bytes] = ..., ssid_length: _Optional[int] = ..., ssid: _Optional[bytes] = ...) -> None: ...

class RanTimingSynchronization(_message.Message):
    __slots__ = ("rec_req",)
    REC_REQ_FIELD_NUMBER: _ClassVar[int]
    rec_req: bool
    def __init__(self, rec_req: _Optional[bool] = ...) -> None: ...

class ExtendedLadnInformation(_message.Message):
    __slots__ = ("ladns",)
    LADNS_FIELD_NUMBER: _ClassVar[int]
    ladns: _containers.RepeatedCompositeFieldContainer[ExtendedLadnEntry]
    def __init__(self, ladns: _Optional[_Iterable[_Union[ExtendedLadnEntry, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class ExtendedLadnEntry(_message.Message):
    __slots__ = ("length_of_dnn_value", "dnn_value", "snssai_length", "snssai", "tai_list_length", "tai_list")
    LENGTH_OF_DNN_VALUE_FIELD_NUMBER: _ClassVar[int]
    DNN_VALUE_FIELD_NUMBER: _ClassVar[int]
    SNSSAI_LENGTH_FIELD_NUMBER: _ClassVar[int]
    SNSSAI_FIELD_NUMBER: _ClassVar[int]
    TAI_LIST_LENGTH_FIELD_NUMBER: _ClassVar[int]
    TAI_LIST_FIELD_NUMBER: _ClassVar[int]
    length_of_dnn_value: int
    dnn_value: bytes
    snssai_length: int
    snssai: _nas_common_ies_pb2.Snssai
    tai_list_length: int
    tai_list: FiveGsTrackingAreaIdentityList
    def __init__(self, length_of_dnn_value: _Optional[int] = ..., dnn_value: _Optional[bytes] = ..., snssai_length: _Optional[int] = ..., snssai: _Optional[_Union[_nas_common_ies_pb2.Snssai, _Mapping[_Any, _Any]]] = ..., tai_list_length: _Optional[int] = ..., tai_list: _Optional[_Union[FiveGsTrackingAreaIdentityList, _Mapping[_Any, _Any]]] = ...) -> None: ...

class AlternativeNssai(_message.Message):
    __slots__ = ("entries",)
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    entries: _containers.RepeatedCompositeFieldContainer[AlternativeNssaiEntry]
    def __init__(self, entries: _Optional[_Iterable[_Union[AlternativeNssaiEntry, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class AlternativeNssaiEntry(_message.Message):
    __slots__ = ("snssai_to_be_replaced", "alternative_snssai")
    SNSSAI_TO_BE_REPLACED_FIELD_NUMBER: _ClassVar[int]
    ALTERNATIVE_SNSSAI_FIELD_NUMBER: _ClassVar[int]
    snssai_to_be_replaced: EmbeddedSnssai
    alternative_snssai: EmbeddedSnssai
    def __init__(self, snssai_to_be_replaced: _Optional[_Union[EmbeddedSnssai, _Mapping[_Any, _Any]]] = ..., alternative_snssai: _Optional[_Union[EmbeddedSnssai, _Mapping[_Any, _Any]]] = ...) -> None: ...

class EmbeddedSnssai(_message.Message):
    __slots__ = ("length_of_snssai_contents", "snssai")
    LENGTH_OF_SNSSAI_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    SNSSAI_FIELD_NUMBER: _ClassVar[int]
    length_of_snssai_contents: int
    snssai: _nas_common_ies_pb2.Snssai
    def __init__(self, length_of_snssai_contents: _Optional[int] = ..., snssai: _Optional[_Union[_nas_common_ies_pb2.Snssai, _Mapping[_Any, _Any]]] = ...) -> None: ...

class Type6IeContainer(_message.Message):
    __slots__ = ("entries",)
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    entries: _containers.RepeatedCompositeFieldContainer[Type6IeContainerEntry]
    def __init__(self, entries: _Optional[_Iterable[_Union[Type6IeContainerEntry, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class Type6IeContainerEntry(_message.Message):
    __slots__ = ("iei", "length", "extended_ladn_information", "snssai_location_validity_information", "partially_allowed_nssai", "partially_rejected_nssai", "unknown")
    class Type6IeContainerIei(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        TYPE_6_IE_CONTAINER_IEI_UNSPECIFIED: _ClassVar[Type6IeContainerEntry.Type6IeContainerIei]
        TYPE_6_IE_CONTAINER_IEI_EXTENDED_LADN_INFORMATION: _ClassVar[Type6IeContainerEntry.Type6IeContainerIei]
        TYPE_6_IE_CONTAINER_IEI_SNSSAI_LOCATION_VALIDITY_INFORMATION: _ClassVar[Type6IeContainerEntry.Type6IeContainerIei]
        TYPE_6_IE_CONTAINER_IEI_PARTIALLY_ALLOWED_NSSAI: _ClassVar[Type6IeContainerEntry.Type6IeContainerIei]
        TYPE_6_IE_CONTAINER_IEI_PARTIALLY_REJECTED_NSSAI: _ClassVar[Type6IeContainerEntry.Type6IeContainerIei]
    TYPE_6_IE_CONTAINER_IEI_UNSPECIFIED: Type6IeContainerEntry.Type6IeContainerIei
    TYPE_6_IE_CONTAINER_IEI_EXTENDED_LADN_INFORMATION: Type6IeContainerEntry.Type6IeContainerIei
    TYPE_6_IE_CONTAINER_IEI_SNSSAI_LOCATION_VALIDITY_INFORMATION: Type6IeContainerEntry.Type6IeContainerIei
    TYPE_6_IE_CONTAINER_IEI_PARTIALLY_ALLOWED_NSSAI: Type6IeContainerEntry.Type6IeContainerIei
    TYPE_6_IE_CONTAINER_IEI_PARTIALLY_REJECTED_NSSAI: Type6IeContainerEntry.Type6IeContainerIei
    IEI_FIELD_NUMBER: _ClassVar[int]
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_LADN_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    SNSSAI_LOCATION_VALIDITY_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    PARTIALLY_ALLOWED_NSSAI_FIELD_NUMBER: _ClassVar[int]
    PARTIALLY_REJECTED_NSSAI_FIELD_NUMBER: _ClassVar[int]
    UNKNOWN_FIELD_NUMBER: _ClassVar[int]
    iei: Type6IeContainerEntry.Type6IeContainerIei
    length: int
    extended_ladn_information: ExtendedLadnInformation
    snssai_location_validity_information: SnssaiLocationValidityInformation
    partially_allowed_nssai: PartialNssai
    partially_rejected_nssai: PartialNssai
    unknown: UnknownType6Ie
    def __init__(self, iei: _Optional[_Union[Type6IeContainerEntry.Type6IeContainerIei, str]] = ..., length: _Optional[int] = ..., extended_ladn_information: _Optional[_Union[ExtendedLadnInformation, _Mapping[_Any, _Any]]] = ..., snssai_location_validity_information: _Optional[_Union[SnssaiLocationValidityInformation, _Mapping[_Any, _Any]]] = ..., partially_allowed_nssai: _Optional[_Union[PartialNssai, _Mapping[_Any, _Any]]] = ..., partially_rejected_nssai: _Optional[_Union[PartialNssai, _Mapping[_Any, _Any]]] = ..., unknown: _Optional[_Union[UnknownType6Ie, _Mapping[_Any, _Any]]] = ...) -> None: ...

class UnknownType6Ie(_message.Message):
    __slots__ = ("contents",)
    CONTENTS_FIELD_NUMBER: _ClassVar[int]
    contents: bytes
    def __init__(self, contents: _Optional[bytes] = ...) -> None: ...

class Non3gppAccessPathSwitchingIndication(_message.Message):
    __slots__ = ("naps",)
    NAPS_FIELD_NUMBER: _ClassVar[int]
    naps: bool
    def __init__(self, naps: _Optional[bool] = ...) -> None: ...

class SnssaiLocationValidityInformation(_message.Message):
    __slots__ = ("entries",)
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    entries: _containers.RepeatedCompositeFieldContainer[SnssaiLocationValidityEntry]
    def __init__(self, entries: _Optional[_Iterable[_Union[SnssaiLocationValidityEntry, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class SnssaiLocationValidityEntry(_message.Message):
    __slots__ = ("length", "snssai", "ns_aos")
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    SNSSAI_FIELD_NUMBER: _ClassVar[int]
    NS_AOS_FIELD_NUMBER: _ClassVar[int]
    length: int
    snssai: EmbeddedSnssai
    ns_aos: SnssaiLocationValidityNsAos
    def __init__(self, length: _Optional[int] = ..., snssai: _Optional[_Union[EmbeddedSnssai, _Mapping[_Any, _Any]]] = ..., ns_aos: _Optional[_Union[SnssaiLocationValidityNsAos, _Mapping[_Any, _Any]]] = ...) -> None: ...

class SnssaiLocationValidityNsAos(_message.Message):
    __slots__ = ("number_of_nr_cgis", "nr_cgis")
    NUMBER_OF_NR_CGIS_FIELD_NUMBER: _ClassVar[int]
    NR_CGIS_FIELD_NUMBER: _ClassVar[int]
    number_of_nr_cgis: int
    nr_cgis: _containers.RepeatedCompositeFieldContainer[SnssaiLocationValidityNrCgi]
    def __init__(self, number_of_nr_cgis: _Optional[int] = ..., nr_cgis: _Optional[_Iterable[_Union[SnssaiLocationValidityNrCgi, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class SnssaiLocationValidityNrCgi(_message.Message):
    __slots__ = ("nr_cell_id", "mcc_digit_2", "mcc_digit_1", "mnc_digit_3", "mcc_digit_3", "mnc_digit_2", "mnc_digit_1")
    NR_CELL_ID_FIELD_NUMBER: _ClassVar[int]
    MCC_DIGIT_2_FIELD_NUMBER: _ClassVar[int]
    MCC_DIGIT_1_FIELD_NUMBER: _ClassVar[int]
    MNC_DIGIT_3_FIELD_NUMBER: _ClassVar[int]
    MCC_DIGIT_3_FIELD_NUMBER: _ClassVar[int]
    MNC_DIGIT_2_FIELD_NUMBER: _ClassVar[int]
    MNC_DIGIT_1_FIELD_NUMBER: _ClassVar[int]
    nr_cell_id: int
    mcc_digit_2: int
    mcc_digit_1: int
    mnc_digit_3: int
    mcc_digit_3: int
    mnc_digit_2: int
    mnc_digit_1: int
    def __init__(self, nr_cell_id: _Optional[int] = ..., mcc_digit_2: _Optional[int] = ..., mcc_digit_1: _Optional[int] = ..., mnc_digit_3: _Optional[int] = ..., mcc_digit_3: _Optional[int] = ..., mnc_digit_2: _Optional[int] = ..., mnc_digit_1: _Optional[int] = ...) -> None: ...

class SnssaiTimeValidityInformation(_message.Message):
    __slots__ = ("entries",)
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    entries: _containers.RepeatedCompositeFieldContainer[SnssaiTimeValidityEntry]
    def __init__(self, entries: _Optional[_Iterable[_Union[SnssaiTimeValidityEntry, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class SnssaiTimeValidityEntry(_message.Message):
    __slots__ = ("length", "snssai", "time_validity")
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    SNSSAI_FIELD_NUMBER: _ClassVar[int]
    TIME_VALIDITY_FIELD_NUMBER: _ClassVar[int]
    length: int
    snssai: EmbeddedSnssai
    time_validity: SnssaiTimeValidityBlock
    def __init__(self, length: _Optional[int] = ..., snssai: _Optional[_Union[EmbeddedSnssai, _Mapping[_Any, _Any]]] = ..., time_validity: _Optional[_Union[SnssaiTimeValidityBlock, _Mapping[_Any, _Any]]] = ...) -> None: ...

class SnssaiTimeValidityBlock(_message.Message):
    __slots__ = ("length", "time_windows")
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    TIME_WINDOWS_FIELD_NUMBER: _ClassVar[int]
    length: int
    time_windows: _containers.RepeatedCompositeFieldContainer[SnssaiTimeValidityWindow]
    def __init__(self, length: _Optional[int] = ..., time_windows: _Optional[_Iterable[_Union[SnssaiTimeValidityWindow, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class SnssaiTimeValidityWindow(_message.Message):
    __slots__ = ("length_of_time_window", "start_time", "stop_time", "recurrence")
    LENGTH_OF_TIME_WINDOW_FIELD_NUMBER: _ClassVar[int]
    START_TIME_FIELD_NUMBER: _ClassVar[int]
    STOP_TIME_FIELD_NUMBER: _ClassVar[int]
    RECURRENCE_FIELD_NUMBER: _ClassVar[int]
    length_of_time_window: int
    start_time: int
    stop_time: int
    recurrence: SnssaiTimeValidityRecurrence
    def __init__(self, length_of_time_window: _Optional[int] = ..., start_time: _Optional[int] = ..., stop_time: _Optional[int] = ..., recurrence: _Optional[_Union[SnssaiTimeValidityRecurrence, _Mapping[_Any, _Any]]] = ...) -> None: ...

class SnssaiTimeValidityRecurrence(_message.Message):
    __slots__ = ("recurrence_pattern", "recurrence_end_time")
    class RecurrencePattern(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RECURRENCE_PATTERN_EVERYDAY: _ClassVar[SnssaiTimeValidityRecurrence.RecurrencePattern]
        RECURRENCE_PATTERN_EVERY_WEEKDAY: _ClassVar[SnssaiTimeValidityRecurrence.RecurrencePattern]
        RECURRENCE_PATTERN_EVERY_WEEK: _ClassVar[SnssaiTimeValidityRecurrence.RecurrencePattern]
        RECURRENCE_PATTERN_EVERY_2_WEEKS: _ClassVar[SnssaiTimeValidityRecurrence.RecurrencePattern]
        RECURRENCE_PATTERN_EVERY_MONTH_ABSOLUTE: _ClassVar[SnssaiTimeValidityRecurrence.RecurrencePattern]
        RECURRENCE_PATTERN_EVERY_MONTH_RELATIVE: _ClassVar[SnssaiTimeValidityRecurrence.RecurrencePattern]
        RECURRENCE_PATTERN_EVERY_QUARTER_ABSOLUTE: _ClassVar[SnssaiTimeValidityRecurrence.RecurrencePattern]
        RECURRENCE_PATTERN_EVERY_QUARTER_RELATIVE: _ClassVar[SnssaiTimeValidityRecurrence.RecurrencePattern]
        RECURRENCE_PATTERN_EVERY_6_MONTHS_ABSOLUTE: _ClassVar[SnssaiTimeValidityRecurrence.RecurrencePattern]
        RECURRENCE_PATTERN_EVERY_6_MONTHS_RELATIVE: _ClassVar[SnssaiTimeValidityRecurrence.RecurrencePattern]
    RECURRENCE_PATTERN_EVERYDAY: SnssaiTimeValidityRecurrence.RecurrencePattern
    RECURRENCE_PATTERN_EVERY_WEEKDAY: SnssaiTimeValidityRecurrence.RecurrencePattern
    RECURRENCE_PATTERN_EVERY_WEEK: SnssaiTimeValidityRecurrence.RecurrencePattern
    RECURRENCE_PATTERN_EVERY_2_WEEKS: SnssaiTimeValidityRecurrence.RecurrencePattern
    RECURRENCE_PATTERN_EVERY_MONTH_ABSOLUTE: SnssaiTimeValidityRecurrence.RecurrencePattern
    RECURRENCE_PATTERN_EVERY_MONTH_RELATIVE: SnssaiTimeValidityRecurrence.RecurrencePattern
    RECURRENCE_PATTERN_EVERY_QUARTER_ABSOLUTE: SnssaiTimeValidityRecurrence.RecurrencePattern
    RECURRENCE_PATTERN_EVERY_QUARTER_RELATIVE: SnssaiTimeValidityRecurrence.RecurrencePattern
    RECURRENCE_PATTERN_EVERY_6_MONTHS_ABSOLUTE: SnssaiTimeValidityRecurrence.RecurrencePattern
    RECURRENCE_PATTERN_EVERY_6_MONTHS_RELATIVE: SnssaiTimeValidityRecurrence.RecurrencePattern
    RECURRENCE_PATTERN_FIELD_NUMBER: _ClassVar[int]
    RECURRENCE_END_TIME_FIELD_NUMBER: _ClassVar[int]
    recurrence_pattern: SnssaiTimeValidityRecurrence.RecurrencePattern
    recurrence_end_time: int
    def __init__(self, recurrence_pattern: _Optional[_Union[SnssaiTimeValidityRecurrence.RecurrencePattern, str]] = ..., recurrence_end_time: _Optional[int] = ...) -> None: ...

class Non3gppPathSwitchingInformation(_message.Message):
    __slots__ = ("nsonr",)
    NSONR_FIELD_NUMBER: _ClassVar[int]
    nsonr: bool
    def __init__(self, nsonr: _Optional[bool] = ...) -> None: ...

class PartialNssai(_message.Message):
    __slots__ = ("entries",)
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    entries: _containers.RepeatedCompositeFieldContainer[PartialNssaiEntry]
    def __init__(self, entries: _Optional[_Iterable[_Union[PartialNssaiEntry, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class PartialNssaiEntry(_message.Message):
    __slots__ = ("snssai", "tracking_area_identity_list")
    SNSSAI_FIELD_NUMBER: _ClassVar[int]
    TRACKING_AREA_IDENTITY_LIST_FIELD_NUMBER: _ClassVar[int]
    snssai: EmbeddedSnssai
    tracking_area_identity_list: PartialNssaiTrackingAreaIdentityList
    def __init__(self, snssai: _Optional[_Union[EmbeddedSnssai, _Mapping[_Any, _Any]]] = ..., tracking_area_identity_list: _Optional[_Union[PartialNssaiTrackingAreaIdentityList, _Mapping[_Any, _Any]]] = ...) -> None: ...

class PartialNssaiTrackingAreaIdentityList(_message.Message):
    __slots__ = ("length", "tracking_area_identity_list")
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    TRACKING_AREA_IDENTITY_LIST_FIELD_NUMBER: _ClassVar[int]
    length: int
    tracking_area_identity_list: FiveGsTrackingAreaIdentityList
    def __init__(self, length: _Optional[int] = ..., tracking_area_identity_list: _Optional[_Union[FiveGsTrackingAreaIdentityList, _Mapping[_Any, _Any]]] = ...) -> None: ...

class Aun3Indication(_message.Message):
    __slots__ = ("aun3_reg",)
    AUN3_REG_FIELD_NUMBER: _ClassVar[int]
    aun3_reg: bool
    def __init__(self, aun3_reg: _Optional[bool] = ...) -> None: ...

class FeatureAuthorizationIndication(_message.Message):
    __slots__ = ("mbsrai", "hpase", "spare_octets")
    class MbsrAuthorizationIndication(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        MBSR_AUTHORIZATION_INDICATION_NO_INFORMATION: _ClassVar[FeatureAuthorizationIndication.MbsrAuthorizationIndication]
        MBSR_AUTHORIZATION_INDICATION_NOT_AUTHORIZED_TO_OPERATE_AS_MBSR_BUT_ALLOWED_TO_OPERATE_AS_A_UE: _ClassVar[FeatureAuthorizationIndication.MbsrAuthorizationIndication]
        MBSR_AUTHORIZATION_INDICATION_AUTHORIZED_TO_OPERATE_AS_MBSR: _ClassVar[FeatureAuthorizationIndication.MbsrAuthorizationIndication]
    MBSR_AUTHORIZATION_INDICATION_NO_INFORMATION: FeatureAuthorizationIndication.MbsrAuthorizationIndication
    MBSR_AUTHORIZATION_INDICATION_NOT_AUTHORIZED_TO_OPERATE_AS_MBSR_BUT_ALLOWED_TO_OPERATE_AS_A_UE: FeatureAuthorizationIndication.MbsrAuthorizationIndication
    MBSR_AUTHORIZATION_INDICATION_AUTHORIZED_TO_OPERATE_AS_MBSR: FeatureAuthorizationIndication.MbsrAuthorizationIndication
    MBSRAI_FIELD_NUMBER: _ClassVar[int]
    HPASE_FIELD_NUMBER: _ClassVar[int]
    SPARE_OCTETS_FIELD_NUMBER: _ClassVar[int]
    mbsrai: FeatureAuthorizationIndication.MbsrAuthorizationIndication
    hpase: bool
    spare_octets: bytes
    def __init__(self, mbsrai: _Optional[_Union[FeatureAuthorizationIndication.MbsrAuthorizationIndication, str]] = ..., hpase: _Optional[bool] = ..., spare_octets: _Optional[bytes] = ...) -> None: ...

class PayloadContainerInformation(_message.Message):
    __slots__ = ("pru",)
    PRU_FIELD_NUMBER: _ClassVar[int]
    pru: bool
    def __init__(self, pru: _Optional[bool] = ...) -> None: ...

class Aun3DeviceSecurityKey(_message.Message):
    __slots__ = ("askt", "length_of_key_content", "key_content")
    class Aun3DeviceSecurityKeyType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        AUN3_DEVICE_SECURITY_KEY_TYPE_MASTER_SESSION_KEY: _ClassVar[Aun3DeviceSecurityKey.Aun3DeviceSecurityKeyType]
        AUN3_DEVICE_SECURITY_KEY_TYPE_KWAGF_KEY: _ClassVar[Aun3DeviceSecurityKey.Aun3DeviceSecurityKeyType]
    AUN3_DEVICE_SECURITY_KEY_TYPE_MASTER_SESSION_KEY: Aun3DeviceSecurityKey.Aun3DeviceSecurityKeyType
    AUN3_DEVICE_SECURITY_KEY_TYPE_KWAGF_KEY: Aun3DeviceSecurityKey.Aun3DeviceSecurityKeyType
    ASKT_FIELD_NUMBER: _ClassVar[int]
    LENGTH_OF_KEY_CONTENT_FIELD_NUMBER: _ClassVar[int]
    KEY_CONTENT_FIELD_NUMBER: _ClassVar[int]
    askt: Aun3DeviceSecurityKey.Aun3DeviceSecurityKeyType
    length_of_key_content: int
    key_content: bytes
    def __init__(self, askt: _Optional[_Union[Aun3DeviceSecurityKey.Aun3DeviceSecurityKeyType, str]] = ..., length_of_key_content: _Optional[int] = ..., key_content: _Optional[bytes] = ...) -> None: ...

class OnDemandNssai(_message.Message):
    __slots__ = ("information",)
    INFORMATION_FIELD_NUMBER: _ClassVar[int]
    information: _containers.RepeatedCompositeFieldContainer[OnDemandNssaiInformation]
    def __init__(self, information: _Optional[_Iterable[_Union[OnDemandNssaiInformation, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class OnDemandNssaiInformation(_message.Message):
    __slots__ = ("length_of_information", "on_demand_snssai", "slice_deregistration_inactivity_timer")
    LENGTH_OF_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    ON_DEMAND_SNSSAI_FIELD_NUMBER: _ClassVar[int]
    SLICE_DEREGISTRATION_INACTIVITY_TIMER_FIELD_NUMBER: _ClassVar[int]
    length_of_information: int
    on_demand_snssai: EmbeddedSnssai
    slice_deregistration_inactivity_timer: SliceDeregistrationInactivityTimer
    def __init__(self, length_of_information: _Optional[int] = ..., on_demand_snssai: _Optional[_Union[EmbeddedSnssai, _Mapping[_Any, _Any]]] = ..., slice_deregistration_inactivity_timer: _Optional[_Union[SliceDeregistrationInactivityTimer, _Mapping[_Any, _Any]]] = ...) -> None: ...

class SliceDeregistrationInactivityTimer(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class ExtendedFiveGmmCause(_message.Message):
    __slots__ = ("sat_nr",)
    SAT_NR_FIELD_NUMBER: _ClassVar[int]
    sat_nr: bool
    def __init__(self, sat_nr: _Optional[bool] = ...) -> None: ...

class AccessTechnologyUtilizationControl(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class LpWuspsAssistanceInformation(_message.Message):
    __slots__ = ("assistance_information_type",)
    ASSISTANCE_INFORMATION_TYPE_FIELD_NUMBER: _ClassVar[int]
    assistance_information_type: LpWuspsAssistanceInformationType
    def __init__(self, assistance_information_type: _Optional[_Union[LpWuspsAssistanceInformationType, _Mapping[_Any, _Any]]] = ...) -> None: ...

class LpWuspsAssistanceInformationType(_message.Message):
    __slots__ = ("type_of_information", "lp_wusps_paging_subgroup_id", "ue_paging_probability_information")
    class TypeOfInformation(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        TYPE_OF_INFORMATION_LP_WUSPS_PAGING_SUBGROUP_ID: _ClassVar[LpWuspsAssistanceInformationType.TypeOfInformation]
        TYPE_OF_INFORMATION_UE_PAGING_PROBABILITY_INFORMATION: _ClassVar[LpWuspsAssistanceInformationType.TypeOfInformation]
    TYPE_OF_INFORMATION_LP_WUSPS_PAGING_SUBGROUP_ID: LpWuspsAssistanceInformationType.TypeOfInformation
    TYPE_OF_INFORMATION_UE_PAGING_PROBABILITY_INFORMATION: LpWuspsAssistanceInformationType.TypeOfInformation
    class UePagingProbability(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UE_PAGING_PROBABILITY_P00: _ClassVar[LpWuspsAssistanceInformationType.UePagingProbability]
        UE_PAGING_PROBABILITY_P05: _ClassVar[LpWuspsAssistanceInformationType.UePagingProbability]
        UE_PAGING_PROBABILITY_P10: _ClassVar[LpWuspsAssistanceInformationType.UePagingProbability]
        UE_PAGING_PROBABILITY_P15: _ClassVar[LpWuspsAssistanceInformationType.UePagingProbability]
        UE_PAGING_PROBABILITY_P20: _ClassVar[LpWuspsAssistanceInformationType.UePagingProbability]
        UE_PAGING_PROBABILITY_P25: _ClassVar[LpWuspsAssistanceInformationType.UePagingProbability]
        UE_PAGING_PROBABILITY_P30: _ClassVar[LpWuspsAssistanceInformationType.UePagingProbability]
        UE_PAGING_PROBABILITY_P35: _ClassVar[LpWuspsAssistanceInformationType.UePagingProbability]
        UE_PAGING_PROBABILITY_P40: _ClassVar[LpWuspsAssistanceInformationType.UePagingProbability]
        UE_PAGING_PROBABILITY_P45: _ClassVar[LpWuspsAssistanceInformationType.UePagingProbability]
        UE_PAGING_PROBABILITY_P50: _ClassVar[LpWuspsAssistanceInformationType.UePagingProbability]
        UE_PAGING_PROBABILITY_P55: _ClassVar[LpWuspsAssistanceInformationType.UePagingProbability]
        UE_PAGING_PROBABILITY_P60: _ClassVar[LpWuspsAssistanceInformationType.UePagingProbability]
        UE_PAGING_PROBABILITY_P65: _ClassVar[LpWuspsAssistanceInformationType.UePagingProbability]
        UE_PAGING_PROBABILITY_P70: _ClassVar[LpWuspsAssistanceInformationType.UePagingProbability]
        UE_PAGING_PROBABILITY_P75: _ClassVar[LpWuspsAssistanceInformationType.UePagingProbability]
        UE_PAGING_PROBABILITY_P80: _ClassVar[LpWuspsAssistanceInformationType.UePagingProbability]
        UE_PAGING_PROBABILITY_P85: _ClassVar[LpWuspsAssistanceInformationType.UePagingProbability]
        UE_PAGING_PROBABILITY_P90: _ClassVar[LpWuspsAssistanceInformationType.UePagingProbability]
        UE_PAGING_PROBABILITY_P95: _ClassVar[LpWuspsAssistanceInformationType.UePagingProbability]
        UE_PAGING_PROBABILITY_P100: _ClassVar[LpWuspsAssistanceInformationType.UePagingProbability]
    UE_PAGING_PROBABILITY_P00: LpWuspsAssistanceInformationType.UePagingProbability
    UE_PAGING_PROBABILITY_P05: LpWuspsAssistanceInformationType.UePagingProbability
    UE_PAGING_PROBABILITY_P10: LpWuspsAssistanceInformationType.UePagingProbability
    UE_PAGING_PROBABILITY_P15: LpWuspsAssistanceInformationType.UePagingProbability
    UE_PAGING_PROBABILITY_P20: LpWuspsAssistanceInformationType.UePagingProbability
    UE_PAGING_PROBABILITY_P25: LpWuspsAssistanceInformationType.UePagingProbability
    UE_PAGING_PROBABILITY_P30: LpWuspsAssistanceInformationType.UePagingProbability
    UE_PAGING_PROBABILITY_P35: LpWuspsAssistanceInformationType.UePagingProbability
    UE_PAGING_PROBABILITY_P40: LpWuspsAssistanceInformationType.UePagingProbability
    UE_PAGING_PROBABILITY_P45: LpWuspsAssistanceInformationType.UePagingProbability
    UE_PAGING_PROBABILITY_P50: LpWuspsAssistanceInformationType.UePagingProbability
    UE_PAGING_PROBABILITY_P55: LpWuspsAssistanceInformationType.UePagingProbability
    UE_PAGING_PROBABILITY_P60: LpWuspsAssistanceInformationType.UePagingProbability
    UE_PAGING_PROBABILITY_P65: LpWuspsAssistanceInformationType.UePagingProbability
    UE_PAGING_PROBABILITY_P70: LpWuspsAssistanceInformationType.UePagingProbability
    UE_PAGING_PROBABILITY_P75: LpWuspsAssistanceInformationType.UePagingProbability
    UE_PAGING_PROBABILITY_P80: LpWuspsAssistanceInformationType.UePagingProbability
    UE_PAGING_PROBABILITY_P85: LpWuspsAssistanceInformationType.UePagingProbability
    UE_PAGING_PROBABILITY_P90: LpWuspsAssistanceInformationType.UePagingProbability
    UE_PAGING_PROBABILITY_P95: LpWuspsAssistanceInformationType.UePagingProbability
    UE_PAGING_PROBABILITY_P100: LpWuspsAssistanceInformationType.UePagingProbability
    TYPE_OF_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    LP_WUSPS_PAGING_SUBGROUP_ID_FIELD_NUMBER: _ClassVar[int]
    UE_PAGING_PROBABILITY_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    type_of_information: LpWuspsAssistanceInformationType.TypeOfInformation
    lp_wusps_paging_subgroup_id: int
    ue_paging_probability_information: LpWuspsAssistanceInformationType.UePagingProbability
    def __init__(self, type_of_information: _Optional[_Union[LpWuspsAssistanceInformationType.TypeOfInformation, str]] = ..., lp_wusps_paging_subgroup_id: _Optional[int] = ..., ue_paging_probability_information: _Optional[_Union[LpWuspsAssistanceInformationType.UePagingProbability, str]] = ...) -> None: ...

class LpWusStatus(_message.Message):
    __slots__ = ("lws",)
    LWS_FIELD_NUMBER: _ClassVar[int]
    lws: bool
    def __init__(self, lws: _Optional[bool] = ...) -> None: ...
