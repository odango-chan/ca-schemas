from google.protobuf import descriptor_pb2 as _descriptor_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import Any as _Any, ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class NasIeFormat(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NAS_IE_FORMAT_UNSPECIFIED: _ClassVar[NasIeFormat]
    NAS_IE_FORMAT_V: _ClassVar[NasIeFormat]
    NAS_IE_FORMAT_T: _ClassVar[NasIeFormat]
    NAS_IE_FORMAT_TV: _ClassVar[NasIeFormat]
    NAS_IE_FORMAT_LV: _ClassVar[NasIeFormat]
    NAS_IE_FORMAT_TLV: _ClassVar[NasIeFormat]
    NAS_IE_FORMAT_LV_E: _ClassVar[NasIeFormat]
    NAS_IE_FORMAT_TLV_E: _ClassVar[NasIeFormat]

class NasIeCategory(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NAS_IE_CATEGORY_UNSPECIFIED: _ClassVar[NasIeCategory]
    NAS_IE_CATEGORY_TYPE_1: _ClassVar[NasIeCategory]
    NAS_IE_CATEGORY_TYPE_2: _ClassVar[NasIeCategory]
    NAS_IE_CATEGORY_TYPE_3: _ClassVar[NasIeCategory]
    NAS_IE_CATEGORY_TYPE_4: _ClassVar[NasIeCategory]
    NAS_IE_CATEGORY_TYPE_6: _ClassVar[NasIeCategory]

class NasIePresence(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NAS_IE_PRESENCE_UNSPECIFIED: _ClassVar[NasIePresence]
    NAS_IE_PRESENCE_MANDATORY: _ClassVar[NasIePresence]
    NAS_IE_PRESENCE_OPTIONAL: _ClassVar[NasIePresence]
    NAS_IE_PRESENCE_CONDITIONAL: _ClassVar[NasIePresence]

class NasWireRole(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NAS_WIRE_ROLE_UNSPECIFIED: _ClassVar[NasWireRole]
    NAS_WIRE_ROLE_HEADER: _ClassVar[NasWireRole]
    NAS_WIRE_ROLE_SPARE_HALF_OCTET: _ClassVar[NasWireRole]
    NAS_WIRE_ROLE_MANDATORY_IE: _ClassVar[NasWireRole]
    NAS_WIRE_ROLE_OPTIONAL_IE: _ClassVar[NasWireRole]

class NasIeRepetition(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NAS_IE_REPETITION_UNSPECIFIED: _ClassVar[NasIeRepetition]
    NAS_IE_REPETITION_NOT_REPEATED: _ClassVar[NasIeRepetition]
    NAS_IE_REPETITION_REPEATED_OPTIONAL: _ClassVar[NasIeRepetition]
    NAS_IE_REPETITION_REPEATED_REQUIRED: _ClassVar[NasIeRepetition]

class NasLengthIndicator(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NAS_LENGTH_INDICATOR_NONE: _ClassVar[NasLengthIndicator]
    NAS_LENGTH_INDICATOR_ONE_OCTET: _ClassVar[NasLengthIndicator]
    NAS_LENGTH_INDICATOR_TWO_OCTETS: _ClassVar[NasLengthIndicator]

class NasDiscriminatorKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NAS_DISCRIMINATOR_KIND_UNSPECIFIED: _ClassVar[NasDiscriminatorKind]
    NAS_DISCRIMINATOR_KIND_PACKET_FILTER_COMPONENT_TYPE: _ClassVar[NasDiscriminatorKind]
    NAS_DISCRIMINATOR_KIND_QOS_FLOW_PARAMETER_ID: _ClassVar[NasDiscriminatorKind]
    NAS_DISCRIMINATOR_KIND_EPS_PARAMETER_ID: _ClassVar[NasDiscriminatorKind]
    NAS_DISCRIMINATOR_KIND_SERVICE_LEVEL_AA_PARAMETER_TYPE: _ClassVar[NasDiscriminatorKind]
    NAS_DISCRIMINATOR_KIND_MULTICAST_MBS_SESSION_ID_TYPE: _ClassVar[NasDiscriminatorKind]
    NAS_DISCRIMINATOR_KIND_ADDITIONAL_PARAMETER_CONTAINER_ID: _ClassVar[NasDiscriminatorKind]
    NAS_DISCRIMINATOR_KIND_NON_3GPP_PDU_SESSION_TYPE: _ClassVar[NasDiscriminatorKind]
    NAS_DISCRIMINATOR_KIND_SERVICE_LEVEL_AA_SERVER_ADDRESS_TYPE: _ClassVar[NasDiscriminatorKind]
    NAS_DISCRIMINATOR_KIND_IPV6_ADDRESS_OR_PREFIX: _ClassVar[NasDiscriminatorKind]

class NasDiscriminatorSourceKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NAS_DISCRIMINATOR_SOURCE_KIND_UNSPECIFIED: _ClassVar[NasDiscriminatorSourceKind]
    NAS_DISCRIMINATOR_SOURCE_KIND_WIRE_TYPE_OCTET: _ClassVar[NasDiscriminatorSourceKind]
    NAS_DISCRIMINATOR_SOURCE_KIND_SIBLING_FIELD: _ClassVar[NasDiscriminatorSourceKind]
    NAS_DISCRIMINATOR_SOURCE_KIND_ANCESTOR_FIELD: _ClassVar[NasDiscriminatorSourceKind]
    NAS_DISCRIMINATOR_SOURCE_KIND_EMBEDDED_IEI: _ClassVar[NasDiscriminatorSourceKind]

class NasMessageDirection(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NAS_MESSAGE_DIRECTION_UNSPECIFIED: _ClassVar[NasMessageDirection]
    NAS_MESSAGE_DIRECTION_MS_TO_NETWORK: _ClassVar[NasMessageDirection]
    NAS_MESSAGE_DIRECTION_NETWORK_TO_MS: _ClassVar[NasMessageDirection]

class NasRuleKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NAS_RULE_KIND_UNSPECIFIED: _ClassVar[NasRuleKind]
    NAS_RULE_KIND_CONDITIONAL: _ClassVar[NasRuleKind]
    NAS_RULE_KIND_ELEMENT_LAYOUT: _ClassVar[NasRuleKind]
    NAS_RULE_KIND_PLACEMENT: _ClassVar[NasRuleKind]
    NAS_RULE_KIND_LENGTH_WIDTH: _ClassVar[NasRuleKind]
    NAS_RULE_KIND_ALTERNATE_IEI: _ClassVar[NasRuleKind]
    NAS_RULE_KIND_COUNT: _ClassVar[NasRuleKind]
    NAS_RULE_KIND_LENGTH_DERIVATION: _ClassVar[NasRuleKind]
    NAS_RULE_KIND_CONSISTENCY: _ClassVar[NasRuleKind]
    NAS_RULE_KIND_DELEGATED_STRUCTURE: _ClassVar[NasRuleKind]

class NasRuleReadiness(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NAS_RULE_READINESS_UNSPECIFIED: _ClassVar[NasRuleReadiness]
    NAS_RULE_READINESS_EXECUTABLE: _ClassVar[NasRuleReadiness]
    NAS_RULE_READINESS_EXECUTABLE_WITH_CONTEXT: _ClassVar[NasRuleReadiness]
    NAS_RULE_READINESS_DELEGATED: _ClassVar[NasRuleReadiness]
    NAS_RULE_READINESS_INCOMPLETE: _ClassVar[NasRuleReadiness]
    NAS_RULE_READINESS_SEMANTIC_ONLY: _ClassVar[NasRuleReadiness]

class NasEnvelopeRole(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NAS_ENVELOPE_ROLE_UNSPECIFIED: _ClassVar[NasEnvelopeRole]
    NAS_ENVELOPE_ROLE_SECURITY_PROTECTED: _ClassVar[NasEnvelopeRole]

class NasEnvelopePayloadBoundary(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NAS_ENVELOPE_PAYLOAD_BOUNDARY_UNSPECIFIED: _ClassVar[NasEnvelopePayloadBoundary]
    NAS_ENVELOPE_PAYLOAD_BOUNDARY_TO_ENVELOPE_END: _ClassVar[NasEnvelopePayloadBoundary]

class NasConditionScope(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NAS_CONDITION_SCOPE_UNSPECIFIED: _ClassVar[NasConditionScope]
    NAS_CONDITION_SCOPE_ENCODE: _ClassVar[NasConditionScope]
    NAS_CONDITION_SCOPE_DECODE: _ClassVar[NasConditionScope]
    NAS_CONDITION_SCOPE_BOTH: _ClassVar[NasConditionScope]

class NasConditionPresenceRelation(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NAS_CONDITION_PRESENCE_RELATION_UNSPECIFIED: _ClassVar[NasConditionPresenceRelation]
    NAS_CONDITION_PRESENCE_RELATION_NECESSARY_ONLY: _ClassVar[NasConditionPresenceRelation]
    NAS_CONDITION_PRESENCE_RELATION_SUFFICIENT_ONLY: _ClassVar[NasConditionPresenceRelation]
    NAS_CONDITION_PRESENCE_RELATION_BICONDITIONAL: _ClassVar[NasConditionPresenceRelation]
    NAS_CONDITION_PRESENCE_RELATION_ADVISORY: _ClassVar[NasConditionPresenceRelation]

class NasConditionOperandKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NAS_CONDITION_OPERAND_KIND_UNSPECIFIED: _ClassVar[NasConditionOperandKind]
    NAS_CONDITION_OPERAND_KIND_CONTEXT_FLAG: _ClassVar[NasConditionOperandKind]
    NAS_CONDITION_OPERAND_KIND_FIELD_VALUE: _ClassVar[NasConditionOperandKind]
    NAS_CONDITION_OPERAND_KIND_FIELD_PRESENCE: _ClassVar[NasConditionOperandKind]
    NAS_CONDITION_OPERAND_KIND_MESSAGE_DIRECTION: _ClassVar[NasConditionOperandKind]
    NAS_CONDITION_OPERAND_KIND_SEQUENCE_PREDECESSOR: _ClassVar[NasConditionOperandKind]
    NAS_CONDITION_OPERAND_KIND_SEQUENCE_SUCCESSOR: _ClassVar[NasConditionOperandKind]

class NasConditionOperator(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NAS_CONDITION_OPERATOR_UNSPECIFIED: _ClassVar[NasConditionOperator]
    NAS_CONDITION_OPERATOR_IS_TRUE: _ClassVar[NasConditionOperator]
    NAS_CONDITION_OPERATOR_IS_FALSE: _ClassVar[NasConditionOperator]
    NAS_CONDITION_OPERATOR_EQUALS: _ClassVar[NasConditionOperator]
    NAS_CONDITION_OPERATOR_NOT_EQUALS: _ClassVar[NasConditionOperator]
    NAS_CONDITION_OPERATOR_IN: _ClassVar[NasConditionOperator]
    NAS_CONDITION_OPERATOR_NOT_IN: _ClassVar[NasConditionOperator]
    NAS_CONDITION_OPERATOR_PRESENT: _ClassVar[NasConditionOperator]
    NAS_CONDITION_OPERATOR_ABSENT: _ClassVar[NasConditionOperator]

class NasLayoutStepKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NAS_LAYOUT_STEP_KIND_UNSPECIFIED: _ClassVar[NasLayoutStepKind]
    NAS_LAYOUT_STEP_KIND_FIXED_OCTETS: _ClassVar[NasLayoutStepKind]
    NAS_LAYOUT_STEP_KIND_FIELD: _ClassVar[NasLayoutStepKind]
    NAS_LAYOUT_STEP_KIND_LENGTH_FIELD: _ClassVar[NasLayoutStepKind]
    NAS_LAYOUT_STEP_KIND_DISCRIMINATOR_OCTET: _ClassVar[NasLayoutStepKind]
    NAS_LAYOUT_STEP_KIND_ONE_OF_VARIANT: _ClassVar[NasLayoutStepKind]
    NAS_LAYOUT_STEP_KIND_REPEATED_ELEMENT: _ClassVar[NasLayoutStepKind]
    NAS_LAYOUT_STEP_KIND_CONDITIONAL_BLOCK: _ClassVar[NasLayoutStepKind]
    NAS_LAYOUT_STEP_KIND_END: _ClassVar[NasLayoutStepKind]
    NAS_LAYOUT_STEP_KIND_DELEGATED_PAYLOAD: _ClassVar[NasLayoutStepKind]

class NasLayoutTermination(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NAS_LAYOUT_TERMINATION_UNSPECIFIED: _ClassVar[NasLayoutTermination]
    NAS_LAYOUT_TERMINATION_CONTAINER_END: _ClassVar[NasLayoutTermination]
    NAS_LAYOUT_TERMINATION_ELEMENT_COUNT: _ClassVar[NasLayoutTermination]
    NAS_LAYOUT_TERMINATION_NEXT_MARKER: _ClassVar[NasLayoutTermination]

class NasPlacementKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NAS_PLACEMENT_KIND_UNSPECIFIED: _ClassVar[NasPlacementKind]
    NAS_PLACEMENT_KIND_TRAILER_AFTER_BLOCK: _ClassVar[NasPlacementKind]
    NAS_PLACEMENT_KIND_ABSOLUTE_OFFSET: _ClassVar[NasPlacementKind]

class NasCountSource(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NAS_COUNT_SOURCE_UNSPECIFIED: _ClassVar[NasCountSource]
    NAS_COUNT_SOURCE_CONSTANT: _ClassVar[NasCountSource]
    NAS_COUNT_SOURCE_ENCODED_ELEMENT_COUNT: _ClassVar[NasCountSource]

class NasLengthMeasure(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NAS_LENGTH_MEASURE_UNSPECIFIED: _ClassVar[NasLengthMeasure]
    NAS_LENGTH_MEASURE_FOLLOWING_OCTETS_IN_ELEMENT: _ClassVar[NasLengthMeasure]
    NAS_LENGTH_MEASURE_NAMED_FIELD_OCTETS: _ClassVar[NasLengthMeasure]
    NAS_LENGTH_MEASURE_CONSTANT_OCTETS: _ClassVar[NasLengthMeasure]

class NasConsistencyKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NAS_CONSISTENCY_KIND_UNSPECIFIED: _ClassVar[NasConsistencyKind]
    NAS_CONSISTENCY_KIND_SEQUENCE_PAIRING: _ClassVar[NasConsistencyKind]
    NAS_CONSISTENCY_KIND_PRESENCE_PAIRING: _ClassVar[NasConsistencyKind]
    NAS_CONSISTENCY_KIND_MUTUAL_EXCLUSION: _ClassVar[NasConsistencyKind]

class NasDelegationBoundary(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NAS_DELEGATION_BOUNDARY_UNSPECIFIED: _ClassVar[NasDelegationBoundary]
    NAS_DELEGATION_BOUNDARY_LENGTH_DELIMITED: _ClassVar[NasDelegationBoundary]
    NAS_DELEGATION_BOUNDARY_ENCLOSING_REMAINING: _ClassVar[NasDelegationBoundary]
    NAS_DELEGATION_BOUNDARY_FIXED_OCTETS: _ClassVar[NasDelegationBoundary]
    NAS_DELEGATION_BOUNDARY_VARIANT_OCTETS: _ClassVar[NasDelegationBoundary]

class NasSpecConflictTreatment(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NAS_SPEC_CONFLICT_TREATMENT_UNSPECIFIED: _ClassVar[NasSpecConflictTreatment]
    NAS_SPEC_CONFLICT_TREATMENT_ENFORCE: _ClassVar[NasSpecConflictTreatment]
    NAS_SPEC_CONFLICT_TREATMENT_DO_NOT_ENFORCE_PENDING_REVIEW: _ClassVar[NasSpecConflictTreatment]
    NAS_SPEC_CONFLICT_TREATMENT_SCHEMA_FOLLOWS_TABLE: _ClassVar[NasSpecConflictTreatment]
NAS_IE_FORMAT_UNSPECIFIED: NasIeFormat
NAS_IE_FORMAT_V: NasIeFormat
NAS_IE_FORMAT_T: NasIeFormat
NAS_IE_FORMAT_TV: NasIeFormat
NAS_IE_FORMAT_LV: NasIeFormat
NAS_IE_FORMAT_TLV: NasIeFormat
NAS_IE_FORMAT_LV_E: NasIeFormat
NAS_IE_FORMAT_TLV_E: NasIeFormat
NAS_IE_CATEGORY_UNSPECIFIED: NasIeCategory
NAS_IE_CATEGORY_TYPE_1: NasIeCategory
NAS_IE_CATEGORY_TYPE_2: NasIeCategory
NAS_IE_CATEGORY_TYPE_3: NasIeCategory
NAS_IE_CATEGORY_TYPE_4: NasIeCategory
NAS_IE_CATEGORY_TYPE_6: NasIeCategory
NAS_IE_PRESENCE_UNSPECIFIED: NasIePresence
NAS_IE_PRESENCE_MANDATORY: NasIePresence
NAS_IE_PRESENCE_OPTIONAL: NasIePresence
NAS_IE_PRESENCE_CONDITIONAL: NasIePresence
NAS_WIRE_ROLE_UNSPECIFIED: NasWireRole
NAS_WIRE_ROLE_HEADER: NasWireRole
NAS_WIRE_ROLE_SPARE_HALF_OCTET: NasWireRole
NAS_WIRE_ROLE_MANDATORY_IE: NasWireRole
NAS_WIRE_ROLE_OPTIONAL_IE: NasWireRole
NAS_IE_REPETITION_UNSPECIFIED: NasIeRepetition
NAS_IE_REPETITION_NOT_REPEATED: NasIeRepetition
NAS_IE_REPETITION_REPEATED_OPTIONAL: NasIeRepetition
NAS_IE_REPETITION_REPEATED_REQUIRED: NasIeRepetition
NAS_LENGTH_INDICATOR_NONE: NasLengthIndicator
NAS_LENGTH_INDICATOR_ONE_OCTET: NasLengthIndicator
NAS_LENGTH_INDICATOR_TWO_OCTETS: NasLengthIndicator
NAS_DISCRIMINATOR_KIND_UNSPECIFIED: NasDiscriminatorKind
NAS_DISCRIMINATOR_KIND_PACKET_FILTER_COMPONENT_TYPE: NasDiscriminatorKind
NAS_DISCRIMINATOR_KIND_QOS_FLOW_PARAMETER_ID: NasDiscriminatorKind
NAS_DISCRIMINATOR_KIND_EPS_PARAMETER_ID: NasDiscriminatorKind
NAS_DISCRIMINATOR_KIND_SERVICE_LEVEL_AA_PARAMETER_TYPE: NasDiscriminatorKind
NAS_DISCRIMINATOR_KIND_MULTICAST_MBS_SESSION_ID_TYPE: NasDiscriminatorKind
NAS_DISCRIMINATOR_KIND_ADDITIONAL_PARAMETER_CONTAINER_ID: NasDiscriminatorKind
NAS_DISCRIMINATOR_KIND_NON_3GPP_PDU_SESSION_TYPE: NasDiscriminatorKind
NAS_DISCRIMINATOR_KIND_SERVICE_LEVEL_AA_SERVER_ADDRESS_TYPE: NasDiscriminatorKind
NAS_DISCRIMINATOR_KIND_IPV6_ADDRESS_OR_PREFIX: NasDiscriminatorKind
NAS_DISCRIMINATOR_SOURCE_KIND_UNSPECIFIED: NasDiscriminatorSourceKind
NAS_DISCRIMINATOR_SOURCE_KIND_WIRE_TYPE_OCTET: NasDiscriminatorSourceKind
NAS_DISCRIMINATOR_SOURCE_KIND_SIBLING_FIELD: NasDiscriminatorSourceKind
NAS_DISCRIMINATOR_SOURCE_KIND_ANCESTOR_FIELD: NasDiscriminatorSourceKind
NAS_DISCRIMINATOR_SOURCE_KIND_EMBEDDED_IEI: NasDiscriminatorSourceKind
NAS_MESSAGE_DIRECTION_UNSPECIFIED: NasMessageDirection
NAS_MESSAGE_DIRECTION_MS_TO_NETWORK: NasMessageDirection
NAS_MESSAGE_DIRECTION_NETWORK_TO_MS: NasMessageDirection
NAS_RULE_KIND_UNSPECIFIED: NasRuleKind
NAS_RULE_KIND_CONDITIONAL: NasRuleKind
NAS_RULE_KIND_ELEMENT_LAYOUT: NasRuleKind
NAS_RULE_KIND_PLACEMENT: NasRuleKind
NAS_RULE_KIND_LENGTH_WIDTH: NasRuleKind
NAS_RULE_KIND_ALTERNATE_IEI: NasRuleKind
NAS_RULE_KIND_COUNT: NasRuleKind
NAS_RULE_KIND_LENGTH_DERIVATION: NasRuleKind
NAS_RULE_KIND_CONSISTENCY: NasRuleKind
NAS_RULE_KIND_DELEGATED_STRUCTURE: NasRuleKind
NAS_RULE_READINESS_UNSPECIFIED: NasRuleReadiness
NAS_RULE_READINESS_EXECUTABLE: NasRuleReadiness
NAS_RULE_READINESS_EXECUTABLE_WITH_CONTEXT: NasRuleReadiness
NAS_RULE_READINESS_DELEGATED: NasRuleReadiness
NAS_RULE_READINESS_INCOMPLETE: NasRuleReadiness
NAS_RULE_READINESS_SEMANTIC_ONLY: NasRuleReadiness
NAS_ENVELOPE_ROLE_UNSPECIFIED: NasEnvelopeRole
NAS_ENVELOPE_ROLE_SECURITY_PROTECTED: NasEnvelopeRole
NAS_ENVELOPE_PAYLOAD_BOUNDARY_UNSPECIFIED: NasEnvelopePayloadBoundary
NAS_ENVELOPE_PAYLOAD_BOUNDARY_TO_ENVELOPE_END: NasEnvelopePayloadBoundary
NAS_CONDITION_SCOPE_UNSPECIFIED: NasConditionScope
NAS_CONDITION_SCOPE_ENCODE: NasConditionScope
NAS_CONDITION_SCOPE_DECODE: NasConditionScope
NAS_CONDITION_SCOPE_BOTH: NasConditionScope
NAS_CONDITION_PRESENCE_RELATION_UNSPECIFIED: NasConditionPresenceRelation
NAS_CONDITION_PRESENCE_RELATION_NECESSARY_ONLY: NasConditionPresenceRelation
NAS_CONDITION_PRESENCE_RELATION_SUFFICIENT_ONLY: NasConditionPresenceRelation
NAS_CONDITION_PRESENCE_RELATION_BICONDITIONAL: NasConditionPresenceRelation
NAS_CONDITION_PRESENCE_RELATION_ADVISORY: NasConditionPresenceRelation
NAS_CONDITION_OPERAND_KIND_UNSPECIFIED: NasConditionOperandKind
NAS_CONDITION_OPERAND_KIND_CONTEXT_FLAG: NasConditionOperandKind
NAS_CONDITION_OPERAND_KIND_FIELD_VALUE: NasConditionOperandKind
NAS_CONDITION_OPERAND_KIND_FIELD_PRESENCE: NasConditionOperandKind
NAS_CONDITION_OPERAND_KIND_MESSAGE_DIRECTION: NasConditionOperandKind
NAS_CONDITION_OPERAND_KIND_SEQUENCE_PREDECESSOR: NasConditionOperandKind
NAS_CONDITION_OPERAND_KIND_SEQUENCE_SUCCESSOR: NasConditionOperandKind
NAS_CONDITION_OPERATOR_UNSPECIFIED: NasConditionOperator
NAS_CONDITION_OPERATOR_IS_TRUE: NasConditionOperator
NAS_CONDITION_OPERATOR_IS_FALSE: NasConditionOperator
NAS_CONDITION_OPERATOR_EQUALS: NasConditionOperator
NAS_CONDITION_OPERATOR_NOT_EQUALS: NasConditionOperator
NAS_CONDITION_OPERATOR_IN: NasConditionOperator
NAS_CONDITION_OPERATOR_NOT_IN: NasConditionOperator
NAS_CONDITION_OPERATOR_PRESENT: NasConditionOperator
NAS_CONDITION_OPERATOR_ABSENT: NasConditionOperator
NAS_LAYOUT_STEP_KIND_UNSPECIFIED: NasLayoutStepKind
NAS_LAYOUT_STEP_KIND_FIXED_OCTETS: NasLayoutStepKind
NAS_LAYOUT_STEP_KIND_FIELD: NasLayoutStepKind
NAS_LAYOUT_STEP_KIND_LENGTH_FIELD: NasLayoutStepKind
NAS_LAYOUT_STEP_KIND_DISCRIMINATOR_OCTET: NasLayoutStepKind
NAS_LAYOUT_STEP_KIND_ONE_OF_VARIANT: NasLayoutStepKind
NAS_LAYOUT_STEP_KIND_REPEATED_ELEMENT: NasLayoutStepKind
NAS_LAYOUT_STEP_KIND_CONDITIONAL_BLOCK: NasLayoutStepKind
NAS_LAYOUT_STEP_KIND_END: NasLayoutStepKind
NAS_LAYOUT_STEP_KIND_DELEGATED_PAYLOAD: NasLayoutStepKind
NAS_LAYOUT_TERMINATION_UNSPECIFIED: NasLayoutTermination
NAS_LAYOUT_TERMINATION_CONTAINER_END: NasLayoutTermination
NAS_LAYOUT_TERMINATION_ELEMENT_COUNT: NasLayoutTermination
NAS_LAYOUT_TERMINATION_NEXT_MARKER: NasLayoutTermination
NAS_PLACEMENT_KIND_UNSPECIFIED: NasPlacementKind
NAS_PLACEMENT_KIND_TRAILER_AFTER_BLOCK: NasPlacementKind
NAS_PLACEMENT_KIND_ABSOLUTE_OFFSET: NasPlacementKind
NAS_COUNT_SOURCE_UNSPECIFIED: NasCountSource
NAS_COUNT_SOURCE_CONSTANT: NasCountSource
NAS_COUNT_SOURCE_ENCODED_ELEMENT_COUNT: NasCountSource
NAS_LENGTH_MEASURE_UNSPECIFIED: NasLengthMeasure
NAS_LENGTH_MEASURE_FOLLOWING_OCTETS_IN_ELEMENT: NasLengthMeasure
NAS_LENGTH_MEASURE_NAMED_FIELD_OCTETS: NasLengthMeasure
NAS_LENGTH_MEASURE_CONSTANT_OCTETS: NasLengthMeasure
NAS_CONSISTENCY_KIND_UNSPECIFIED: NasConsistencyKind
NAS_CONSISTENCY_KIND_SEQUENCE_PAIRING: NasConsistencyKind
NAS_CONSISTENCY_KIND_PRESENCE_PAIRING: NasConsistencyKind
NAS_CONSISTENCY_KIND_MUTUAL_EXCLUSION: NasConsistencyKind
NAS_DELEGATION_BOUNDARY_UNSPECIFIED: NasDelegationBoundary
NAS_DELEGATION_BOUNDARY_LENGTH_DELIMITED: NasDelegationBoundary
NAS_DELEGATION_BOUNDARY_ENCLOSING_REMAINING: NasDelegationBoundary
NAS_DELEGATION_BOUNDARY_FIXED_OCTETS: NasDelegationBoundary
NAS_DELEGATION_BOUNDARY_VARIANT_OCTETS: NasDelegationBoundary
NAS_SPEC_CONFLICT_TREATMENT_UNSPECIFIED: NasSpecConflictTreatment
NAS_SPEC_CONFLICT_TREATMENT_ENFORCE: NasSpecConflictTreatment
NAS_SPEC_CONFLICT_TREATMENT_DO_NOT_ENFORCE_PENDING_REVIEW: NasSpecConflictTreatment
NAS_SPEC_CONFLICT_TREATMENT_SCHEMA_FOLLOWS_TABLE: NasSpecConflictTreatment
NAS_FILE_FIELD_NUMBER: int
nas_file: _descriptor.FieldDescriptor
NAS_IE_FIELD_NUMBER: int
nas_ie: _descriptor.FieldDescriptor
NAS_MESSAGE_FIELD_NUMBER: int
nas_message: _descriptor.FieldDescriptor
NAS_WIRE_FIELD_NUMBER: int
nas_wire: _descriptor.FieldDescriptor
NAS_ENVELOPE_FIELD_NUMBER: int
nas_envelope: _descriptor.FieldDescriptor
NAS_FIELD_NUMBER: int
nas: _descriptor.FieldDescriptor

class NasAlternateIei(_message.Message):
    __slots__ = ("iei", "iei_width_bits", "condition_rule_id", "spec_ref")
    IEI_FIELD_NUMBER: _ClassVar[int]
    IEI_WIDTH_BITS_FIELD_NUMBER: _ClassVar[int]
    CONDITION_RULE_ID_FIELD_NUMBER: _ClassVar[int]
    SPEC_REF_FIELD_NUMBER: _ClassVar[int]
    iei: int
    iei_width_bits: int
    condition_rule_id: str
    spec_ref: str
    def __init__(self, iei: _Optional[int] = ..., iei_width_bits: _Optional[int] = ..., condition_rule_id: _Optional[str] = ..., spec_ref: _Optional[str] = ...) -> None: ...

class NasLengthWidthCase(_message.Message):
    __slots__ = ("discriminator_field", "when_value", "width", "direction")
    DISCRIMINATOR_FIELD_FIELD_NUMBER: _ClassVar[int]
    WHEN_VALUE_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    DIRECTION_FIELD_NUMBER: _ClassVar[int]
    discriminator_field: str
    when_value: int
    width: NasLengthIndicator
    direction: NasMessageDirection
    def __init__(self, discriminator_field: _Optional[str] = ..., when_value: _Optional[int] = ..., width: _Optional[_Union[NasLengthIndicator, str]] = ..., direction: _Optional[_Union[NasMessageDirection, str]] = ...) -> None: ...

class NasLengthWidthRule(_message.Message):
    __slots__ = ("default_width", "cases")
    DEFAULT_WIDTH_FIELD_NUMBER: _ClassVar[int]
    CASES_FIELD_NUMBER: _ClassVar[int]
    default_width: NasLengthIndicator
    cases: _containers.RepeatedCompositeFieldContainer[NasLengthWidthCase]
    def __init__(self, default_width: _Optional[_Union[NasLengthIndicator, str]] = ..., cases: _Optional[_Iterable[_Union[NasLengthWidthCase, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class NasAlternateIeiRule(_message.Message):
    __slots__ = ("primary_iei", "alternate_iei", "iei_width_bits", "message_type_code", "message_name")
    PRIMARY_IEI_FIELD_NUMBER: _ClassVar[int]
    ALTERNATE_IEI_FIELD_NUMBER: _ClassVar[int]
    IEI_WIDTH_BITS_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_CODE_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    primary_iei: int
    alternate_iei: int
    iei_width_bits: int
    message_type_code: int
    message_name: str
    def __init__(self, primary_iei: _Optional[int] = ..., alternate_iei: _Optional[int] = ..., iei_width_bits: _Optional[int] = ..., message_type_code: _Optional[int] = ..., message_name: _Optional[str] = ...) -> None: ...

class NasFieldReference(_message.Message):
    __slots__ = ("message", "field")
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    FIELD_FIELD_NUMBER: _ClassVar[int]
    message: str
    field: str
    def __init__(self, message: _Optional[str] = ..., field: _Optional[str] = ...) -> None: ...

class NasConditionOperand(_message.Message):
    __slots__ = ("kind", "operator", "context_key", "field", "integer_values", "enum_values", "directions")
    KIND_FIELD_NUMBER: _ClassVar[int]
    OPERATOR_FIELD_NUMBER: _ClassVar[int]
    CONTEXT_KEY_FIELD_NUMBER: _ClassVar[int]
    FIELD_FIELD_NUMBER: _ClassVar[int]
    INTEGER_VALUES_FIELD_NUMBER: _ClassVar[int]
    ENUM_VALUES_FIELD_NUMBER: _ClassVar[int]
    DIRECTIONS_FIELD_NUMBER: _ClassVar[int]
    kind: NasConditionOperandKind
    operator: NasConditionOperator
    context_key: str
    field: NasFieldReference
    integer_values: _containers.RepeatedScalarFieldContainer[int]
    enum_values: _containers.RepeatedScalarFieldContainer[str]
    directions: _containers.RepeatedScalarFieldContainer[NasMessageDirection]
    def __init__(self, kind: _Optional[_Union[NasConditionOperandKind, str]] = ..., operator: _Optional[_Union[NasConditionOperator, str]] = ..., context_key: _Optional[str] = ..., field: _Optional[_Union[NasFieldReference, _Mapping[_Any, _Any]]] = ..., integer_values: _Optional[_Iterable[int]] = ..., enum_values: _Optional[_Iterable[str]] = ..., directions: _Optional[_Iterable[_Union[NasMessageDirection, str]]] = ...) -> None: ...

class NasConditionExpression(_message.Message):
    __slots__ = ("operand", "all_of", "any_of")
    OPERAND_FIELD_NUMBER: _ClassVar[int]
    ALL_OF_FIELD_NUMBER: _ClassVar[int]
    ANY_OF_FIELD_NUMBER: _ClassVar[int]
    NOT_FIELD_NUMBER: _ClassVar[int]
    operand: NasConditionOperand
    all_of: NasConditionAllOf
    any_of: NasConditionAnyOf
    def __init__(self, operand: _Optional[_Union[NasConditionOperand, _Mapping[_Any, _Any]]] = ..., all_of: _Optional[_Union[NasConditionAllOf, _Mapping[_Any, _Any]]] = ..., any_of: _Optional[_Union[NasConditionAnyOf, _Mapping[_Any, _Any]]] = ..., **kwargs) -> None: ...

class NasConditionAllOf(_message.Message):
    __slots__ = ("operands",)
    OPERANDS_FIELD_NUMBER: _ClassVar[int]
    operands: _containers.RepeatedCompositeFieldContainer[NasConditionExpression]
    def __init__(self, operands: _Optional[_Iterable[_Union[NasConditionExpression, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class NasConditionAnyOf(_message.Message):
    __slots__ = ("operands",)
    OPERANDS_FIELD_NUMBER: _ClassVar[int]
    operands: _containers.RepeatedCompositeFieldContainer[NasConditionExpression]
    def __init__(self, operands: _Optional[_Iterable[_Union[NasConditionExpression, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class NasConditionBinding(_message.Message):
    __slots__ = ("field", "expression", "scope", "note", "presence_relation")
    FIELD_FIELD_NUMBER: _ClassVar[int]
    EXPRESSION_FIELD_NUMBER: _ClassVar[int]
    SCOPE_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    PRESENCE_RELATION_FIELD_NUMBER: _ClassVar[int]
    field: NasFieldReference
    expression: NasConditionExpression
    scope: NasConditionScope
    note: str
    presence_relation: NasConditionPresenceRelation
    def __init__(self, field: _Optional[_Union[NasFieldReference, _Mapping[_Any, _Any]]] = ..., expression: _Optional[_Union[NasConditionExpression, _Mapping[_Any, _Any]]] = ..., scope: _Optional[_Union[NasConditionScope, str]] = ..., note: _Optional[str] = ..., presence_relation: _Optional[_Union[NasConditionPresenceRelation, str]] = ...) -> None: ...

class NasEnvelopeSelectorTerm(_message.Message):
    __slots__ = ("field", "integer_values", "enum_values")
    FIELD_FIELD_NUMBER: _ClassVar[int]
    INTEGER_VALUES_FIELD_NUMBER: _ClassVar[int]
    ENUM_VALUES_FIELD_NUMBER: _ClassVar[int]
    field: NasFieldReference
    integer_values: _containers.RepeatedScalarFieldContainer[int]
    enum_values: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, field: _Optional[_Union[NasFieldReference, _Mapping[_Any, _Any]]] = ..., integer_values: _Optional[_Iterable[int]] = ..., enum_values: _Optional[_Iterable[str]] = ...) -> None: ...

class NasEnvelopeMetadata(_message.Message):
    __slots__ = ("role", "selector", "opaque_payload", "opaque_payload_boundary", "opaque_payload_min_octets", "opaque_payload_max_octets", "notes")
    ROLE_FIELD_NUMBER: _ClassVar[int]
    SELECTOR_FIELD_NUMBER: _ClassVar[int]
    OPAQUE_PAYLOAD_FIELD_NUMBER: _ClassVar[int]
    OPAQUE_PAYLOAD_BOUNDARY_FIELD_NUMBER: _ClassVar[int]
    OPAQUE_PAYLOAD_MIN_OCTETS_FIELD_NUMBER: _ClassVar[int]
    OPAQUE_PAYLOAD_MAX_OCTETS_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    role: NasEnvelopeRole
    selector: _containers.RepeatedCompositeFieldContainer[NasEnvelopeSelectorTerm]
    opaque_payload: NasFieldReference
    opaque_payload_boundary: NasEnvelopePayloadBoundary
    opaque_payload_min_octets: int
    opaque_payload_max_octets: int
    notes: str
    def __init__(self, role: _Optional[_Union[NasEnvelopeRole, str]] = ..., selector: _Optional[_Iterable[_Union[NasEnvelopeSelectorTerm, _Mapping[_Any, _Any]]]] = ..., opaque_payload: _Optional[_Union[NasFieldReference, _Mapping[_Any, _Any]]] = ..., opaque_payload_boundary: _Optional[_Union[NasEnvelopePayloadBoundary, str]] = ..., opaque_payload_min_octets: _Optional[int] = ..., opaque_payload_max_octets: _Optional[int] = ..., notes: _Optional[str] = ...) -> None: ...

class NasConditionRule(_message.Message):
    __slots__ = ("bindings", "context_description")
    BINDINGS_FIELD_NUMBER: _ClassVar[int]
    CONTEXT_DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    bindings: _containers.RepeatedCompositeFieldContainer[NasConditionBinding]
    context_description: str
    def __init__(self, bindings: _Optional[_Iterable[_Union[NasConditionBinding, _Mapping[_Any, _Any]]]] = ..., context_description: _Optional[str] = ...) -> None: ...

class NasLayoutStep(_message.Message):
    __slots__ = ("id", "kind", "field", "octets", "length_width", "length_derivation_rule_id", "element_layout_rule_id", "count_rule_id", "condition_rule_id", "steps", "termination", "terminator_values", "terminator_width_octets", "length_from_field", "shares_discriminator_octet", "delegation_rule_id", "notes")
    ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    FIELD_FIELD_NUMBER: _ClassVar[int]
    OCTETS_FIELD_NUMBER: _ClassVar[int]
    LENGTH_WIDTH_FIELD_NUMBER: _ClassVar[int]
    LENGTH_DERIVATION_RULE_ID_FIELD_NUMBER: _ClassVar[int]
    ELEMENT_LAYOUT_RULE_ID_FIELD_NUMBER: _ClassVar[int]
    COUNT_RULE_ID_FIELD_NUMBER: _ClassVar[int]
    CONDITION_RULE_ID_FIELD_NUMBER: _ClassVar[int]
    STEPS_FIELD_NUMBER: _ClassVar[int]
    TERMINATION_FIELD_NUMBER: _ClassVar[int]
    TERMINATOR_VALUES_FIELD_NUMBER: _ClassVar[int]
    TERMINATOR_WIDTH_OCTETS_FIELD_NUMBER: _ClassVar[int]
    LENGTH_FROM_FIELD_FIELD_NUMBER: _ClassVar[int]
    SHARES_DISCRIMINATOR_OCTET_FIELD_NUMBER: _ClassVar[int]
    DELEGATION_RULE_ID_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    id: str
    kind: NasLayoutStepKind
    field: str
    octets: int
    length_width: NasLengthIndicator
    length_derivation_rule_id: str
    element_layout_rule_id: str
    count_rule_id: str
    condition_rule_id: str
    steps: _containers.RepeatedCompositeFieldContainer[NasLayoutStep]
    termination: NasLayoutTermination
    terminator_values: _containers.RepeatedScalarFieldContainer[int]
    terminator_width_octets: int
    length_from_field: str
    shares_discriminator_octet: bool
    delegation_rule_id: str
    notes: str
    def __init__(self, id: _Optional[str] = ..., kind: _Optional[_Union[NasLayoutStepKind, str]] = ..., field: _Optional[str] = ..., octets: _Optional[int] = ..., length_width: _Optional[_Union[NasLengthIndicator, str]] = ..., length_derivation_rule_id: _Optional[str] = ..., element_layout_rule_id: _Optional[str] = ..., count_rule_id: _Optional[str] = ..., condition_rule_id: _Optional[str] = ..., steps: _Optional[_Iterable[_Union[NasLayoutStep, _Mapping[_Any, _Any]]]] = ..., termination: _Optional[_Union[NasLayoutTermination, str]] = ..., terminator_values: _Optional[_Iterable[int]] = ..., terminator_width_octets: _Optional[int] = ..., length_from_field: _Optional[str] = ..., shares_discriminator_octet: _Optional[bool] = ..., delegation_rule_id: _Optional[str] = ..., notes: _Optional[str] = ...) -> None: ...

class NasElementLayoutRule(_message.Message):
    __slots__ = ("element_message", "steps")
    ELEMENT_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    STEPS_FIELD_NUMBER: _ClassVar[int]
    element_message: str
    steps: _containers.RepeatedCompositeFieldContainer[NasLayoutStep]
    def __init__(self, element_message: _Optional[str] = ..., steps: _Optional[_Iterable[_Union[NasLayoutStep, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class NasPlacementSegment(_message.Message):
    __slots__ = ("segment", "fields", "shares_octet_with_previous", "notes")
    SEGMENT_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    SHARES_OCTET_WITH_PREVIOUS_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    segment: int
    fields: _containers.RepeatedCompositeFieldContainer[NasFieldReference]
    shares_octet_with_previous: bool
    notes: str
    def __init__(self, segment: _Optional[int] = ..., fields: _Optional[_Iterable[_Union[NasFieldReference, _Mapping[_Any, _Any]]]] = ..., shares_octet_with_previous: _Optional[bool] = ..., notes: _Optional[str] = ...) -> None: ...

class NasPlacementRule(_message.Message):
    __slots__ = ("kind", "after_block", "segments")
    KIND_FIELD_NUMBER: _ClassVar[int]
    AFTER_BLOCK_FIELD_NUMBER: _ClassVar[int]
    SEGMENTS_FIELD_NUMBER: _ClassVar[int]
    kind: NasPlacementKind
    after_block: str
    segments: _containers.RepeatedCompositeFieldContainer[NasPlacementSegment]
    def __init__(self, kind: _Optional[_Union[NasPlacementKind, str]] = ..., after_block: _Optional[str] = ..., segments: _Optional[_Iterable[_Union[NasPlacementSegment, _Mapping[_Any, _Any]]]] = ...) -> None: ...

class NasCountCase(_message.Message):
    __slots__ = ("when_value", "when_enum_value", "source", "constant", "list_field")
    WHEN_VALUE_FIELD_NUMBER: _ClassVar[int]
    WHEN_ENUM_VALUE_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    CONSTANT_FIELD_NUMBER: _ClassVar[int]
    LIST_FIELD_FIELD_NUMBER: _ClassVar[int]
    when_value: _containers.RepeatedScalarFieldContainer[int]
    when_enum_value: _containers.RepeatedScalarFieldContainer[str]
    source: NasCountSource
    constant: int
    list_field: NasFieldReference
    def __init__(self, when_value: _Optional[_Iterable[int]] = ..., when_enum_value: _Optional[_Iterable[str]] = ..., source: _Optional[_Union[NasCountSource, str]] = ..., constant: _Optional[int] = ..., list_field: _Optional[_Union[NasFieldReference, _Mapping[_Any, _Any]]] = ...) -> None: ...

class NasCountRule(_message.Message):
    __slots__ = ("count_field", "list_field", "default_source", "default_constant", "discriminator_field", "cases", "min_count", "max_count")
    COUNT_FIELD_FIELD_NUMBER: _ClassVar[int]
    LIST_FIELD_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_SOURCE_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_CONSTANT_FIELD_NUMBER: _ClassVar[int]
    DISCRIMINATOR_FIELD_FIELD_NUMBER: _ClassVar[int]
    CASES_FIELD_NUMBER: _ClassVar[int]
    MIN_COUNT_FIELD_NUMBER: _ClassVar[int]
    MAX_COUNT_FIELD_NUMBER: _ClassVar[int]
    count_field: NasFieldReference
    list_field: NasFieldReference
    default_source: NasCountSource
    default_constant: int
    discriminator_field: NasFieldReference
    cases: _containers.RepeatedCompositeFieldContainer[NasCountCase]
    min_count: int
    max_count: int
    def __init__(self, count_field: _Optional[_Union[NasFieldReference, _Mapping[_Any, _Any]]] = ..., list_field: _Optional[_Union[NasFieldReference, _Mapping[_Any, _Any]]] = ..., default_source: _Optional[_Union[NasCountSource, str]] = ..., default_constant: _Optional[int] = ..., discriminator_field: _Optional[_Union[NasFieldReference, _Mapping[_Any, _Any]]] = ..., cases: _Optional[_Iterable[_Union[NasCountCase, _Mapping[_Any, _Any]]]] = ..., min_count: _Optional[int] = ..., max_count: _Optional[int] = ...) -> None: ...

class NasLengthDerivationCase(_message.Message):
    __slots__ = ("discriminator_field", "when_value", "when_enum_value", "measure", "constant_octets")
    DISCRIMINATOR_FIELD_FIELD_NUMBER: _ClassVar[int]
    WHEN_VALUE_FIELD_NUMBER: _ClassVar[int]
    WHEN_ENUM_VALUE_FIELD_NUMBER: _ClassVar[int]
    MEASURE_FIELD_NUMBER: _ClassVar[int]
    CONSTANT_OCTETS_FIELD_NUMBER: _ClassVar[int]
    discriminator_field: str
    when_value: _containers.RepeatedScalarFieldContainer[int]
    when_enum_value: _containers.RepeatedScalarFieldContainer[str]
    measure: NasLengthMeasure
    constant_octets: int
    def __init__(self, discriminator_field: _Optional[str] = ..., when_value: _Optional[_Iterable[int]] = ..., when_enum_value: _Optional[_Iterable[str]] = ..., measure: _Optional[_Union[NasLengthMeasure, str]] = ..., constant_octets: _Optional[int] = ...) -> None: ...

class NasLengthDerivationRule(_message.Message):
    __slots__ = ("length_field", "default_measure", "measured_field", "discriminator_field", "cases", "length_width_rule_id", "includes_length_field_itself")
    LENGTH_FIELD_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_MEASURE_FIELD_NUMBER: _ClassVar[int]
    MEASURED_FIELD_FIELD_NUMBER: _ClassVar[int]
    DISCRIMINATOR_FIELD_FIELD_NUMBER: _ClassVar[int]
    CASES_FIELD_NUMBER: _ClassVar[int]
    LENGTH_WIDTH_RULE_ID_FIELD_NUMBER: _ClassVar[int]
    INCLUDES_LENGTH_FIELD_ITSELF_FIELD_NUMBER: _ClassVar[int]
    length_field: NasFieldReference
    default_measure: NasLengthMeasure
    measured_field: NasFieldReference
    discriminator_field: NasFieldReference
    cases: _containers.RepeatedCompositeFieldContainer[NasLengthDerivationCase]
    length_width_rule_id: str
    includes_length_field_itself: bool
    def __init__(self, length_field: _Optional[_Union[NasFieldReference, _Mapping[_Any, _Any]]] = ..., default_measure: _Optional[_Union[NasLengthMeasure, str]] = ..., measured_field: _Optional[_Union[NasFieldReference, _Mapping[_Any, _Any]]] = ..., discriminator_field: _Optional[_Union[NasFieldReference, _Mapping[_Any, _Any]]] = ..., cases: _Optional[_Iterable[_Union[NasLengthDerivationCase, _Mapping[_Any, _Any]]]] = ..., length_width_rule_id: _Optional[str] = ..., includes_length_field_itself: _Optional[bool] = ...) -> None: ...

class NasSequencePairing(_message.Message):
    __slots__ = ("list_field", "discriminator_field", "first_values", "second_values", "one_to_one", "adjacent")
    LIST_FIELD_FIELD_NUMBER: _ClassVar[int]
    DISCRIMINATOR_FIELD_FIELD_NUMBER: _ClassVar[int]
    FIRST_VALUES_FIELD_NUMBER: _ClassVar[int]
    SECOND_VALUES_FIELD_NUMBER: _ClassVar[int]
    ONE_TO_ONE_FIELD_NUMBER: _ClassVar[int]
    ADJACENT_FIELD_NUMBER: _ClassVar[int]
    list_field: NasFieldReference
    discriminator_field: str
    first_values: _containers.RepeatedScalarFieldContainer[int]
    second_values: _containers.RepeatedScalarFieldContainer[int]
    one_to_one: bool
    adjacent: bool
    def __init__(self, list_field: _Optional[_Union[NasFieldReference, _Mapping[_Any, _Any]]] = ..., discriminator_field: _Optional[str] = ..., first_values: _Optional[_Iterable[int]] = ..., second_values: _Optional[_Iterable[int]] = ..., one_to_one: _Optional[bool] = ..., adjacent: _Optional[bool] = ...) -> None: ...

class NasConsistencyRule(_message.Message):
    __slots__ = ("kind", "fields", "sequence_pairing", "note")
    KIND_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    SEQUENCE_PAIRING_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    kind: NasConsistencyKind
    fields: _containers.RepeatedCompositeFieldContainer[NasFieldReference]
    sequence_pairing: NasSequencePairing
    note: str
    def __init__(self, kind: _Optional[_Union[NasConsistencyKind, str]] = ..., fields: _Optional[_Iterable[_Union[NasFieldReference, _Mapping[_Any, _Any]]]] = ..., sequence_pairing: _Optional[_Union[NasSequencePairing, _Mapping[_Any, _Any]]] = ..., note: _Optional[str] = ...) -> None: ...

class NasDelegatedRule(_message.Message):
    __slots__ = ("specification", "clause", "table", "boundary", "fixed_octets", "variant_octets", "value_domain_delegated", "boundary_known", "boundary_spec_ref", "note")
    SPECIFICATION_FIELD_NUMBER: _ClassVar[int]
    CLAUSE_FIELD_NUMBER: _ClassVar[int]
    TABLE_FIELD_NUMBER: _ClassVar[int]
    BOUNDARY_FIELD_NUMBER: _ClassVar[int]
    FIXED_OCTETS_FIELD_NUMBER: _ClassVar[int]
    VARIANT_OCTETS_FIELD_NUMBER: _ClassVar[int]
    VALUE_DOMAIN_DELEGATED_FIELD_NUMBER: _ClassVar[int]
    BOUNDARY_KNOWN_FIELD_NUMBER: _ClassVar[int]
    BOUNDARY_SPEC_REF_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    specification: str
    clause: str
    table: str
    boundary: NasDelegationBoundary
    fixed_octets: int
    variant_octets: _containers.RepeatedScalarFieldContainer[int]
    value_domain_delegated: bool
    boundary_known: bool
    boundary_spec_ref: str
    note: str
    def __init__(self, specification: _Optional[str] = ..., clause: _Optional[str] = ..., table: _Optional[str] = ..., boundary: _Optional[_Union[NasDelegationBoundary, str]] = ..., fixed_octets: _Optional[int] = ..., variant_octets: _Optional[_Iterable[int]] = ..., value_domain_delegated: _Optional[bool] = ..., boundary_known: _Optional[bool] = ..., boundary_spec_ref: _Optional[str] = ..., note: _Optional[str] = ...) -> None: ...

class NasRuleDefinition(_message.Message):
    __slots__ = ("id", "kind", "spec_ref", "summary", "length_width", "alternate_iei", "condition", "element_layout", "placement", "count", "length_derivation", "consistency", "delegated", "readiness", "readiness_note")
    ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    SPEC_REF_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    LENGTH_WIDTH_FIELD_NUMBER: _ClassVar[int]
    ALTERNATE_IEI_FIELD_NUMBER: _ClassVar[int]
    CONDITION_FIELD_NUMBER: _ClassVar[int]
    ELEMENT_LAYOUT_FIELD_NUMBER: _ClassVar[int]
    PLACEMENT_FIELD_NUMBER: _ClassVar[int]
    COUNT_FIELD_NUMBER: _ClassVar[int]
    LENGTH_DERIVATION_FIELD_NUMBER: _ClassVar[int]
    CONSISTENCY_FIELD_NUMBER: _ClassVar[int]
    DELEGATED_FIELD_NUMBER: _ClassVar[int]
    READINESS_FIELD_NUMBER: _ClassVar[int]
    READINESS_NOTE_FIELD_NUMBER: _ClassVar[int]
    id: str
    kind: NasRuleKind
    spec_ref: str
    summary: str
    length_width: NasLengthWidthRule
    alternate_iei: NasAlternateIeiRule
    condition: NasConditionRule
    element_layout: NasElementLayoutRule
    placement: NasPlacementRule
    count: NasCountRule
    length_derivation: NasLengthDerivationRule
    consistency: NasConsistencyRule
    delegated: NasDelegatedRule
    readiness: NasRuleReadiness
    readiness_note: str
    def __init__(self, id: _Optional[str] = ..., kind: _Optional[_Union[NasRuleKind, str]] = ..., spec_ref: _Optional[str] = ..., summary: _Optional[str] = ..., length_width: _Optional[_Union[NasLengthWidthRule, _Mapping[_Any, _Any]]] = ..., alternate_iei: _Optional[_Union[NasAlternateIeiRule, _Mapping[_Any, _Any]]] = ..., condition: _Optional[_Union[NasConditionRule, _Mapping[_Any, _Any]]] = ..., element_layout: _Optional[_Union[NasElementLayoutRule, _Mapping[_Any, _Any]]] = ..., placement: _Optional[_Union[NasPlacementRule, _Mapping[_Any, _Any]]] = ..., count: _Optional[_Union[NasCountRule, _Mapping[_Any, _Any]]] = ..., length_derivation: _Optional[_Union[NasLengthDerivationRule, _Mapping[_Any, _Any]]] = ..., consistency: _Optional[_Union[NasConsistencyRule, _Mapping[_Any, _Any]]] = ..., delegated: _Optional[_Union[NasDelegatedRule, _Mapping[_Any, _Any]]] = ..., readiness: _Optional[_Union[NasRuleReadiness, str]] = ..., readiness_note: _Optional[str] = ...) -> None: ...

class NasSpecConflict(_message.Message):
    __slots__ = ("id", "clause", "clause_assertion", "table", "table_assertion", "schema_resolution", "validator_treatment", "rule_ids")
    ID_FIELD_NUMBER: _ClassVar[int]
    CLAUSE_FIELD_NUMBER: _ClassVar[int]
    CLAUSE_ASSERTION_FIELD_NUMBER: _ClassVar[int]
    TABLE_FIELD_NUMBER: _ClassVar[int]
    TABLE_ASSERTION_FIELD_NUMBER: _ClassVar[int]
    SCHEMA_RESOLUTION_FIELD_NUMBER: _ClassVar[int]
    VALIDATOR_TREATMENT_FIELD_NUMBER: _ClassVar[int]
    RULE_IDS_FIELD_NUMBER: _ClassVar[int]
    id: str
    clause: str
    clause_assertion: str
    table: str
    table_assertion: str
    schema_resolution: str
    validator_treatment: NasSpecConflictTreatment
    rule_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, id: _Optional[str] = ..., clause: _Optional[str] = ..., clause_assertion: _Optional[str] = ..., table: _Optional[str] = ..., table_assertion: _Optional[str] = ..., schema_resolution: _Optional[str] = ..., validator_treatment: _Optional[_Union[NasSpecConflictTreatment, str]] = ..., rule_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class NasFieldMetadata(_message.Message):
    __slots__ = ("iei", "iei_width_bits", "format", "category", "presence", "encoding_order", "length_indicator", "value_min_octets", "value_max_octets", "bit_octet", "bit_msb", "bit_width", "spec_clause", "spec_table", "condition_rule_id", "condition_spec_ref", "repetition", "element_layout_rule_id", "count_source_field", "value_source", "spec_delegation", "discriminator", "discriminator_kind", "variable_position", "placement_rule_id", "notes", "value_min", "value_max", "value_bits", "length_width_rule_id", "alternate_iei", "discriminator_source_kind", "discriminator_source_field", "discriminator_source_message", "count_rule_id", "length_derivation_rule_id", "delegation_rule_id", "consistency_rule_id", "decoder_only", "wire_role")
    IEI_FIELD_NUMBER: _ClassVar[int]
    IEI_WIDTH_BITS_FIELD_NUMBER: _ClassVar[int]
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_FIELD_NUMBER: _ClassVar[int]
    PRESENCE_FIELD_NUMBER: _ClassVar[int]
    ENCODING_ORDER_FIELD_NUMBER: _ClassVar[int]
    LENGTH_INDICATOR_FIELD_NUMBER: _ClassVar[int]
    VALUE_MIN_OCTETS_FIELD_NUMBER: _ClassVar[int]
    VALUE_MAX_OCTETS_FIELD_NUMBER: _ClassVar[int]
    BIT_OCTET_FIELD_NUMBER: _ClassVar[int]
    BIT_MSB_FIELD_NUMBER: _ClassVar[int]
    BIT_WIDTH_FIELD_NUMBER: _ClassVar[int]
    SPEC_CLAUSE_FIELD_NUMBER: _ClassVar[int]
    SPEC_TABLE_FIELD_NUMBER: _ClassVar[int]
    CONDITION_RULE_ID_FIELD_NUMBER: _ClassVar[int]
    CONDITION_SPEC_REF_FIELD_NUMBER: _ClassVar[int]
    REPETITION_FIELD_NUMBER: _ClassVar[int]
    ELEMENT_LAYOUT_RULE_ID_FIELD_NUMBER: _ClassVar[int]
    COUNT_SOURCE_FIELD_FIELD_NUMBER: _ClassVar[int]
    VALUE_SOURCE_FIELD_NUMBER: _ClassVar[int]
    SPEC_DELEGATION_FIELD_NUMBER: _ClassVar[int]
    DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    DISCRIMINATOR_KIND_FIELD_NUMBER: _ClassVar[int]
    VARIABLE_POSITION_FIELD_NUMBER: _ClassVar[int]
    PLACEMENT_RULE_ID_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    VALUE_MIN_FIELD_NUMBER: _ClassVar[int]
    VALUE_MAX_FIELD_NUMBER: _ClassVar[int]
    VALUE_BITS_FIELD_NUMBER: _ClassVar[int]
    LENGTH_WIDTH_RULE_ID_FIELD_NUMBER: _ClassVar[int]
    ALTERNATE_IEI_FIELD_NUMBER: _ClassVar[int]
    DISCRIMINATOR_SOURCE_KIND_FIELD_NUMBER: _ClassVar[int]
    DISCRIMINATOR_SOURCE_FIELD_FIELD_NUMBER: _ClassVar[int]
    DISCRIMINATOR_SOURCE_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    COUNT_RULE_ID_FIELD_NUMBER: _ClassVar[int]
    LENGTH_DERIVATION_RULE_ID_FIELD_NUMBER: _ClassVar[int]
    DELEGATION_RULE_ID_FIELD_NUMBER: _ClassVar[int]
    CONSISTENCY_RULE_ID_FIELD_NUMBER: _ClassVar[int]
    DECODER_ONLY_FIELD_NUMBER: _ClassVar[int]
    WIRE_ROLE_FIELD_NUMBER: _ClassVar[int]
    iei: int
    iei_width_bits: int
    format: NasIeFormat
    category: NasIeCategory
    presence: NasIePresence
    encoding_order: int
    length_indicator: NasLengthIndicator
    value_min_octets: int
    value_max_octets: int
    bit_octet: int
    bit_msb: int
    bit_width: int
    spec_clause: str
    spec_table: str
    condition_rule_id: str
    condition_spec_ref: str
    repetition: NasIeRepetition
    element_layout_rule_id: str
    count_source_field: str
    value_source: str
    spec_delegation: str
    discriminator: int
    discriminator_kind: NasDiscriminatorKind
    variable_position: bool
    placement_rule_id: str
    notes: str
    value_min: int
    value_max: int
    value_bits: int
    length_width_rule_id: str
    alternate_iei: _containers.RepeatedCompositeFieldContainer[NasAlternateIei]
    discriminator_source_kind: NasDiscriminatorSourceKind
    discriminator_source_field: str
    discriminator_source_message: str
    count_rule_id: str
    length_derivation_rule_id: str
    delegation_rule_id: str
    consistency_rule_id: str
    decoder_only: bool
    wire_role: NasWireRole
    def __init__(self, iei: _Optional[int] = ..., iei_width_bits: _Optional[int] = ..., format: _Optional[_Union[NasIeFormat, str]] = ..., category: _Optional[_Union[NasIeCategory, str]] = ..., presence: _Optional[_Union[NasIePresence, str]] = ..., encoding_order: _Optional[int] = ..., length_indicator: _Optional[_Union[NasLengthIndicator, str]] = ..., value_min_octets: _Optional[int] = ..., value_max_octets: _Optional[int] = ..., bit_octet: _Optional[int] = ..., bit_msb: _Optional[int] = ..., bit_width: _Optional[int] = ..., spec_clause: _Optional[str] = ..., spec_table: _Optional[str] = ..., condition_rule_id: _Optional[str] = ..., condition_spec_ref: _Optional[str] = ..., repetition: _Optional[_Union[NasIeRepetition, str]] = ..., element_layout_rule_id: _Optional[str] = ..., count_source_field: _Optional[str] = ..., value_source: _Optional[str] = ..., spec_delegation: _Optional[str] = ..., discriminator: _Optional[int] = ..., discriminator_kind: _Optional[_Union[NasDiscriminatorKind, str]] = ..., variable_position: _Optional[bool] = ..., placement_rule_id: _Optional[str] = ..., notes: _Optional[str] = ..., value_min: _Optional[int] = ..., value_max: _Optional[int] = ..., value_bits: _Optional[int] = ..., length_width_rule_id: _Optional[str] = ..., alternate_iei: _Optional[_Iterable[_Union[NasAlternateIei, _Mapping[_Any, _Any]]]] = ..., discriminator_source_kind: _Optional[_Union[NasDiscriminatorSourceKind, str]] = ..., discriminator_source_field: _Optional[str] = ..., discriminator_source_message: _Optional[str] = ..., count_rule_id: _Optional[str] = ..., length_derivation_rule_id: _Optional[str] = ..., delegation_rule_id: _Optional[str] = ..., consistency_rule_id: _Optional[str] = ..., decoder_only: _Optional[bool] = ..., wire_role: _Optional[_Union[NasWireRole, str]] = ...) -> None: ...

class NasFixedBitRegion(_message.Message):
    __slots__ = ("bit_octet", "bit_msb", "bit_width", "value", "spec_ref", "notes")
    BIT_OCTET_FIELD_NUMBER: _ClassVar[int]
    BIT_MSB_FIELD_NUMBER: _ClassVar[int]
    BIT_WIDTH_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    SPEC_REF_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    bit_octet: int
    bit_msb: int
    bit_width: int
    value: int
    spec_ref: str
    notes: str
    def __init__(self, bit_octet: _Optional[int] = ..., bit_msb: _Optional[int] = ..., bit_width: _Optional[int] = ..., value: _Optional[int] = ..., spec_ref: _Optional[str] = ..., notes: _Optional[str] = ...) -> None: ...

class NasMessageWireMetadata(_message.Message):
    __slots__ = ("fixed_bit_regions", "value_octets", "notes", "layout_rule_id")
    FIXED_BIT_REGIONS_FIELD_NUMBER: _ClassVar[int]
    VALUE_OCTETS_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    LAYOUT_RULE_ID_FIELD_NUMBER: _ClassVar[int]
    fixed_bit_regions: _containers.RepeatedCompositeFieldContainer[NasFixedBitRegion]
    value_octets: int
    notes: str
    layout_rule_id: str
    def __init__(self, fixed_bit_regions: _Optional[_Iterable[_Union[NasFixedBitRegion, _Mapping[_Any, _Any]]]] = ..., value_octets: _Optional[int] = ..., notes: _Optional[str] = ..., layout_rule_id: _Optional[str] = ...) -> None: ...

class NasIeMetadata(_message.Message):
    __slots__ = ("name", "specification", "clause", "table", "value_min_octets", "value_max_octets", "repetition", "definition_source", "notes", "spec_conflicts", "value_layout_rule_id")
    NAME_FIELD_NUMBER: _ClassVar[int]
    SPECIFICATION_FIELD_NUMBER: _ClassVar[int]
    CLAUSE_FIELD_NUMBER: _ClassVar[int]
    TABLE_FIELD_NUMBER: _ClassVar[int]
    VALUE_MIN_OCTETS_FIELD_NUMBER: _ClassVar[int]
    VALUE_MAX_OCTETS_FIELD_NUMBER: _ClassVar[int]
    REPETITION_FIELD_NUMBER: _ClassVar[int]
    DEFINITION_SOURCE_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    SPEC_CONFLICTS_FIELD_NUMBER: _ClassVar[int]
    VALUE_LAYOUT_RULE_ID_FIELD_NUMBER: _ClassVar[int]
    name: str
    specification: str
    clause: str
    table: str
    value_min_octets: int
    value_max_octets: int
    repetition: NasIeRepetition
    definition_source: str
    notes: str
    spec_conflicts: _containers.RepeatedCompositeFieldContainer[NasSpecConflict]
    value_layout_rule_id: str
    def __init__(self, name: _Optional[str] = ..., specification: _Optional[str] = ..., clause: _Optional[str] = ..., table: _Optional[str] = ..., value_min_octets: _Optional[int] = ..., value_max_octets: _Optional[int] = ..., repetition: _Optional[_Union[NasIeRepetition, str]] = ..., definition_source: _Optional[str] = ..., notes: _Optional[str] = ..., spec_conflicts: _Optional[_Iterable[_Union[NasSpecConflict, _Mapping[_Any, _Any]]]] = ..., value_layout_rule_id: _Optional[str] = ...) -> None: ...

class NasMessageMetadata(_message.Message):
    __slots__ = ("name", "specification", "clause", "table", "message_type_code", "extended_protocol_discriminator", "direction", "significance", "mandatory_ie_count", "optional_ie_count", "schema_version", "field_number_policy", "notes", "mandatory_header_presence_policy")
    NAME_FIELD_NUMBER: _ClassVar[int]
    SPECIFICATION_FIELD_NUMBER: _ClassVar[int]
    CLAUSE_FIELD_NUMBER: _ClassVar[int]
    TABLE_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TYPE_CODE_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_PROTOCOL_DISCRIMINATOR_FIELD_NUMBER: _ClassVar[int]
    DIRECTION_FIELD_NUMBER: _ClassVar[int]
    SIGNIFICANCE_FIELD_NUMBER: _ClassVar[int]
    MANDATORY_IE_COUNT_FIELD_NUMBER: _ClassVar[int]
    OPTIONAL_IE_COUNT_FIELD_NUMBER: _ClassVar[int]
    SCHEMA_VERSION_FIELD_NUMBER: _ClassVar[int]
    FIELD_NUMBER_POLICY_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    MANDATORY_HEADER_PRESENCE_POLICY_FIELD_NUMBER: _ClassVar[int]
    name: str
    specification: str
    clause: str
    table: str
    message_type_code: int
    extended_protocol_discriminator: int
    direction: str
    significance: str
    mandatory_ie_count: int
    optional_ie_count: int
    schema_version: str
    field_number_policy: str
    notes: str
    mandatory_header_presence_policy: str
    def __init__(self, name: _Optional[str] = ..., specification: _Optional[str] = ..., clause: _Optional[str] = ..., table: _Optional[str] = ..., message_type_code: _Optional[int] = ..., extended_protocol_discriminator: _Optional[int] = ..., direction: _Optional[str] = ..., significance: _Optional[str] = ..., mandatory_ie_count: _Optional[int] = ..., optional_ie_count: _Optional[int] = ..., schema_version: _Optional[str] = ..., field_number_policy: _Optional[str] = ..., notes: _Optional[str] = ..., mandatory_header_presence_policy: _Optional[str] = ...) -> None: ...

class NasFileMetadata(_message.Message):
    __slots__ = ("schema_version", "specification", "schema_identity", "field_number_policy", "iei_mapping_policy", "notes", "rules_registry_version", "rules_registry_description", "rules", "descriptor_identity_policy")
    SCHEMA_VERSION_FIELD_NUMBER: _ClassVar[int]
    SPECIFICATION_FIELD_NUMBER: _ClassVar[int]
    SCHEMA_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    FIELD_NUMBER_POLICY_FIELD_NUMBER: _ClassVar[int]
    IEI_MAPPING_POLICY_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    RULES_REGISTRY_VERSION_FIELD_NUMBER: _ClassVar[int]
    RULES_REGISTRY_DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    RULES_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTOR_IDENTITY_POLICY_FIELD_NUMBER: _ClassVar[int]
    schema_version: str
    specification: str
    schema_identity: str
    field_number_policy: str
    iei_mapping_policy: str
    notes: str
    rules_registry_version: int
    rules_registry_description: str
    rules: _containers.RepeatedCompositeFieldContainer[NasRuleDefinition]
    descriptor_identity_policy: str
    def __init__(self, schema_version: _Optional[str] = ..., specification: _Optional[str] = ..., schema_identity: _Optional[str] = ..., field_number_policy: _Optional[str] = ..., iei_mapping_policy: _Optional[str] = ..., notes: _Optional[str] = ..., rules_registry_version: _Optional[int] = ..., rules_registry_description: _Optional[str] = ..., rules: _Optional[_Iterable[_Union[NasRuleDefinition, _Mapping[_Any, _Any]]]] = ..., descriptor_identity_policy: _Optional[str] = ...) -> None: ...
