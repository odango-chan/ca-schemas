from nascodec.v1 import nas_options_pb2 as _nas_options_pb2
import nas_5gmm_common_pb2 as _nas_5gmm_common_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class AdditionalInformation(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class AccessType(_message.Message):
    __slots__ = ("access_type",)
    ACCESS_TYPE_FIELD_NUMBER: _ClassVar[int]
    access_type: _nas_5gmm_common_pb2.AccessTypeValue
    def __init__(self, access_type: _Optional[_Union[_nas_5gmm_common_pb2.AccessTypeValue, str]] = ...) -> None: ...

class Dnn(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class EapMessage(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class GprsTimer(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class GprsTimer2(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class GprsTimer3(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class IntraN1ModeNasTransparentContainer(_message.Message):
    __slots__ = ("message_authentication_code", "type_of_integrity_protection_algorithm", "type_of_ciphering_algorithm", "key_set_identifier_in_5_g", "tsc", "kacf", "sequence_number")
    MESSAGE_AUTHENTICATION_CODE_FIELD_NUMBER: _ClassVar[int]
    TYPE_OF_INTEGRITY_PROTECTION_ALGORITHM_FIELD_NUMBER: _ClassVar[int]
    TYPE_OF_CIPHERING_ALGORITHM_FIELD_NUMBER: _ClassVar[int]
    KEY_SET_IDENTIFIER_IN_5_G_FIELD_NUMBER: _ClassVar[int]
    TSC_FIELD_NUMBER: _ClassVar[int]
    KACF_FIELD_NUMBER: _ClassVar[int]
    SEQUENCE_NUMBER_FIELD_NUMBER: _ClassVar[int]
    message_authentication_code: int
    type_of_integrity_protection_algorithm: _nas_5gmm_common_pb2.FiveGIntegrityProtectionAlgorithm
    type_of_ciphering_algorithm: _nas_5gmm_common_pb2.FiveGCipheringAlgorithm
    key_set_identifier_in_5_g: int
    tsc: bool
    kacf: bool
    sequence_number: int
    def __init__(self, message_authentication_code: _Optional[int] = ..., type_of_integrity_protection_algorithm: _Optional[_Union[_nas_5gmm_common_pb2.FiveGIntegrityProtectionAlgorithm, str]] = ..., type_of_ciphering_algorithm: _Optional[_Union[_nas_5gmm_common_pb2.FiveGCipheringAlgorithm, str]] = ..., key_set_identifier_in_5_g: _Optional[int] = ..., tsc: _Optional[bool] = ..., kacf: _Optional[bool] = ..., sequence_number: _Optional[int] = ...) -> None: ...

class N1ModeToS1ModeNasTransparentContainer(_message.Message):
    __slots__ = ("sequence_number",)
    SEQUENCE_NUMBER_FIELD_NUMBER: _ClassVar[int]
    sequence_number: int
    def __init__(self, sequence_number: _Optional[int] = ...) -> None: ...

class Snssai(_message.Message):
    __slots__ = ("sst", "sd", "mapped_hplmn_sst", "mapped_hplmn_sd")
    SST_FIELD_NUMBER: _ClassVar[int]
    SD_FIELD_NUMBER: _ClassVar[int]
    MAPPED_HPLMN_SST_FIELD_NUMBER: _ClassVar[int]
    MAPPED_HPLMN_SD_FIELD_NUMBER: _ClassVar[int]
    sst: int
    sd: int
    mapped_hplmn_sst: int
    mapped_hplmn_sd: int
    def __init__(self, sst: _Optional[int] = ..., sd: _Optional[int] = ..., mapped_hplmn_sst: _Optional[int] = ..., mapped_hplmn_sd: _Optional[int] = ...) -> None: ...

class S1ModeToN1ModeNasTransparentContainer(_message.Message):
    __slots__ = ("message_authentication_code", "type_of_integrity_protection_algorithm", "type_of_ciphering_algorithm", "key_set_identifier_in_5_g", "tsc", "ncc")
    MESSAGE_AUTHENTICATION_CODE_FIELD_NUMBER: _ClassVar[int]
    TYPE_OF_INTEGRITY_PROTECTION_ALGORITHM_FIELD_NUMBER: _ClassVar[int]
    TYPE_OF_CIPHERING_ALGORITHM_FIELD_NUMBER: _ClassVar[int]
    KEY_SET_IDENTIFIER_IN_5_G_FIELD_NUMBER: _ClassVar[int]
    TSC_FIELD_NUMBER: _ClassVar[int]
    NCC_FIELD_NUMBER: _ClassVar[int]
    message_authentication_code: int
    type_of_integrity_protection_algorithm: _nas_5gmm_common_pb2.FiveGIntegrityProtectionAlgorithm
    type_of_ciphering_algorithm: _nas_5gmm_common_pb2.FiveGCipheringAlgorithm
    key_set_identifier_in_5_g: int
    tsc: bool
    ncc: int
    def __init__(self, message_authentication_code: _Optional[int] = ..., type_of_integrity_protection_algorithm: _Optional[_Union[_nas_5gmm_common_pb2.FiveGIntegrityProtectionAlgorithm, str]] = ..., type_of_ciphering_algorithm: _Optional[_Union[_nas_5gmm_common_pb2.FiveGCipheringAlgorithm, str]] = ..., key_set_identifier_in_5_g: _Optional[int] = ..., tsc: _Optional[bool] = ..., ncc: _Optional[int] = ...) -> None: ...

class TimeDuration(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class UnavailabilityInformation(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class UnavailabilityConfiguration(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...
