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

class NasRuleDefinition(_message.Message):
    __slots__ = ("id", "kind", "spec_ref", "summary", "length_width", "alternate_iei")
    ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    SPEC_REF_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    LENGTH_WIDTH_FIELD_NUMBER: _ClassVar[int]
    ALTERNATE_IEI_FIELD_NUMBER: _ClassVar[int]
    id: str
    kind: NasRuleKind
    spec_ref: str
    summary: str
    length_width: NasLengthWidthRule
    alternate_iei: NasAlternateIeiRule
    def __init__(self, id: _Optional[str] = ..., kind: _Optional[_Union[NasRuleKind, str]] = ..., spec_ref: _Optional[str] = ..., summary: _Optional[str] = ..., length_width: _Optional[_Union[NasLengthWidthRule, _Mapping[_Any, _Any]]] = ..., alternate_iei: _Optional[_Union[NasAlternateIeiRule, _Mapping[_Any, _Any]]] = ...) -> None: ...

class NasSpecConflict(_message.Message):
    __slots__ = ("id", "clause", "clause_assertion", "table", "table_assertion", "schema_resolution", "validator_treatment")
    ID_FIELD_NUMBER: _ClassVar[int]
    CLAUSE_FIELD_NUMBER: _ClassVar[int]
    CLAUSE_ASSERTION_FIELD_NUMBER: _ClassVar[int]
    TABLE_FIELD_NUMBER: _ClassVar[int]
    TABLE_ASSERTION_FIELD_NUMBER: _ClassVar[int]
    SCHEMA_RESOLUTION_FIELD_NUMBER: _ClassVar[int]
    VALIDATOR_TREATMENT_FIELD_NUMBER: _ClassVar[int]
    id: str
    clause: str
    clause_assertion: str
    table: str
    table_assertion: str
    schema_resolution: str
    validator_treatment: NasSpecConflictTreatment
    def __init__(self, id: _Optional[str] = ..., clause: _Optional[str] = ..., clause_assertion: _Optional[str] = ..., table: _Optional[str] = ..., table_assertion: _Optional[str] = ..., schema_resolution: _Optional[str] = ..., validator_treatment: _Optional[_Union[NasSpecConflictTreatment, str]] = ...) -> None: ...

class NasFieldMetadata(_message.Message):
    __slots__ = ("iei", "iei_width_bits", "format", "category", "presence", "encoding_order", "length_indicator", "value_min_octets", "value_max_octets", "bit_octet", "bit_msb", "bit_width", "spec_clause", "spec_table", "condition_rule_id", "condition_spec_ref", "repetition", "element_layout_rule_id", "count_source_field", "value_source", "spec_delegation", "discriminator", "discriminator_kind", "variable_position", "placement_rule_id", "notes", "value_min", "value_max", "value_bits", "length_width_rule_id", "alternate_iei", "discriminator_source_kind", "discriminator_source_field", "discriminator_source_message")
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
    def __init__(self, iei: _Optional[int] = ..., iei_width_bits: _Optional[int] = ..., format: _Optional[_Union[NasIeFormat, str]] = ..., category: _Optional[_Union[NasIeCategory, str]] = ..., presence: _Optional[_Union[NasIePresence, str]] = ..., encoding_order: _Optional[int] = ..., length_indicator: _Optional[_Union[NasLengthIndicator, str]] = ..., value_min_octets: _Optional[int] = ..., value_max_octets: _Optional[int] = ..., bit_octet: _Optional[int] = ..., bit_msb: _Optional[int] = ..., bit_width: _Optional[int] = ..., spec_clause: _Optional[str] = ..., spec_table: _Optional[str] = ..., condition_rule_id: _Optional[str] = ..., condition_spec_ref: _Optional[str] = ..., repetition: _Optional[_Union[NasIeRepetition, str]] = ..., element_layout_rule_id: _Optional[str] = ..., count_source_field: _Optional[str] = ..., value_source: _Optional[str] = ..., spec_delegation: _Optional[str] = ..., discriminator: _Optional[int] = ..., discriminator_kind: _Optional[_Union[NasDiscriminatorKind, str]] = ..., variable_position: _Optional[bool] = ..., placement_rule_id: _Optional[str] = ..., notes: _Optional[str] = ..., value_min: _Optional[int] = ..., value_max: _Optional[int] = ..., value_bits: _Optional[int] = ..., length_width_rule_id: _Optional[str] = ..., alternate_iei: _Optional[_Iterable[_Union[NasAlternateIei, _Mapping[_Any, _Any]]]] = ..., discriminator_source_kind: _Optional[_Union[NasDiscriminatorSourceKind, str]] = ..., discriminator_source_field: _Optional[str] = ..., discriminator_source_message: _Optional[str] = ...) -> None: ...

class NasIeMetadata(_message.Message):
    __slots__ = ("name", "specification", "clause", "table", "value_min_octets", "value_max_octets", "repetition", "definition_source", "notes", "spec_conflicts")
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
    def __init__(self, name: _Optional[str] = ..., specification: _Optional[str] = ..., clause: _Optional[str] = ..., table: _Optional[str] = ..., value_min_octets: _Optional[int] = ..., value_max_octets: _Optional[int] = ..., repetition: _Optional[_Union[NasIeRepetition, str]] = ..., definition_source: _Optional[str] = ..., notes: _Optional[str] = ..., spec_conflicts: _Optional[_Iterable[_Union[NasSpecConflict, _Mapping[_Any, _Any]]]] = ...) -> None: ...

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
    __slots__ = ("schema_version", "specification", "schema_identity", "field_number_policy", "iei_mapping_policy", "notes", "rules_registry_version", "rules_registry_description", "rules")
    SCHEMA_VERSION_FIELD_NUMBER: _ClassVar[int]
    SPECIFICATION_FIELD_NUMBER: _ClassVar[int]
    SCHEMA_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    FIELD_NUMBER_POLICY_FIELD_NUMBER: _ClassVar[int]
    IEI_MAPPING_POLICY_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    RULES_REGISTRY_VERSION_FIELD_NUMBER: _ClassVar[int]
    RULES_REGISTRY_DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    RULES_FIELD_NUMBER: _ClassVar[int]
    schema_version: str
    specification: str
    schema_identity: str
    field_number_policy: str
    iei_mapping_policy: str
    notes: str
    rules_registry_version: int
    rules_registry_description: str
    rules: _containers.RepeatedCompositeFieldContainer[NasRuleDefinition]
    def __init__(self, schema_version: _Optional[str] = ..., specification: _Optional[str] = ..., schema_identity: _Optional[str] = ..., field_number_policy: _Optional[str] = ..., iei_mapping_policy: _Optional[str] = ..., notes: _Optional[str] = ..., rules_registry_version: _Optional[int] = ..., rules_registry_description: _Optional[str] = ..., rules: _Optional[_Iterable[_Union[NasRuleDefinition, _Mapping[_Any, _Any]]]] = ...) -> None: ...
