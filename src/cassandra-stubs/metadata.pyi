# SPDX-License-Identifier: Apache-2.0
#
# Copyright DataStax, Inc.
# Copyright (C) 2026 Cytanix Ltd. (original stub contributions only)
#
# Modified by Cytanix Ltd. for scylla-driver-stubs as typing-only declarations.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/metadata.py

from collections.abc import Iterable, Mapping, Sequence
from uuid import UUID
from _typeshed import Incomplete
from cassandra import (
    ConsistencyLevel as ConsistencyLevel,
    InvalidRequest as InvalidRequest,
    SignatureDescriptor as SignatureDescriptor,
    Unauthorized as Unauthorized,
)
from cassandra.connection import EndPoint as EndPoint
from cassandra.encoder import Encoder as Encoder
from cassandra.marshal import varint_unpack as varint_unpack
from cassandra.murmur3 import murmur3 as murmur3
from cassandra.pool import Host, HostDistance as HostDistance
from cassandra.protocol import QueryMessage as QueryMessage
from cassandra.query import bind_params as bind_params, dict_factory as dict_factory
from cassandra.tablets import Tablets as Tablets
from cassandra.util import (
    OrderedDict as OrderedDict,
    Version as Version,
    maybe_add_timeout_to_query as maybe_add_timeout_to_query,
)
from collections.abc import Generator
from enum import Enum

log: Incomplete
cql_keywords: Incomplete
cql_keywords_unreserved: Incomplete
cql_keywords_reserved: Incomplete
_encoder: Incomplete

class Metadata:
    cluster_name: str | None
    keyspaces: dict[str, KeyspaceMetadata]
    partitioner: str | None
    token_map: TokenMap | None
    dbaas: bool
    _hosts: Incomplete
    _host_id_by_endpoint: Incomplete
    _hosts_lock: Incomplete
    _tablets: Incomplete
    def __init__(self) -> None: ...
    def export_schema_as_string(self) -> str: ...
    def refresh(
        self,
        connection,
        timeout,
        target_type=None,
        change_type=None,
        fetch_size=None,
        metadata_request_timeout=None,
        **kwargs,
    ) -> None: ...
    def _rebuild_all(self, parser) -> None: ...
    def _update_keyspace(self, keyspace_meta, new_user_types=None) -> None: ...
    def _drop_keyspace(self, keyspace) -> None: ...
    def _update_table(self, meta) -> None: ...
    def _drop_table(self, keyspace, table) -> None: ...
    def _update_type(self, type_meta) -> None: ...
    def _drop_type(self, keyspace, type) -> None: ...
    def _update_function(self, function_meta) -> None: ...
    def _drop_function(self, keyspace, function) -> None: ...
    def _update_aggregate(self, aggregate_meta) -> None: ...
    def _drop_aggregate(self, keyspace, aggregate) -> None: ...
    def _table_removed(self, keyspace, table) -> None: ...
    def _keyspace_added(self, ksname) -> None: ...
    def _keyspace_updated(self, ksname) -> None: ...
    def _keyspace_removed(self, ksname) -> None: ...
    def rebuild_token_map(self, partitioner, token_map) -> None: ...
    def get_replicas(self, keyspace: str, key: bytes) -> list[Host]: ...
    def can_support_partitioner(self) -> bool: ...
    def add_or_return_host(self, host): ...
    def _add_or_replace_host(self, host, allow_replace: bool = True): ...
    def replace_host_endpoint(self, old_host, replacement) -> None: ...
    def replace_host_endpoints(self, replacements) -> None: ...
    def _update_host_location(self, host, datacenter, rack): ...
    def remove_host(self, host): ...
    def remove_host_by_host_id(self, host_id, endpoint=None): ...
    def update_host(self, host, old_endpoint) -> None: ...
    def get_host(self, endpoint_or_address: EndPoint | str, port: int | None = None) -> Host | None: ...
    def get_host_by_host_id(self, host_id: UUID) -> Host | None: ...
    def _get_host_by_address(self, address, port=None): ...
    def all_hosts(self) -> list[Host]: ...
    def all_hosts_items(self) -> list[tuple[UUID, Host]]: ...

REPLICATION_STRATEGY_CLASS_PREFIX: str

def trim_if_startswith(s, prefix): ...

_replication_strategies: Incomplete

class ReplicationStrategyTypeType(type):
    def __new__(metacls, name, bases, dct): ...

class _ReplicationStrategy(metaclass=ReplicationStrategyTypeType):
    name: str
    options_map: Incomplete
    @classmethod
    def create(cls, strategy_class, options_map): ...
    def make_token_replica_map(
        self,
        token_to_host_owner: Mapping[Token, Host],
        ring: Sequence[Token],
    ) -> dict[Token, list[Host]]: ...
    def export_for_schema(self) -> str: ...
ReplicationStrategy = _ReplicationStrategy

class _UnknownStrategyBuilder:
    name: Incomplete
    def __init__(self, name) -> None: ...
    def __call__(self, options_map): ...

class _UnknownStrategy(ReplicationStrategy):
    name: Incomplete
    options_map: Incomplete
    def __init__(self, name, options_map) -> None: ...
    def __eq__(self, other): ...
    def export_for_schema(self): ...
    def make_token_replica_map(self, token_to_host_owner, ring): ...

class ReplicationFactor:
    all_replicas: Incomplete
    full_replicas: Incomplete
    transient_replicas: Incomplete
    def __init__(self, all_replicas, transient_replicas=None) -> None: ...
    @staticmethod
    def create(rf): ...
    def __str__(self) -> str: ...
    def __eq__(self, other): ...

class SimpleStrategy(ReplicationStrategy):
    replication_factor_info: Incomplete
    @property
    def replication_factor(self): ...
    def __init__(self, options_map) -> None: ...
    def make_token_replica_map(self, token_to_host_owner, ring): ...
    def export_for_schema(self): ...
    def __eq__(self, other): ...

class NetworkTopologyStrategy(ReplicationStrategy):
    dc_replication_factors_info: Incomplete
    dc_replication_factors: Incomplete
    def __init__(self, dc_replication_factors) -> None: ...
    def make_token_replica_map(self, token_to_host_owner, ring): ...
    def export_for_schema(self): ...
    def __eq__(self, other): ...

class LocalStrategy(ReplicationStrategy):
    def __init__(self, options_map) -> None: ...
    def make_token_replica_map(self, token_to_host_owner, ring): ...
    def export_for_schema(self): ...
    def __eq__(self, other): ...

class _ConsistencyMode(Enum):
    EVENTUAL = 'eventual'
    LOCAL = 'local'
    GLOBAL = 'global'

def _consistency_mode_from_string(value: str | None) -> _ConsistencyMode: ...

class KeyspaceMetadata:
    name: str
    durable_writes: bool
    replication_strategy: ReplicationStrategy | None
    tables: dict[str, TableMetadata]
    indexes: dict[str, IndexMetadata]
    user_types: dict[str, UserType]
    functions: dict[str, Function]
    aggregates: dict[str, Aggregate]
    views: dict[str, MaterializedViewMetadata]
    virtual: bool
    graph_engine: str | None
    _consistency_mode: Incomplete
    _exc_info: Incomplete
    def __init__(self, name, durable_writes, strategy_class, strategy_options, graph_engine=None) -> None: ...
    @property
    def is_graph_enabled(self) -> bool: ...
    def export_as_string(self) -> str: ...
    def as_cql_query(self) -> str: ...
    def user_type_strings(self): ...
    def resolve_user_types(self, key, user_types, user_type_strings) -> None: ...
    def _add_table_metadata(self, table_metadata) -> None: ...
    def _drop_table_metadata(self, table_name) -> None: ...
    def _add_view_metadata(self, view_metadata) -> None: ...

class UserType:
    keyspace: Incomplete
    name: Incomplete
    field_names: Incomplete
    field_types: Incomplete
    def __init__(self, keyspace, name, field_names, field_types) -> None: ...
    def as_cql_query(self, formatted: bool = False) -> str: ...
    def export_as_string(self) -> str: ...

class Aggregate:
    keyspace: Incomplete
    name: Incomplete
    argument_types: Incomplete
    final_func: Incomplete
    initial_condition: Incomplete
    return_type: Incomplete
    state_func: Incomplete
    state_type: Incomplete
    deterministic: Incomplete
    def __init__(
        self,
        keyspace,
        name,
        argument_types,
        state_func,
        state_type,
        final_func,
        initial_condition,
        return_type,
        deterministic,
    ) -> None: ...
    def as_cql_query(self, formatted: bool = False) -> str: ...
    def export_as_string(self) -> str: ...
    @property
    def signature(self): ...

class Function:
    keyspace: Incomplete
    name: Incomplete
    argument_types: Incomplete
    argument_names: Incomplete
    return_type: Incomplete
    language: Incomplete
    body: Incomplete
    called_on_null_input: Incomplete
    deterministic: Incomplete
    monotonic: Incomplete
    monotonic_on: Incomplete
    def __init__(
        self,
        keyspace,
        name,
        argument_types,
        argument_names,
        return_type,
        language,
        body,
        called_on_null_input,
        deterministic,
        monotonic,
        monotonic_on,
    ) -> None: ...
    def as_cql_query(self, formatted: bool = False) -> str: ...
    def export_as_string(self) -> str: ...
    @property
    def signature(self): ...

class TableMetadata:
    keyspace_name: str
    name: str
    partition_key: list[ColumnMetadata]
    clustering_key: list[ColumnMetadata]
    @property
    def primary_key(self) -> list[ColumnMetadata]: ...
    columns: dict[str, ColumnMetadata]
    indexes: dict[str, IndexMetadata]
    is_compact_storage: bool
    options: dict[str, object]
    compaction_options: Incomplete
    triggers: dict[str, TriggerMetadata]
    views: dict[str, MaterializedViewMetadata]
    _exc_info: Incomplete
    virtual: bool
    @property
    def is_cql_compatible(self) -> bool: ...
    extensions: Incomplete
    comparator: Incomplete
    def __init__(
        self,
        keyspace_name,
        name,
        partition_key=None,
        clustering_key=None,
        columns=None,
        triggers=None,
        options=None,
        virtual: bool = False,
    ) -> None: ...
    def export_as_string(self) -> str: ...
    def _all_as_cql(self): ...
    def as_cql_query(self, formatted: bool = False) -> str: ...
    @classmethod
    def _property_string(cls, formatted, clustering_key, options_map, is_compact_storage: bool = False): ...
    @classmethod
    def _make_option_strings(cls, options_map): ...

class TableMetadataV3(TableMetadata):
    compaction_options: Incomplete
    option_maps: Incomplete
    @property
    def is_cql_compatible(self) -> bool: ...
    @classmethod
    def _make_option_strings(cls, options_map): ...

class TableMetadataDSE68(TableMetadataV3):
    vertex: Incomplete
    edge: Incomplete
    def as_cql_query(self, formatted: bool = False) -> str: ...
    @staticmethod
    def _export_edge_as_cql(label_name, partition_keys, clustering_columns, keyword): ...

class TableExtensionInterface:
    @classmethod
    def after_table_cql(cls, ext_key, ext_blob) -> None: ...

class _RegisteredExtensionType(type):
    _extension_registry: Incomplete
    def __new__(mcs, name, bases, dct): ...

class RegisteredTableExtension(TableExtensionInterface, metaclass=_RegisteredExtensionType):
    name: Incomplete

def protect_name(name: str) -> str: ...
def protect_names(names: Iterable[str]) -> list[str]: ...
def protect_value(value): ...

valid_cql3_word_re: Incomplete

def is_valid_name(name: str) -> bool: ...
def maybe_escape_name(name: str) -> str: ...
def escape_name(name: str) -> str: ...

class ColumnMetadata:
    table: TableMetadata
    name: str
    cql_type: str
    is_static: bool
    is_reversed: bool
    _cass_type: Incomplete
    def __init__(
        self,
        table_metadata,
        column_name,
        cql_type,
        is_static: bool = False,
        is_reversed: bool = False,
    ) -> None: ...
    def __str__(self) -> str: ...

class IndexMetadata:
    keyspace_name: Incomplete
    table_name: Incomplete
    name: Incomplete
    kind: Incomplete
    index_options: Incomplete
    def __init__(self, keyspace_name, table_name, index_name, kind, index_options) -> None: ...
    def as_cql_query(self) -> str: ...
    def export_as_string(self) -> str: ...

class TokenMap:
    token_class: Incomplete
    token_to_host_owner: Incomplete
    tokens_to_hosts_by_ks: Incomplete
    ring: Incomplete
    _metadata: Incomplete
    _rebuild_lock: Incomplete
    def __init__(self, token_class, token_to_host_owner, all_tokens, metadata) -> None: ...
    def rebuild_keyspace(self, keyspace, build_if_absent: bool = False) -> None: ...
    def replica_map_for_keyspace(self, ks_metadata): ...
    def remove_keyspace(self, keyspace) -> None: ...
    def get_replicas(self, keyspace, token): ...

class Token:
    value: Incomplete
    def __init__(self, token) -> None: ...
    @classmethod
    def hash_fn(cls, key): ...
    @classmethod
    def from_key(cls, key): ...
    @classmethod
    def from_string(cls, token_string) -> None: ...
    def __eq__(self, other): ...
    def __lt__(self, other: Token) -> bool: ...
    def __le__(self, other: Token) -> bool: ...
    def __ge__(self, other: Token) -> bool: ...
    def __gt__(self, other: Token) -> bool: ...
    def __hash__(self): ...
    def __repr__(self) -> str: ...
    __str__ = __repr__

MIN_LONG: Incomplete
MAX_LONG: Incomplete

class NoMurmur3(Exception): ...

class HashToken(Token):
    @classmethod
    def from_string(cls, token_string): ...

class Murmur3Token(HashToken):
    @classmethod
    def hash_fn(cls, key): ...
    def __init__(self, token) -> None: ...

class MD5Token(HashToken):
    @classmethod
    def hash_fn(cls, key): ...

class BytesToken(Token):
    @classmethod
    def from_string(cls, token_string): ...

class TriggerMetadata:
    table: Incomplete
    name: Incomplete
    options: Incomplete
    def __init__(self, table_metadata, trigger_name, options=None) -> None: ...
    def as_cql_query(self) -> str: ...
    def export_as_string(self) -> str: ...

class _SchemaParser:
    connection: Incomplete
    timeout: Incomplete
    fetch_size: Incomplete
    metadata_request_timeout: Incomplete
    def __init__(self, connection, timeout, fetch_size, metadata_request_timeout) -> None: ...
    def _handle_results(self, success, result, expected_failures=..., query_msg=None, timeout=None): ...
    def _query_build_row(self, query_string, build_func): ...
    def _query_build_rows(self, query_string, build_func): ...

class SchemaParserV22(_SchemaParser):
    _SELECT_KEYSPACES: str
    _SELECT_COLUMN_FAMILIES: str
    _SELECT_COLUMNS: str
    _SELECT_TRIGGERS: str
    _SELECT_TYPES: str
    _SELECT_FUNCTIONS: str
    _SELECT_AGGREGATES: str
    _table_name_col: str
    _function_agg_arument_type_col: str
    recognized_table_options: Incomplete
    keyspaces_result: Incomplete
    tables_result: Incomplete
    columns_result: Incomplete
    triggers_result: Incomplete
    types_result: Incomplete
    functions_result: Incomplete
    aggregates_result: Incomplete
    keyspace_table_rows: Incomplete
    keyspace_table_col_rows: Incomplete
    keyspace_type_rows: Incomplete
    keyspace_func_rows: Incomplete
    keyspace_agg_rows: Incomplete
    keyspace_table_trigger_rows: Incomplete
    def __init__(self, connection, timeout, fetch_size, metadata_request_timeout) -> None: ...
    def get_all_keyspaces(self) -> Generator[Incomplete]: ...
    def get_table(self, keyspaces, keyspace, table): ...
    def get_type(self, keyspaces, keyspace, type): ...
    def get_types_map(self, keyspaces, keyspace): ...
    def get_function(self, keyspaces, keyspace, function): ...
    def get_aggregate(self, keyspaces, keyspace, aggregate): ...
    def get_keyspace(self, keyspaces, keyspace): ...
    @classmethod
    def _build_keyspace_metadata(cls, row): ...
    @staticmethod
    def _build_keyspace_metadata_internal(row): ...
    @classmethod
    def _build_user_type(cls, usertype_row): ...
    @classmethod
    def _build_function(cls, function_row): ...
    @classmethod
    def _build_aggregate(cls, aggregate_row): ...
    def _build_table_metadata(self, row, col_rows=None, trigger_rows=None): ...
    def _build_table_options(self, row): ...
    @classmethod
    def _build_column_metadata(cls, table_metadata, row): ...
    @staticmethod
    def _build_index_metadata(column_metadata, row): ...
    @staticmethod
    def _build_trigger_metadata(table_metadata, row): ...
    def _query_all(self) -> None: ...
    def _aggregate_results(self) -> None: ...
    @staticmethod
    def _schema_type_to_cql(type_string): ...

class SchemaParserV3(SchemaParserV22):
    _SELECT_KEYSPACES: str
    _SELECT_TABLES: str
    _SELECT_COLUMNS: str
    _SELECT_INDEXES: str
    _SELECT_TRIGGERS: str
    _SELECT_TYPES: str
    _SELECT_FUNCTIONS: str
    _SELECT_AGGREGATES: str
    _SELECT_VIEWS: str
    _SELECT_SCYLLA_KEYSPACES: str
    def _is_not_scylla(self): ...
    _table_name_col: str
    _function_agg_arument_type_col: str
    _table_metadata_class = TableMetadataV3
    recognized_table_options: Incomplete
    indexes_result: Incomplete
    scylla_keyspaces_result: Incomplete
    keyspace_table_index_rows: Incomplete
    keyspace_view_rows: Incomplete
    keyspace_consistency_modes: Incomplete
    def __init__(self, connection, timeout, fetch_size, metadata_request_timeout) -> None: ...
    def _tablets_routing_v2_negotiated(self): ...
    def _query_keyspace_consistency_mode(self, keyspace): ...
    def get_keyspace(self, keyspaces, keyspace): ...
    def get_all_keyspaces(self) -> Generator[Incomplete]: ...
    def get_table(self, keyspaces, keyspace, table): ...
    @staticmethod
    def _build_keyspace_metadata_internal(row): ...
    @staticmethod
    def _build_aggregate(aggregate_row): ...
    def _build_table_metadata(self, row, col_rows=None, trigger_rows=None, index_rows=None, virtual: bool = False): ...
    def _build_table_options(self, row): ...
    def _build_table_columns(
        self,
        meta,
        col_rows,
        compact_static: bool = False,
        is_dense: bool = False,
        virtual: bool = False,
    ): ...
    def _build_view_metadata(self, row, col_rows=None): ...
    @staticmethod
    def _build_column_metadata(table_metadata, row): ...
    @staticmethod
    def _build_index_metadata(table_metadata, row): ...
    @staticmethod
    def _build_trigger_metadata(table_metadata, row): ...
    keyspaces_result: Incomplete
    tables_result: Incomplete
    columns_result: Incomplete
    types_result: Incomplete
    functions_result: Incomplete
    aggregates_result: Incomplete
    views_result: Incomplete
    triggers_result: Incomplete
    def _query_all(self) -> None: ...
    def _aggregate_results(self) -> None: ...
    @staticmethod
    def _schema_type_to_cql(type_string): ...

class SchemaParserDSE60(SchemaParserV3):
    recognized_table_options: Incomplete

class SchemaParserV4(SchemaParserV3):
    recognized_table_options: Incomplete
    _SELECT_VIRTUAL_KEYSPACES: str
    _SELECT_VIRTUAL_TABLES: str
    _SELECT_VIRTUAL_COLUMNS: str
    virtual_keyspaces_rows: Incomplete
    virtual_tables_rows: Incomplete
    virtual_columns_rows: Incomplete
    def __init__(self, connection, timeout, fetch_size, metadata_request_timeout) -> None: ...
    keyspaces_result: Incomplete
    tables_result: Incomplete
    columns_result: Incomplete
    types_result: Incomplete
    functions_result: Incomplete
    aggregates_result: Incomplete
    indexes_result: Incomplete
    views_result: Incomplete
    triggers_result: Incomplete
    virtual_keyspaces_result: Incomplete
    virtual_tables_result: Incomplete
    virtual_columns_result: Incomplete
    def _query_all(self) -> None: ...
    def _aggregate_results(self) -> None: ...
    def get_all_keyspaces(self) -> Generator[Incomplete]: ...
    @staticmethod
    def _build_keyspace_metadata_internal(row): ...

class SchemaParserDSE67(SchemaParserV4):
    recognized_table_options: Incomplete

class SchemaParserDSE68(SchemaParserDSE67):
    _SELECT_VERTICES: str
    _SELECT_EDGES: str
    _table_metadata_class = TableMetadataDSE68
    keyspace_table_vertex_rows: Incomplete
    keyspace_table_edge_rows: Incomplete
    def __init__(self, connection, timeout, fetch_size, metadata_request_timeout) -> None: ...
    def get_all_keyspaces(self) -> Generator[Incomplete]: ...
    def get_table(self, keyspaces, keyspace, table): ...
    @staticmethod
    def _build_keyspace_metadata_internal(row): ...
    def _build_graph_metadata(self, keyspace_meta) -> None: ...
    @staticmethod
    def _build_table_vertex_metadata(row): ...
    @staticmethod
    def _build_table_edge_metadata(keyspace_meta, row): ...
    keyspaces_result: Incomplete
    tables_result: Incomplete
    columns_result: Incomplete
    triggers_result: Incomplete
    types_result: Incomplete
    functions_result: Incomplete
    aggregates_result: Incomplete
    indexes_result: Incomplete
    views_result: Incomplete
    virtual_keyspaces_result: Incomplete
    virtual_tables_result: Incomplete
    virtual_columns_result: Incomplete
    vertices_result: Incomplete
    edges_result: Incomplete
    def _query_all(self) -> None: ...
    def _aggregate_results(self) -> None: ...

class MaterializedViewMetadata:
    keyspace_name: Incomplete
    name: Incomplete
    base_table_name: Incomplete
    partition_key: Incomplete
    clustering_key: Incomplete
    columns: Incomplete
    include_all_columns: Incomplete
    where_clause: Incomplete
    options: Incomplete
    extensions: Incomplete
    def __init__(
        self,
        keyspace_name,
        view_name,
        base_table_name,
        include_all_columns,
        where_clause,
        options,
    ) -> None: ...
    def as_cql_query(self, formatted: bool = False) -> str: ...
    def export_as_string(self) -> str: ...

class VertexMetadata:
    keyspace_name: Incomplete
    table_name: Incomplete
    label_name: Incomplete
    def __init__(self, keyspace_name, table_name, label_name) -> None: ...

class EdgeMetadata:
    keyspace_name: Incomplete
    table_name: Incomplete
    label_name: Incomplete
    from_table: Incomplete
    from_label: Incomplete
    from_partition_key_columns: Incomplete
    from_clustering_columns: Incomplete
    to_table: Incomplete
    to_label: Incomplete
    to_partition_key_columns: Incomplete
    to_clustering_columns: Incomplete
    def __init__(
        self,
        keyspace_name,
        table_name,
        label_name,
        from_table,
        from_label,
        from_partition_key_columns,
        from_clustering_columns,
        to_table,
        to_label,
        to_partition_key_columns,
        to_clustering_columns,
    ) -> None: ...

def _query_column_from_system_local(connection, column_name, timeout, metadata_request_timeout): ...
def get_column_from_system_local(connection, column_name: str, timeout, metadata_request_timeout) -> str: ...
def get_schema_parser(connection, server_version, dse_version, timeout, metadata_request_timeout, fetch_size=None): ...
def _cql_from_cass_type(cass_type): ...

class RLACTableExtension(RegisteredTableExtension):
    name: str
    @classmethod
    def after_table_cql(cls, table_meta, ext_key, ext_blob): ...

NO_VALID_REPLICA: Incomplete

def group_keys_by_replica(session, keyspace, table, keys): ...

class _NodeInfo:
    @staticmethod
    def get_broadcast_rpc_address(row): ...
    @staticmethod
    def get_broadcast_rpc_port(row): ...
    @staticmethod
    def get_broadcast_address(row): ...
    @staticmethod
    def get_broadcast_port(row): ...

__test__: dict[str, object]
