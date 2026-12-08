# SPDX-License-Identifier: Apache-2.0
#
# Copyright DataStax, Inc.
# Copyright (C) 2026 Cytanix Ltd. (original stub contributions only)
#
# Modified by Cytanix Ltd. for scylla-driver-stubs as typing-only declarations.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/protocol.py

from _typeshed import Incomplete
from cassandra import (
    AlreadyExists as AlreadyExists,
    DriverException as DriverException,
    FunctionFailure as FunctionFailure,
    InvalidRequest as InvalidRequest,
    OperationType as OperationType,
    ProtocolVersion as ProtocolVersion,
    RateLimitReached as RateLimitReached,
    ReadFailure as ReadFailure,
    ReadTimeout as ReadTimeout,
    SchemaTargetType as SchemaTargetType,
    Unauthorized as Unauthorized,
    Unavailable as Unavailable,
    UnsupportedOperation as UnsupportedOperation,
    UserAggregateDescriptor as UserAggregateDescriptor,
    UserFunctionDescriptor as UserFunctionDescriptor,
    WriteFailure as WriteFailure,
    WriteTimeout as WriteTimeout,
    WriteType as WriteType,
    type_codes as type_codes,
    util as util,
)
from cassandra.cqltypes import (
    _CassandraType,
    AsciiType as AsciiType,
    BooleanType as BooleanType,
    ByteType as ByteType,
    BytesType as BytesType,
    CounterColumnType as CounterColumnType,
    DateType as DateType,
    DecimalType as DecimalType,
    DoubleType as DoubleType,
    DurationType as DurationType,
    FloatType as FloatType,
    InetAddressType as InetAddressType,
    Int32Type as Int32Type,
    IntegerType as IntegerType,
    ListType as ListType,
    LongType as LongType,
    MapType as MapType,
    SetType as SetType,
    ShortType as ShortType,
    SimpleDateType as SimpleDateType,
    TimeType as TimeType,
    TimeUUIDType as TimeUUIDType,
    TupleType as TupleType,
    UTF8Type as UTF8Type,
    UUIDType as UUIDType,
    UserType as UserType,
    VarcharType as VarcharType,
    lookup_casstype as lookup_casstype,
)
from cassandra.cython_deps import HAVE_CYTHON as HAVE_CYTHON
from cassandra.marshal import (
    int32_pack as int32_pack,
    int32_unpack as int32_unpack,
    int8_unpack as int8_unpack,
    uint16_pack as uint16_pack,
    uint16_unpack as uint16_unpack,
    uint32_le_pack as uint32_le_pack,
    uint32_le_unpack as uint32_le_unpack,
    uint32_pack as uint32_pack,
    uint64_pack as uint64_pack,
    uint8_pack as uint8_pack,
    v3_header_pack as v3_header_pack,
)
from cassandra.numpy_support import get_numpy_protocol_handler as get_numpy_protocol_handler
from cassandra.obj_parser import LazyParser as LazyParser, ListParser as ListParser
from cassandra.policies import ColDesc as ColDesc
from collections.abc import Mapping, Sequence
from cassandra.cluster import ContinuousPagingOptions
from cassandra.protocol_features import ProtocolFeatures
from cassandra.query import BatchType
from typing import NamedTuple, Protocol, TypeAlias, type_check_only

log: Incomplete

class NotSupportedError(Exception): ...
class InternalError(Exception): ...

class ColumnMetadata(NamedTuple):
    keyspace_name: str
    table_name: str
    name: str
    type: type[_CassandraType]

class _Reader(Protocol):
    def read(self, size: int, /) -> bytes: ...

class _Writer(Protocol):
    def write(self, data: bytes, /) -> object: ...

HEADER_DIRECTION_TO_CLIENT: int
HEADER_DIRECTION_MASK: int
COMPRESSED_FLAG: int
TRACING_FLAG: int
CUSTOM_PAYLOAD_FLAG: int
WARNING_FLAG: int
USE_BETA_FLAG: int
USE_BETA_MASK: Incomplete
_message_types_by_opcode: Incomplete
@type_check_only
class _UnsetValue: ...

_UNSET_VALUE: _UnsetValue
_WireValue: TypeAlias = bytes | None | _UnsetValue

def register_class(cls) -> None: ...
def get_registered_classes(): ...

class _RegisterMessageType(type):
    def __init__(cls, name, bases, dct) -> None: ...

class _MessageType(metaclass=_RegisterMessageType):
    tracing: bool
    custom_payload: dict[str, bytes | None] | None
    warnings: list[str] | None
    def update_custom_payload(self, other) -> None: ...
    def __repr__(self) -> str: ...

def _get_params(message_obj): ...

error_classes: Incomplete

class ErrorMessage(_MessageType, Exception):
    opcode: int
    name: str
    summary: str
    code: Incomplete
    message: Incomplete
    info: Incomplete
    def __init__(self, code, message, info) -> None: ...
    @classmethod
    def recv_body(cls, f, protocol_version, protocol_features, *args): ...
    def summary_msg(self) -> str: ...
    def __str__(self) -> str: ...
    __repr__ = __str__
    @staticmethod
    def recv_error_info(f, protocol_version) -> None: ...
    def to_exception(self) -> Exception: ...

class ErrorMessageSubclass(_RegisterMessageType):
    def __init__(cls, name, bases, dct) -> None: ...

class ErrorMessageSub(ErrorMessage, metaclass=ErrorMessageSubclass):
    error_code: Incomplete

class RequestExecutionException(ErrorMessageSub): ...
class RequestValidationException(ErrorMessageSub): ...

class ServerError(ErrorMessageSub):
    summary: str
    error_code: int

class ProtocolException(ErrorMessageSub):
    summary: str
    error_code: int
    @property
    def is_beta_protocol_error(self): ...

class BadCredentials(ErrorMessageSub):
    summary: str
    error_code: int

class UnavailableErrorMessage(RequestExecutionException):
    summary: str
    error_code: int
    @staticmethod
    def recv_error_info(f, protocol_version): ...
    def to_exception(self) -> Exception: ...

class OverloadedErrorMessage(RequestExecutionException):
    summary: str
    error_code: int

class IsBootstrappingErrorMessage(RequestExecutionException):
    summary: str
    error_code: int

class TruncateError(RequestExecutionException):
    summary: str
    error_code: int

class WriteTimeoutErrorMessage(RequestExecutionException):
    summary: str
    error_code: int
    @staticmethod
    def recv_error_info(f, protocol_version): ...
    def to_exception(self) -> Exception: ...

class ReadTimeoutErrorMessage(RequestExecutionException):
    summary: str
    error_code: int
    @staticmethod
    def recv_error_info(f, protocol_version): ...
    def to_exception(self) -> Exception: ...

class ReadFailureMessage(RequestExecutionException):
    summary: str
    error_code: int
    @staticmethod
    def recv_error_info(f, protocol_version): ...
    def to_exception(self) -> Exception: ...

class FunctionFailureMessage(RequestExecutionException):
    summary: str
    error_code: int
    @staticmethod
    def recv_error_info(f, protocol_version): ...
    def to_exception(self) -> Exception: ...

class WriteFailureMessage(RequestExecutionException):
    summary: str
    error_code: int
    @staticmethod
    def recv_error_info(f, protocol_version): ...
    def to_exception(self) -> Exception: ...

class CDCWriteException(RequestExecutionException):
    summary: str
    error_code: int

class SyntaxException(RequestValidationException):
    summary: str
    error_code: int

class UnauthorizedErrorMessage(RequestValidationException):
    summary: str
    error_code: int
    def to_exception(self) -> Exception: ...

class InvalidRequestException(RequestValidationException):
    summary: str
    error_code: int
    def to_exception(self) -> Exception: ...

class ConfigurationException(RequestValidationException):
    summary: str
    error_code: int

class PreparedQueryNotFound(RequestValidationException):
    summary: str
    error_code: int
    @staticmethod
    def recv_error_info(f, protocol_version): ...

class AlreadyExistsException(ConfigurationException):
    summary: str
    error_code: int
    @staticmethod
    def recv_error_info(f, protocol_version): ...
    def to_exception(self) -> Exception: ...

class RateLimitReachedException(ConfigurationException):
    summary: str
    error_code: int
    @staticmethod
    def recv_error_info(f, protocol_version): ...
    def to_exception(self) -> Exception: ...

class ClientWriteError(RequestExecutionException):
    summary: str
    error_code: int

class StartupMessage(_MessageType):
    opcode: int
    name: str
    KNOWN_OPTION_KEYS: Incomplete
    cqlversion: Incomplete
    options: Incomplete
    def __init__(self, cqlversion, options) -> None: ...
    def send_body(
        self,
        f: _Writer,
        protocol_version: int,
        protocol_features: ProtocolFeatures | None = None,
    ) -> None: ...

class ReadyMessage(_MessageType):
    opcode: int
    name: str
    @classmethod
    def recv_body(cls, *args): ...

class AuthenticateMessage(_MessageType):
    opcode: int
    name: str
    authenticator: Incomplete
    def __init__(self, authenticator) -> None: ...
    @classmethod
    def recv_body(cls, f, *args): ...

class CredentialsMessage(_MessageType):
    opcode: int
    name: str
    creds: Incomplete
    def __init__(self, creds) -> None: ...
    def send_body(
        self,
        f: _Writer,
        protocol_version: int,
        protocol_features: ProtocolFeatures | None = None,
    ) -> None: ...

class AuthChallengeMessage(_MessageType):
    opcode: int
    name: str
    challenge: Incomplete
    def __init__(self, challenge) -> None: ...
    @classmethod
    def recv_body(cls, f, *args): ...

class AuthResponseMessage(_MessageType):
    opcode: int
    name: str
    response: Incomplete
    def __init__(self, response) -> None: ...
    def send_body(
        self,
        f: _Writer,
        protocol_version: int,
        protocol_features: ProtocolFeatures | None = None,
    ) -> None: ...

class AuthSuccessMessage(_MessageType):
    opcode: int
    name: str
    token: Incomplete
    def __init__(self, token) -> None: ...
    @classmethod
    def recv_body(cls, f, *args): ...

class OptionsMessage(_MessageType):
    opcode: int
    name: str
    def send_body(
        self,
        f: _Writer,
        protocol_version: int,
        protocol_features: ProtocolFeatures | None = None,
    ) -> None: ...

class SupportedMessage(_MessageType):
    opcode: int
    name: str
    cql_versions: Incomplete
    options: Incomplete
    def __init__(self, cql_versions, options) -> None: ...
    @classmethod
    def recv_body(cls, f, *args): ...

_VALUES_FLAG: int
_SKIP_METADATA_FLAG: int
_PAGE_SIZE_FLAG: int
_WITH_PAGING_STATE_FLAG: int
_WITH_SERIAL_CONSISTENCY_FLAG: int
_PROTOCOL_TIMESTAMP_FLAG: int
_NAMES_FOR_VALUES_FLAG: int
_WITH_KEYSPACE_FLAG: int
_PREPARED_WITH_KEYSPACE_FLAG: int
_PAGE_SIZE_BYTES_FLAG: int
_PAGING_OPTIONS_FLAG: int

class _QueryMessage(_MessageType):
    query_params: Sequence[_WireValue] | None
    consistency_level: int
    serial_consistency_level: int | None
    fetch_size: int | None
    paging_state: bytes | None
    timestamp: int | None
    skip_meta: Incomplete
    keyspace: Incomplete
    def __init__(
        self,
        query_params: Sequence[_WireValue] | None,
        consistency_level: int,
        serial_consistency_level: int | None = None,
        fetch_size: int | None = None,
        paging_state: bytes | None = None,
        timestamp: int | None = None,
        skip_meta: bool = False,
        continuous_paging_options: ContinuousPagingOptions | None = None,
        keyspace=None,
    ) -> None: ...
    def _should_skip_metadata(self, protocol_version, protocol_features): ...
    def _write_query_params(self, f, protocol_version, protocol_features=None) -> None: ...
    def _write_paging_options(self, f, paging_options, protocol_version) -> None: ...

class QueryMessage(_QueryMessage):
    opcode: int
    name: str
    query: str
    def __init__(
        self,
        query: str,
        consistency_level: int,
        serial_consistency_level: int | None = None,
        fetch_size: int | None = None,
        paging_state: bytes | None = None,
        timestamp: int | None = None,
        continuous_paging_options: ContinuousPagingOptions | None = None,
        keyspace: str | None = None,
        query_params: Sequence[_WireValue] | None = None,
    ) -> None: ...
    def send_body(
        self,
        f: _Writer,
        protocol_version: int,
        protocol_features: ProtocolFeatures | None = None,
    ) -> None: ...

def _metadata_id_negotiated(protocol_version, protocol_features): ...

class ExecuteMessage(_QueryMessage):
    opcode: int
    name: str
    query_id: bytes | None
    result_metadata_id: bytes | None
    tablet_version_block: int | None
    def __init__(
        self,
        query_id: bytes,
        query_params: Sequence[_WireValue] | None,
        consistency_level: int,
        serial_consistency_level: int | None = None,
        fetch_size: int | None = None,
        paging_state: bytes | None = None,
        timestamp: int | None = None,
        skip_meta: bool = False,
        continuous_paging_options: ContinuousPagingOptions | None = None,
        result_metadata_id: bytes | None = None,
        tablet_version_block: int | None = None,
    ) -> None: ...
    def _should_skip_metadata(self, protocol_version, protocol_features): ...
    def _write_query_params(self, f, protocol_version, protocol_features=None) -> None: ...
    def send_body(
        self,
        f: _Writer,
        protocol_version: int,
        protocol_features: ProtocolFeatures | None = None,
    ) -> None: ...

CUSTOM_TYPE: Incomplete
RESULT_KIND_VOID: int
RESULT_KIND_ROWS: int
RESULT_KIND_SET_KEYSPACE: int
RESULT_KIND_PREPARED: int
RESULT_KIND_SCHEMA_CHANGE: int

class ResultMessage(_MessageType):
    opcode: int
    name: str
    kind: int
    results: Incomplete
    paging_state: bytes | None
    type_codes: Incomplete
    _cqltypes_by_code: Incomplete
    _FLAGS_GLOBAL_TABLES_SPEC: int
    _HAS_MORE_PAGES_FLAG: int
    _NO_METADATA_FLAG: int
    _CONTINUOUS_PAGING_FLAG: int
    _CONTINUOUS_PAGING_LAST_FLAG: int
    _METADATA_ID_FLAG: int
    column_names: Sequence[str] | None
    column_types: Sequence[type[_CassandraType]] | None
    parsed_rows: Incomplete
    continuous_paging_seq: int | None
    continuous_paging_last: bool | None
    new_keyspace: str | None
    column_metadata: Sequence[ColumnMetadata] | None
    query_id: bytes | None
    bind_metadata: Sequence[ColumnMetadata] | None
    pk_indexes: Sequence[int] | None
    schema_change_event: Incomplete
    is_lwt: bool
    def __init__(self, kind: int) -> None: ...
    def recv(
        self,
        f,
        protocol_version,
        protocol_features,
        user_type_map,
        result_metadata,
        column_encryption_policy,
    ) -> None: ...
    @classmethod
    def recv_body(
        cls,
        f,
        protocol_version,
        protocol_features,
        user_type_map,
        result_metadata,
        column_encryption_policy,
    ): ...
    def recv_results_rows(self, f, protocol_version, user_type_map, result_metadata, column_encryption_policy): ...
    result_metadata_id: bytes | None
    def recv_results_prepared(self, f, protocol_version, protocol_features, user_type_map) -> None: ...
    def recv_results_metadata(self, f, user_type_map) -> None: ...
    def recv_prepared_metadata(self, f, protocol_version, protocol_features, user_type_map) -> None: ...
    def recv_results_schema_change(self, f, protocol_version) -> None: ...
    @classmethod
    def read_type(cls, f, user_type_map): ...
    @staticmethod
    def recv_row(f: _Reader, colcount: int) -> list[bytes | None]: ...

class PrepareMessage(_MessageType):
    opcode: int
    name: str
    query: str
    keyspace: Incomplete
    def __init__(self, query: str, keyspace: str | None = None) -> None: ...
    def send_body(
        self,
        f: _Writer,
        protocol_version: int,
        protocol_features: ProtocolFeatures | None = None,
    ) -> None: ...

class BatchMessage(_MessageType):
    opcode: int
    name: str
    batch_type: BatchType
    queries: Sequence[tuple[bool, str | bytes, Sequence[_WireValue]]]
    consistency_level: int
    serial_consistency_level: int | None
    timestamp: int | None
    keyspace: Incomplete
    def __init__(
        self,
        batch_type: BatchType,
        queries: Sequence[tuple[bool, str | bytes, Sequence[_WireValue]]],
        consistency_level: int,
        serial_consistency_level: int | None = None,
        timestamp: int | None = None,
        keyspace: str | None = None,
    ) -> None: ...
    def send_body(
        self,
        f: _Writer,
        protocol_version: int,
        protocol_features: ProtocolFeatures | None = None,
    ) -> None: ...

known_event_types: Incomplete

class RegisterMessage(_MessageType):
    opcode: int
    name: str
    event_list: Incomplete
    def __init__(self, event_list) -> None: ...
    def send_body(
        self,
        f: _Writer,
        protocol_version: int,
        protocol_features: ProtocolFeatures | None = None,
    ) -> None: ...

class EventMessage(_MessageType):
    opcode: int
    name: str
    event_type: Incomplete
    event_args: Incomplete
    def __init__(self, event_type, event_args) -> None: ...
    @classmethod
    def recv_body(cls, f, protocol_version, *args): ...
    @classmethod
    def recv_client_routes_change(cls, f, protocol_version): ...
    @classmethod
    def recv_topology_change(cls, f, protocol_version): ...
    @classmethod
    def recv_status_change(cls, f, protocol_version): ...
    @classmethod
    def recv_schema_change(cls, f, protocol_version): ...

class ReviseRequestMessage(_MessageType):
    class RevisionType:
        PAGING_CANCEL: int
        PAGING_BACKPRESSURE: int
    opcode: int
    name: str
    op_type: Incomplete
    op_id: Incomplete
    next_pages: Incomplete
    def __init__(self, op_type, op_id, next_pages: int = 0) -> None: ...
    def send_body(
        self,
        f: _Writer,
        protocol_version: int,
        protocol_features: ProtocolFeatures | None = None,
    ) -> None: ...

class _ProtocolHandler:
    message_types_by_opcode: Incomplete
    column_encryption_policy: Incomplete
    @classmethod
    def encode_message(
        cls,
        msg,
        stream_id,
        protocol_version,
        compressor,
        allow_beta_protocol_version,
        protocol_features,
    ): ...
    @staticmethod
    def _write_header(f, version, flags, stream_id, opcode, length) -> None: ...
    @classmethod
    def decode_message(
        cls,
        protocol_version,
        protocol_features,
        user_type_map,
        stream_id,
        flags,
        opcode,
        body,
        decompressor,
        result_metadata,
    ): ...

def cython_protocol_handler(colparser): ...

ProtocolHandler: Incomplete
LazyProtocolHandler: Incomplete
ProtocolHandler = _ProtocolHandler
NumpyProtocolHandler: type[_ProtocolHandler]

def __getattr__(name): ...
def __dir__(): ...
def read_byte(f: _Reader) -> int: ...
def write_byte(f: _Writer, b: int) -> None: ...
def read_int(f: _Reader) -> int: ...
def read_uint_le(f: _Reader, size: int = 4) -> int: ...
def write_uint_le(f: _Writer, i: int, size: int = 4) -> None: ...
def write_int(f: _Writer, i: int) -> None: ...
def write_uint(f: _Writer, i: int) -> None: ...
def write_long(f: _Writer, i: int) -> None: ...
def read_short(f: _Reader) -> int: ...
def write_short(f: _Writer, s: int) -> None: ...
def read_consistency_level(f: _Reader) -> int: ...
def write_consistency_level(f: _Writer, cl: int) -> None: ...
def read_string(f: _Reader) -> str: ...
def read_binary_string(f: _Reader) -> bytes: ...
def write_string(f: _Writer, s: str | bytes) -> None: ...
def read_binary_longstring(f: _Reader) -> bytes: ...
def read_longstring(f: _Reader) -> str: ...
def write_longstring(f: _Writer, s: str | bytes) -> None: ...
def read_stringlist(f: _Reader) -> list[str]: ...
def write_stringlist(f: _Writer, stringlist: Sequence[str | bytes]) -> None: ...
def read_stringmap(f: _Reader) -> dict[str, str]: ...
def write_stringmap(f: _Writer, strmap: Mapping[str, str | bytes]) -> None: ...
def read_bytesmap(f: _Reader) -> dict[str, bytes | None]: ...
def write_bytesmap(f: _Writer, bytesmap: Mapping[str, bytes | None]) -> None: ...
def read_stringmultimap(f: _Reader) -> dict[str, list[str]]: ...
def write_stringmultimap(f: _Writer, strmmap: Mapping[str, Sequence[str | bytes]]) -> None: ...
def read_error_code_map(f: _Reader) -> dict[str, int]: ...
def read_value(f: _Reader) -> bytes | None: ...
def write_value(f: _Writer, v: _WireValue) -> None: ...
def read_inet_addr_only(f: _Reader) -> str: ...
def read_inet(f: _Reader) -> tuple[str, int]: ...
def write_inet(f: _Writer, addrtuple: tuple[str, int]) -> None: ...

__test__: dict[str, object]
