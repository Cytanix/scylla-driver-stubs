# SPDX-License-Identifier: Apache-2.0
#
# Copyright DataStax, Inc.
# Copyright (C) 2026 Cytanix Ltd. (original stub contributions only)
#
# Modified by Cytanix Ltd. for scylla-driver-stubs as typing-only declarations.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/query.py

from collections.abc import Iterable, Iterator, Sequence
from datetime import datetime, timedelta
from typing import Any, ClassVar, Protocol, TypeAlias, TypeVar, type_check_only
from uuid import UUID
from cassandra.cluster import Session
from cassandra.metadata import Metadata
from cassandra.policies import ColumnEncryptionPolicy, RetryPolicy
from cassandra.pool import Host
from cassandra.protocol import ColumnMetadata

import cassandra.encoder
from _typeshed import Incomplete
from cassandra import ConsistencyLevel as ConsistencyLevel, OperationTimedOut as OperationTimedOut
from cassandra.encoder import Encoder as Encoder
from cassandra.marshal import uint16_pack as uint16_pack
from cassandra.policies import ColDesc as ColDesc
from cassandra.protocol import _UNSET_VALUE as _UNSET_VALUE
from cassandra.util import (
    OrderedDict as OrderedDict,
    _sanitize_identifiers as _sanitize_identifiers,
    maybe_add_timeout_to_query as maybe_add_timeout_to_query,
    unix_time_from_uuid1 as unix_time_from_uuid1,
)
from collections.abc import Generator

log: Incomplete
UNSET_VALUE = _UNSET_VALUE
NON_ALPHA_REGEX: Incomplete
START_BADCHAR_REGEX: Incomplete
END_BADCHAR_REGEX: Incomplete
_clean_name_cache: Incomplete

def _clean_column_name(name): ...
def tuple_factory(colnames: Sequence[str], rows: _T) -> _T: ...

class PseudoNamedTupleRow:
    _dict: Incomplete
    _tuple: Incomplete
    def __init__(self, ordered_dict: OrderedDict[str, object]) -> None: ...
    def __getattr__(self, name: str) -> object: ...
    def __getitem__(self, idx: int | slice) -> object: ...
    def __iter__(self) -> Iterator[object]: ...
    def __repr__(self) -> str: ...

def pseudo_namedtuple_factory(
    colnames: Sequence[str],
    rows: Sequence[Sequence[object]],
) -> list[PseudoNamedTupleRow]: ...
def named_tuple_factory(
    colnames: Sequence[str],
    rows: Sequence[Sequence[object]],
) -> Sequence[tuple[object, ...] | PseudoNamedTupleRow]: ...
def dict_factory(colnames: Sequence[str], rows: Sequence[Sequence[_T]]) -> list[dict[str, _T]]: ...
def ordered_dict_factory(colnames: Sequence[str], rows: Sequence[Sequence[_T]]) -> list[OrderedDict[str, _T]]: ...

@type_check_only
class _FetchSizeUnset: ...

FETCH_SIZE_UNSET: _FetchSizeUnset
_FetchSize: TypeAlias = int | None | _FetchSizeUnset

_Parameters: TypeAlias = Sequence[object] | dict[str, Any]
_RoutingKey: TypeAlias = bytes | Sequence[bytes]
_Payload: TypeAlias = dict[str, bytes]
_Row = TypeVar("_Row", covariant=True)
_T = TypeVar("_T")

class _RowFactory(Protocol[_Row]):
    def __call__(self, colnames: Sequence[str], rows: Sequence[Sequence[object]], /) -> Iterable[_Row]: ...

class Statement:
    retry_policy: RetryPolicy | None
    consistency_level: int | None
    fetch_size: _FetchSize
    keyspace: str | None
    table: str | None
    custom_payload: _Payload | None
    is_idempotent: bool
    _serial_consistency_level: Incomplete
    _routing_key: bytes | None
    serial_consistency_level: int | None
    def __init__(
        self,
        retry_policy: RetryPolicy | None=None,
        consistency_level: int | None=None,
        routing_key: _RoutingKey | None=None,
        serial_consistency_level: int | None=None,
        fetch_size: _FetchSize=...,
        keyspace: str | None=None,
        custom_payload: _Payload | None=None,
        is_idempotent: bool = False,
        table: str | None=None,
    ) -> None: ...
    def _key_parts_packed(self, parts) -> Generator[Incomplete]: ...
    def _get_routing_key(self): ...
    def _set_routing_key(self, key) -> None: ...
    def _del_routing_key(self) -> None: ...
    @property
    def routing_key(self) -> bytes | None: ...
    @routing_key.setter
    def routing_key(self, key: _RoutingKey | None) -> None: ...
    @routing_key.deleter
    def routing_key(self) -> None: ...
    def _get_serial_consistency_level(self): ...
    def _set_serial_consistency_level(self, serial_consistency_level) -> None: ...
    def _del_serial_consistency_level(self) -> None: ...
    def is_lwt(self) -> bool: ...

class SimpleStatement(Statement):
    _query_string: Incomplete
    def __init__(
        self,
        query_string: str,
        retry_policy: RetryPolicy | None=None,
        consistency_level: int | None=None,
        routing_key: _RoutingKey | None=None,
        serial_consistency_level: int | None=None,
        fetch_size: _FetchSize=...,
        keyspace: str | None=None,
        custom_payload: _Payload | None=None,
        is_idempotent: bool = False,
    ) -> None: ...
    @property
    def query_string(self) -> str: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...

class PreparedStatement:
    column_metadata: Sequence[ColumnMetadata] | None
    retry_policy: RetryPolicy | None
    consistency_level: int | None
    custom_payload: _Payload | None
    fetch_size: _FetchSize
    keyspace: str | None
    protocol_version: int
    query_id: bytes
    query_string: str
    _result_metadata_and_id: Incomplete
    column_encryption_policy: ColumnEncryptionPolicy | None
    routing_key_indexes: Sequence[int] | None
    _routing_key_index_set: Incomplete
    serial_consistency_level: int | None
    _is_lwt: bool
    _warned_missing_column_metadata: bool
    is_idempotent: bool
    def __init__(
        self,
        column_metadata: Sequence[ColumnMetadata],
        query_id: bytes,
        routing_key_indexes: Sequence[int] | None,
        query: str,
        keyspace: str | None,
        protocol_version: int,
        result_metadata: Sequence[ColumnMetadata] | None,
        result_metadata_id: bytes | None,
        is_lwt: bool = False,
        column_encryption_policy: ColumnEncryptionPolicy | None=None,
    ) -> None: ...
    @property
    def result_metadata_and_id(self) -> tuple[Sequence[ColumnMetadata] | None, bytes | None]: ...
    @property
    def result_metadata(self) -> Sequence[ColumnMetadata] | None: ...
    @property
    def result_metadata_id(self) -> bytes | None: ...
    def update_result_metadata(
        self,
        result_metadata: Sequence[ColumnMetadata] | None,
        result_metadata_id: bytes | None,
    ) -> None: ...
    @classmethod
    def from_message(
        cls,
        query_id: bytes,
        column_metadata: Sequence[ColumnMetadata],
        pk_indexes: Sequence[int] | None,
        cluster_metadata: Metadata,
        query: str,
        prepared_keyspace: str | None,
        protocol_version: int,
        result_metadata: Sequence[ColumnMetadata] | None,
        result_metadata_id: bytes | None,
        is_lwt: bool,
        column_encryption_policy: ColumnEncryptionPolicy | None = None,
    ) -> PreparedStatement: ...
    def bind(self, values: _Parameters | None) -> BoundStatement: ...
    def is_routing_key_index(self, i: int) -> bool: ...
    def is_lwt(self) -> bool: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...

class BoundStatement(Statement):
    prepared_statement: PreparedStatement
    values: list[object]
    retry_policy: RetryPolicy | None
    consistency_level: int | None
    serial_consistency_level: int | None
    fetch_size: _FetchSize
    custom_payload: _Payload | None
    is_idempotent: Incomplete
    keyspace: str | None
    table: str | None
    def __init__(
        self,
        prepared_statement: PreparedStatement,
        retry_policy: RetryPolicy | None=None,
        consistency_level: int | None=None,
        routing_key: _RoutingKey | None=None,
        serial_consistency_level: int | None=None,
        fetch_size: _FetchSize=...,
        keyspace: str | None=None,
        custom_payload: _Payload | None=None,
    ) -> None: ...
    raw_values: Sequence[object]
    def bind(self, values: _Parameters | None) -> BoundStatement: ...
    def _append_unset_value(self) -> None: ...
    _routing_key: bytes | None
    @property  # type: ignore[misc]
    def routing_key(self) -> bytes | None: ...
    def is_lwt(self) -> bool: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...

class BatchType:
    LOGGED: ClassVar[BatchType]
    UNLOGGED: ClassVar[BatchType]
    COUNTER: ClassVar[BatchType]
    name: str
    value: int
    def __init__(self, name: str, value: int) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...

class BatchStatement(Statement):
    batch_type: BatchType
    serial_consistency_level: int | None
    _statements_and_parameters: Incomplete
    _session: Incomplete
    _is_lwt: bool
    def __init__(
        self,
        batch_type: BatchType = ...,
        retry_policy: RetryPolicy | None=None,
        consistency_level: int | None=None,
        serial_consistency_level: int | None=None,
        session: Session | None=None,
        custom_payload: _Payload | None=None,
    ) -> None: ...
    keyspace: str | None
    def clear(self) -> None: ...
    def add(
        self,
        statement: str | Statement | PreparedStatement,
        parameters: _Parameters | None = None,
    ) -> BatchStatement: ...
    def add_all(
        self,
        statements: Iterable[str | Statement | PreparedStatement],
        parameters: Iterable[_Parameters | None],
    ) -> None: ...
    def _add_statement_and_params(self, is_prepared, statement, parameters) -> None: ...
    def _maybe_set_routing_attributes(self, statement) -> None: ...
    custom_payload: _Payload | None
    def _update_custom_payload(self, statement) -> None: ...
    def _update_state(self, statement) -> None: ...
    def is_lwt(self) -> bool: ...
    def __len__(self) -> int: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
ValueSequence = cassandra.encoder.ValueSequence

def bind_params(query: str, params: _Parameters, encoder: Encoder) -> str: ...

class TraceUnavailable(Exception): ...

class QueryTrace:
    trace_id: UUID
    request_type: Incomplete
    duration: timedelta | None
    client: Incomplete
    coordinator: Incomplete
    parameters: Incomplete
    started_at: datetime | None
    events: tuple[TraceEvent, ...] | None
    _session: Incomplete
    _SELECT_SESSIONS_FORMAT: str
    _SELECT_EVENTS_FORMAT: str
    _BASE_RETRY_SLEEP: float
    def __init__(self, trace_id: UUID, session: Session) -> None: ...
    def populate(
        self,
        max_wait: float | None = 2.0,
        wait_for_complete: bool = True,
        query_cl: int | None = None,
    ) -> None: ...
    def _execute(self, query, parameters, time_spent, max_wait): ...
    def __str__(self) -> str: ...

class TraceEvent:
    description: str | None
    datetime: datetime
    source: Incomplete
    source_elapsed: timedelta
    thread_name: str | None
    def __init__(self, description, timeuuid, source, source_elapsed, thread_name) -> None: ...
    def __str__(self) -> str: ...

class HostTargetingStatement:
    __class__: Incomplete
    __dict__: Incomplete
    target_host: Host
    def __init__(self, inner_statement: Statement | PreparedStatement, target_host: Host) -> None: ...

__test__: dict[str, object]
