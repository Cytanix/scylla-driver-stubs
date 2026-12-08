# SPDX-License-Identifier: Apache-2.0
#
# Copyright DataStax, Inc.
# Copyright (C) 2026 Cytanix Ltd. (original stub contributions only)
#
# Modified by Cytanix Ltd. for scylla-driver-stubs as typing-only declarations.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/__init__.py

import logging
from _typeshed import Incomplete
from enum import Enum

class NullHandler(logging.Handler):
    def emit(self, record) -> None: ...

__version_info__: Incomplete
__version__: Incomplete

class ConsistencyLevel:
    name_to_value: dict[str, int]
    value_to_name: dict[int, str]
    ANY: int
    ONE: int
    TWO: int
    THREE: int
    QUORUM: int
    ALL: int
    LOCAL_QUORUM: int
    EACH_QUORUM: int
    SERIAL: int
    LOCAL_SERIAL: int
    LOCAL_ONE: int
    @staticmethod
    def is_serial(cl: int) -> bool: ...

def consistency_value_to_name(value: int | None) -> str: ...

class ProtocolVersion:
    V3: int
    V4: int
    V5: int
    V6: int
    DSE_V1: int
    DSE_V2: int
    SUPPORTED_VERSIONS: Incomplete
    BETA_VERSIONS: Incomplete
    MIN_SUPPORTED: Incomplete
    MAX_SUPPORTED: Incomplete
    @classmethod
    def get_lower_supported(cls, previous_version): ...
    @classmethod
    def uses_int_query_flags(cls, version): ...
    @classmethod
    def uses_prepare_flags(cls, version): ...
    @classmethod
    def uses_prepared_metadata(cls, version): ...
    @classmethod
    def uses_error_code_map(cls, version): ...
    @classmethod
    def uses_keyspace_flag(cls, version): ...
    @classmethod
    def has_checksumming_support(cls, version): ...

class WriteType:
    name_to_value: dict[str, int]
    value_to_name: dict[int, str]
    SIMPLE: int
    BATCH: int
    UNLOGGED_BATCH: int
    COUNTER: int
    BATCH_LOG: int
    CAS: int
    VIEW: int
    CDC: int

class SchemaChangeType:
    DROPPED: str
    CREATED: str
    UPDATED: str

class SchemaTargetType:
    KEYSPACE: str
    TABLE: str
    TYPE: str
    FUNCTION: str
    AGGREGATE: str

class SignatureDescriptor:
    name: Incomplete
    argument_types: Incomplete
    def __init__(self, name, argument_types) -> None: ...
    @property
    def signature(self): ...
    @staticmethod
    def format_signature(name, argument_types): ...
    def __repr__(self) -> str: ...

class UserFunctionDescriptor(SignatureDescriptor):
    name: Incomplete
    argument_types: Incomplete

class UserAggregateDescriptor(SignatureDescriptor):
    name: Incomplete
    argument_types: Incomplete

class DriverException(Exception): ...
class RequestExecutionException(DriverException): ...

class Unavailable(RequestExecutionException):
    consistency: Incomplete
    required_replicas: Incomplete
    alive_replicas: Incomplete
    def __init__(self, summary_message, consistency=None, required_replicas=None, alive_replicas=None) -> None: ...

class Timeout(RequestExecutionException):
    consistency: Incomplete
    required_responses: Incomplete
    received_responses: Incomplete
    def __init__(self, summary_message, consistency=None, required_responses=None, received_responses=None, **kwargs) -> None: ...

class ReadTimeout(Timeout):
    data_retrieved: Incomplete
    def __init__(self, message, data_retrieved=None, **kwargs) -> None: ...

class WriteTimeout(Timeout):
    write_type: Incomplete
    def __init__(self, message, write_type=None, **kwargs) -> None: ...

class CDCWriteFailure(RequestExecutionException):
    def __init__(self, message) -> None: ...

class CoordinationFailure(RequestExecutionException):
    consistency: Incomplete
    required_responses: Incomplete
    received_responses: Incomplete
    failures: Incomplete
    error_code_map: Incomplete
    def __init__(self, summary_message, consistency=None, required_responses=None, received_responses=None, failures=None, error_code_map=None) -> None: ...

class ReadFailure(CoordinationFailure):
    data_retrieved: Incomplete
    def __init__(self, message, data_retrieved=None, **kwargs) -> None: ...

class WriteFailure(CoordinationFailure):
    write_type: Incomplete
    def __init__(self, message, write_type=None, **kwargs) -> None: ...

class FunctionFailure(RequestExecutionException):
    keyspace: Incomplete
    function: Incomplete
    arg_types: Incomplete
    def __init__(self, summary_message, keyspace, function, arg_types) -> None: ...

class RequestValidationException(DriverException): ...
class ConfigurationException(RequestValidationException): ...

class AlreadyExists(ConfigurationException):
    keyspace: Incomplete
    table: Incomplete
    def __init__(self, keyspace=None, table=None) -> None: ...

class InvalidRequest(RequestValidationException): ...
class Unauthorized(RequestValidationException): ...
class AuthenticationFailed(DriverException): ...

class OperationTimedOut(DriverException):
    errors: Incomplete
    last_host: Incomplete
    timeout: Incomplete
    in_flight: Incomplete
    def __init__(self, errors=None, last_host=None, timeout=None, in_flight=None) -> None: ...

class UnsupportedOperation(DriverException): ...
class UnresolvableContactPoints(DriverException): ...

class OperationType(Enum):
    Read = 0
    Write = 1

class RateLimitReached(ConfigurationException):
    op_type: Incomplete
    rejected_by_coordinator: bool
    def __init__(self, op_type=None, rejected_by_coordinator: bool = False) -> None: ...

class DependencyException(Exception):
    excs: Incomplete
    def __init__(self, msg, excs=[]) -> None: ...
