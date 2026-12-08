# SPDX-License-Identifier: Apache-2.0
#
# Copyright DataStax, Inc.
# Copyright (C) 2026 Cytanix Ltd. (original stub contributions only)
#
# Modified by Cytanix Ltd. for scylla-driver-stubs as typing-only declarations.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/cluster.py

from uuid import UUID
from random import random as random
from cassandra.auth import Authenticator
from cassandra.connection import Connection, EndPointFactory
from cassandra.policies import (
    AddressTranslator,
    ColumnEncryptionPolicy,
    ConvictionPolicy,
    HostStateListener,
    LoadBalancingPolicy,
    ReconnectionPolicy,
    SpeculativeExecutionPolicy,
)
from cassandra.query import Statement, _Parameters, _Payload, _RowFactory
from collections.abc import Callable, Hashable, Iterable, Iterator, Mapping, Sequence, ValuesView
from ssl import SSLContext
from typing import Concatenate, Generic, ParamSpec, Protocol, TypeVar, overload

import enum
import time
import types
from _typeshed import Incomplete
from cassandra import (
    AuthenticationFailed as AuthenticationFailed,
    ConsistencyLevel as ConsistencyLevel,
    DependencyException as DependencyException,
    DriverException as DriverException,
    InvalidRequest as InvalidRequest,
    OperationTimedOut as OperationTimedOut,
    ProtocolVersion as ProtocolVersion,
    SchemaTargetType as SchemaTargetType,
    UnresolvableContactPoints as UnresolvableContactPoints,
    UnsupportedOperation as UnsupportedOperation,
    _lifecycle as _lifecycle,
)
from cassandra.application_info import ApplicationInfoBase as ApplicationInfoBase
from cassandra.auth import PlainTextAuthProvider as PlainTextAuthProvider, _proxy_execute_key as _proxy_execute_key
from cassandra.client_routes import (
    ClientRoutesChangeType as ClientRoutesChangeType,
    ClientRoutesConfig as ClientRoutesConfig,
    _ClientRoutesHandler as _ClientRoutesHandler,
)
from cassandra.connection import (
    ClientRoutesEndPointFactory as ClientRoutesEndPointFactory,
    ConnectionBusy as ConnectionBusy,
    ConnectionException as ConnectionException,
    ConnectionHeartbeat as ConnectionHeartbeat,
    ConnectionSendError as ConnectionSendError,
    ConnectionShutdown as ConnectionShutdown,
    DefaultEndPoint as DefaultEndPoint,
    DefaultEndPointFactory as DefaultEndPointFactory,
    EndPoint as EndPoint,
    ProtocolVersionUnsupported as ProtocolVersionUnsupported,
    SniEndPointFactory as SniEndPointFactory,
    UnixSocketEndPoint as UnixSocketEndPoint,
    locally_supported_compressions as locally_supported_compressions,
)
from cassandra.cqltypes import UserType as UserType, _CassandraType
from cassandra.datastax.graph import (
    GraphOptions as GraphOptions,
    GraphProtocol as GraphProtocol,
    GraphSON1Serializer as GraphSON1Serializer,
    GraphSON2Serializer as GraphSON2Serializer,
    GraphSON3Serializer as GraphSON3Serializer,
    GraphStatement as GraphStatement,
    SimpleGraphStatement as SimpleGraphStatement,
    graph_graphson2_row_factory as graph_graphson2_row_factory,
    graph_graphson3_row_factory as graph_graphson3_row_factory,
    graph_object_row_factory as graph_object_row_factory,
)
from cassandra.datastax.graph.query import _GraphSONContextRowFactory as _GraphSONContextRowFactory
from cassandra.driver_config import DriverConfigReporter as DriverConfigReporter
from cassandra.encoder import Encoder as Encoder
from cassandra.marshal import int64_pack as int64_pack
from cassandra.metadata import (
    Metadata as Metadata,
    Token as Token,
    _NodeInfo as _NodeInfo,
    murmur3 as murmur3,
    protect_name as protect_name,
)
from cassandra.policies import (
    DCAwareRoundRobinPolicy as DCAwareRoundRobinPolicy,
    DefaultLoadBalancingPolicy as DefaultLoadBalancingPolicy,
    ExponentialReconnectionPolicy as ExponentialReconnectionPolicy,
    HostDistance as HostDistance,
    IdentityTranslator as IdentityTranslator,
    NeverRetryPolicy as NeverRetryPolicy,
    NoSpeculativeExecutionPlan as NoSpeculativeExecutionPlan,
    NoSpeculativeExecutionPolicy as NoSpeculativeExecutionPolicy,
    RetryPolicy as RetryPolicy,
    SimpleConvictionPolicy as SimpleConvictionPolicy,
    TokenAwarePolicy as TokenAwarePolicy,
)
from cassandra.pool import (
    Host as Host,
    HostConnection as HostConnection,
    NoConnectionsAvailable as NoConnectionsAvailable,
    _HostReconnectionHandler as _HostReconnectionHandler,
    _ReconnectionHandler as _ReconnectionHandler,
)
from cassandra.protocol import (
    BatchMessage as BatchMessage,
    ErrorMessage as ErrorMessage,
    ExecuteMessage as ExecuteMessage,
    IsBootstrappingErrorMessage as IsBootstrappingErrorMessage,
    OverloadedErrorMessage as OverloadedErrorMessage,
    PrepareMessage as PrepareMessage,
    PreparedQueryNotFound as PreparedQueryNotFound,
    ProtocolException as ProtocolException,
    ProtocolHandler as ProtocolHandler,
    QueryMessage as QueryMessage,
    RESULT_KIND_PREPARED as RESULT_KIND_PREPARED,
    RESULT_KIND_ROWS as RESULT_KIND_ROWS,
    RESULT_KIND_SCHEMA_CHANGE as RESULT_KIND_SCHEMA_CHANGE,
    RESULT_KIND_SET_KEYSPACE as RESULT_KIND_SET_KEYSPACE,
    RESULT_KIND_VOID as RESULT_KIND_VOID,
    ReadTimeoutErrorMessage as ReadTimeoutErrorMessage,
    ResultMessage as ResultMessage,
    ServerError as ServerError,
    TruncateError as TruncateError,
    UnavailableErrorMessage as UnavailableErrorMessage,
    WriteTimeoutErrorMessage as WriteTimeoutErrorMessage,
)
from cassandra.query import (
    BatchStatement as BatchStatement,
    BoundStatement as BoundStatement,
    FETCH_SIZE_UNSET as FETCH_SIZE_UNSET,
    HostTargetingStatement as HostTargetingStatement,
    PreparedStatement as PreparedStatement,
    QueryTrace as QueryTrace,
    SimpleStatement as SimpleStatement,
    TraceUnavailable as TraceUnavailable,
    bind_params as bind_params,
    dict_factory as dict_factory,
    named_tuple_factory as named_tuple_factory,
    tuple_factory as tuple_factory,
)
from cassandra.ssl_session_cache import SSLSessionCache as SSLSessionCache
from cassandra.tablets import (
    Tablet as Tablet,
    choose_tablet_version_block as choose_tablet_version_block,
    random_tablet_version_block as random_tablet_version_block,
)
from cassandra.timestamps import MonotonicTimestampGenerator as MonotonicTimestampGenerator
from cassandra.util import (
    Version as Version,
    WeakSet as WeakSet,
    _resolve_contact_points_to_string_map as _resolve_contact_points_to_string_map,
    maybe_add_timeout_to_query as maybe_add_timeout_to_query,
)
from concurrent.futures import FIRST_COMPLETED as FIRST_COMPLETED, Future
from enum import Enum
from threading import Thread
from typing import Any

def _try_libev_import(): ...
def _try_asyncore_import(): ...
def _try_asyncio_import(): ...
def _connection_reduce_fn(val, import_fn): ...

conn_fns: Incomplete
conn_class: Incomplete
excs: Incomplete
DefaultConnection = conn_class
log: Incomplete
_GRAPH_PAGING_MIN_DSE_VERSION: Incomplete
_NOT_SET: Incomplete

def _cancel_and_notify(future) -> None: ...

class _PoolIntentCompletion:
    __slots__: Incomplete
    _lock: Incomplete
    _owner: Incomplete
    _waiters: Incomplete
    _done: bool
    _outcome_kind: Incomplete
    _outcome: Incomplete
    def __init__(self) -> None: ...
    def claim(self, owner): ...
    def is_owner_pending(self, owner): ...
    def new_waiter(self): ...
    def _complete(self, owner, outcome_kind, outcome=None) -> None: ...
    @staticmethod
    def _set_result(waiters, result) -> None: ...
    @staticmethod
    def _set_exception(waiters, exception) -> None: ...
    @staticmethod
    def _cancel(waiters) -> None: ...
    @classmethod
    def _settle(cls, waiters, outcome_kind, outcome) -> None: ...
    def complete_from_work(self, owner, work_future, successful_result=...) -> None: ...
    def complete_result(self, owner, result) -> None: ...
    def complete_exception(self, owner, exception) -> None: ...

class _PoolIntent:
    __slots__: Incomplete
    host: Incomplete
    pool_lifecycle_token: Incomplete
    distance: Incomplete
    _creation_generation: Incomplete
    _creation_pool: Incomplete
    _completion_owner: Incomplete
    _completion: Incomplete
    completion: Incomplete
    def __init__(self, host, pool_lifecycle_token, completion=None) -> None: ...
    def complete_from_work(self, work_future) -> None: ...
    def complete_success_from_work(self, work_future) -> None: ...
    def new_completion_waiter(self): ...
    def owns_pending_creation(self, generation, pool): ...
    def complete_result(self, result) -> None: ...
    def complete_exception(self, exception) -> None: ...

class NoHostAvailable(Exception):
    errors: Incomplete
    def __init__(self, message, errors) -> None: ...

class SchemaAgreementScope(str, Enum):
    RACK = 'rack'
    DC = 'dc'
    CLUSTER = 'cluster'
    def __new__(cls, value: str) -> SchemaAgreementScope: ...

def _future_completed(future) -> None: ...
def run_in_executor(f): ...

_clusters_for_shutdown: Incomplete
_clusters_for_shutdown_lock: Incomplete
_cluster_scheduler_shutdown_started: bool

def _clear_clusters_for_shutdown_after_fork() -> None: ...
def _register_cluster_shutdown(cluster): ...
def _discard_cluster_shutdown(cluster) -> None: ...
def _shutdown_cluster_schedulers() -> None: ...
def _shutdown_clusters() -> None: ...
def default_lbp_factory(): ...

class ContinuousPagingOptions:
    class PagingUnit:
        BYTES: int
        ROWS: int
    page_unit: Incomplete
    max_pages: Incomplete
    max_pages_per_second: Incomplete
    max_queue_size: Incomplete
    def __init__(
        self,
        page_unit=...,
        max_pages: int = 0,
        max_pages_per_second: int = 0,
        max_queue_size: int = 4,
    ) -> None: ...
    def page_unit_bytes(self): ...

def _addrinfo_or_none(contact_point, port): ...
def _execution_profile_to_string(name): ...

_Row = TypeVar("_Row")
_P = ParamSpec("_P")

class _AuthProvider(Protocol):
    def new_authenticator(self, host: str) -> Authenticator: ...

_Auth = _AuthProvider | Callable[[str], dict[str, str]]
_Query = str | Statement | PreparedStatement | HostTargetingStatement

class ExecutionProfile:
    load_balancing_policy: LoadBalancingPolicy
    retry_policy: RetryPolicy | None
    consistency_level: int
    serial_consistency_level: int | None
    request_timeout: float
    row_factory: _RowFactory[object]
    speculative_execution_policy: SpeculativeExecutionPolicy | None
    continuous_paging_options: ContinuousPagingOptions | None
    _load_balancing_policy_explicit: bool
    _consistency_level_explicit: bool
    def __init__(
        self,
        load_balancing_policy: LoadBalancingPolicy=...,
        retry_policy: RetryPolicy | None=None,
        consistency_level: int=...,
        serial_consistency_level: int | None=None,
        request_timeout: float = 10.0,
        row_factory: _RowFactory[object]=...,
        speculative_execution_policy: SpeculativeExecutionPolicy | None=None,
        continuous_paging_options: ContinuousPagingOptions | None=None,
    ) -> None: ...

_Profile = Hashable | ExecutionProfile

class GraphExecutionProfile(ExecutionProfile):
    graph_options: Incomplete
    def __init__(
        self,
        load_balancing_policy: LoadBalancingPolicy=...,
        retry_policy: RetryPolicy | None=None,
        consistency_level: int=...,
        serial_consistency_level: int | None=None,
        request_timeout: float = 30.0,
        row_factory: _RowFactory[object] | None=None,
        graph_options=None,
        continuous_paging_options: ContinuousPagingOptions | None=...,
    ) -> None: ...

class GraphAnalyticsExecutionProfile(GraphExecutionProfile):
    def __init__(
        self,
        load_balancing_policy: LoadBalancingPolicy | None=None,
        retry_policy: RetryPolicy | None=None,
        consistency_level: int=...,
        serial_consistency_level: int | None=None,
        request_timeout=...,
        row_factory: _RowFactory[object] | None=None,
        graph_options=None,
    ) -> None: ...

class ProfileManager:
    profiles: Incomplete
    pools_allowed: Incomplete
    def __init__(self, pools_allowed: bool = True) -> None: ...
    def _profiles_without_explicit_lbps(self): ...
    def distance(self, host): ...
    def populate(self, cluster, hosts) -> None: ...
    def check_supported(self) -> None: ...
    def on_up(self, host) -> None: ...
    def on_down(self, host) -> None: ...
    def on_add(self, host) -> None: ...
    def on_remove(self, host) -> None: ...
    @property
    def default(self): ...

EXEC_PROFILE_DEFAULT: Incomplete
EXEC_PROFILE_GRAPH_DEFAULT: Incomplete
EXEC_PROFILE_GRAPH_SYSTEM_DEFAULT: Incomplete
EXEC_PROFILE_GRAPH_ANALYTICS_DEFAULT: Incomplete

class ShardAwareOptions:
    disable: Incomplete
    disable_shardaware_port: bool
    def __init__(self, opts=None, disable=None, disable_shardaware_port=None) -> None: ...

class _ConfigMode:
    UNCOMMITTED: int
    LEGACY: int
    PROFILES: int

class ControlConnectionQueryFallback(enum.Enum):
    Disabled = 'Disabled'
    Fallback = 'Fallback'
    SkipPoolCreation = 'SkipPoolCreation'

class Cluster:
    contact_points: Sequence[str | EndPoint] | None
    _contact_points_explicit: Incomplete
    port: int
    cql_version: str | None
    protocol_version: int
    allow_beta_protocol_version: bool
    no_compact: bool
    compression: bool | str | None
    _application_info: ApplicationInfoBase | None
    @property
    def application_info(self) -> ApplicationInfoBase | None: ...
    _auth_provider: Incomplete
    _auth_provider_callable: Incomplete
    @property
    def auth_provider(self) -> _Auth | None: ...
    @auth_provider.setter
    def auth_provider(self, value: _Auth | None) -> None: ...
    _load_balancing_policy: Incomplete
    @property
    def load_balancing_policy(self) -> LoadBalancingPolicy: ...
    @load_balancing_policy.setter
    def load_balancing_policy(self, lbp: LoadBalancingPolicy) -> None: ...
    _config_mode: Incomplete
    @property
    def _default_load_balancing_policy(self): ...
    reconnection_policy: Incomplete
    _default_retry_policy: Incomplete
    @property
    def default_retry_policy(self): ...
    @default_retry_policy.setter
    def default_retry_policy(self, policy) -> None: ...
    conviction_policy_factory = SimpleConvictionPolicy
    address_translator: AddressTranslator | None
    connect_to_remote_hosts: bool
    metrics_enabled: bool
    metrics: Incomplete
    ssl_options: dict[str, object] | None
    ssl_context: SSLContext | None
    sockopts: Sequence[tuple[int, int, int | bytes]] | None
    max_schema_agreement_wait: int
    metadata: Metadata
    connection_class = DefaultConnection
    control_connection_timeout: float
    allow_control_connection_query_fallback: ControlConnectionQueryFallback
    idle_heartbeat_interval: int
    idle_heartbeat_timeout: int
    schema_event_refresh_window: int
    topology_event_refresh_window: int
    status_event_refresh_window: int
    prepare_on_all_hosts: bool
    reprepare_on_up: bool
    connect_timeout: int
    timestamp_generator: Callable[[], int] | None
    driver_config_reporting_enabled: bool
    _session_id: Incomplete
    @property
    def session_id(self): ...
    cloud: Incomplete
    shard_aware_options: Incomplete
    column_encryption_policy: ColumnEncryptionPolicy | None
    metadata_request_timeout: float | None
    @property
    def schema_metadata_enabled(self): ...
    @schema_metadata_enabled.setter
    def schema_metadata_enabled(self, enabled) -> None: ...
    @property
    def schema_metadata_page_size(self): ...
    @schema_metadata_page_size.setter
    def schema_metadata_page_size(self, size) -> None: ...
    @property
    def token_metadata_enabled(self): ...
    @token_metadata_enabled.setter
    def token_metadata_enabled(self, enabled) -> None: ...
    endpoint_factory: EndPointFactory | None
    profile_manager: Incomplete
    sessions: Incomplete
    control_connection: Incomplete
    scheduler: Incomplete
    executor: Incomplete
    is_shutdown: bool
    _is_setup: bool
    _prepared_statements: Incomplete
    _prepared_statement_lock: Incomplete
    _idle_heartbeat: Incomplete
    _ssl_session_cache = _NOT_SET
    _ssl_session_cache_created: Incomplete
    _ssl_session_cache_lock: Incomplete
    _protocol_version_explicit: bool
    _discount_down_events: bool
    _user_types: Incomplete
    _listeners: Incomplete
    _listener_lock: Incomplete
    _client_routes_handler: Incomplete
    _lifecycle: Incomplete
    _lock: Incomplete
    _driver_config_reporter: Incomplete
    def __init__(
        self,
        contact_points: Sequence[str | EndPoint] | None=...,
        port: int = 9042,
        compression: bool | str | None = True,
        auth_provider: _Auth | None=None,
        load_balancing_policy: LoadBalancingPolicy | None=None,
        reconnection_policy: ReconnectionPolicy | None=None,
        default_retry_policy: RetryPolicy | None=None,
        conviction_policy_factory: Callable[[Host], ConvictionPolicy] | None=None,
        metrics_enabled: bool = False,
        connection_class: type[Connection] | None=None,
        ssl_options: dict[str, object] | None=None,
        sockopts: Sequence[tuple[int, int, int | bytes]] | None=None,
        cql_version: str | None=None,
        protocol_version: int=...,
        executor_threads: int = 2,
        max_schema_agreement_wait: int = 10,
        control_connection_timeout: float = 2.0,
        idle_heartbeat_interval: int = 30,
        schema_event_refresh_window: int = 2,
        topology_event_refresh_window: int = 10,
        connect_timeout: int = 5,
        schema_metadata_enabled: bool = True,
        token_metadata_enabled: bool = True,
        schema_metadata_page_size: int = 1000,
        address_translator: AddressTranslator | None=None,
        status_event_refresh_window: int = 2,
        prepare_on_all_hosts: bool = True,
        reprepare_on_up: bool = True,
        execution_profiles: Mapping[Hashable, ExecutionProfile] | None=None,
        allow_beta_protocol_version: bool = False,
        timestamp_generator: Callable[[], int] | None=None,
        idle_heartbeat_timeout: int = 30,
        no_compact: bool = False,
        ssl_context: SSLContext | None=None,
        endpoint_factory: EndPointFactory | None=None,
        cloud=None,
        scylla_cloud=None,
        shard_aware_options=None,
        metadata_request_timeout: float | None = None,
        column_encryption_policy: ColumnEncryptionPolicy | None=None,
        application_info: ApplicationInfoBase | None = None,
        client_routes_config: ClientRoutesConfig | None = None,
        allow_control_connection_query_fallback: ControlConnectionQueryFallback | None = ...,
        driver_config_reporting_enabled: bool = True,
        ssl_session_cache=...,
    ) -> None: ...
    endpoints_resolved: Incomplete
    def _resolve_hostnames(self) -> None: ...
    def _create_thread_pool_executor(self, **kwargs): ...
    def register_user_type(self, keyspace, user_type, klass) -> None: ...
    def add_execution_profile(
        self,
        name: Hashable,
        profile: ExecutionProfile,
        pool_wait_timeout: float | None = 5,
    ) -> None: ...
    @property
    def ssl_session_cache(self): ...
    @ssl_session_cache.setter
    def ssl_session_cache(self, cache) -> None: ...
    def _tls_session_resumption_available(self): ...
    def _report_tls_session_resumption(self) -> None: ...
    def connection_factory(self, endpoint, host_conn=None, *args, **kwargs): ...
    def _make_connection_factory(self, host, *args, **kwargs): ...
    def _make_connection_kwargs(self, endpoint, kwargs_dict): ...
    def protocol_downgrade(self, host_endpoint, previous_version) -> None: ...
    def _populate_hosts(self) -> None: ...
    def connect(self, keyspace: str | None = None, wait_for_all_pools: bool = False) -> Session: ...
    def _set_default_dbaas_consistency(self, session) -> None: ...
    def get_connection_holders(self): ...
    def get_all_pools(self): ...
    def is_shard_aware(self): ...
    def shard_aware_stats(self): ...
    def shutdown(self) -> None: ...
    def _shutdown(self, wait_for_executor) -> None: ...
    def __enter__(self) -> Cluster: ...
    def __exit__(self, *args) -> None: ...
    def _new_session(self, keyspace): ...
    def _session_register_user_types(self, session) -> None: ...
    def _cleanup_failed_on_up_handling(self, host) -> None: ...
    def _is_current_host(self, host): ...
    @_lifecycle.event
    def _on_up_future_completed(self, host, futures, results, lock, finished_future, generation=None) -> None: ...
    def on_up(self, host) -> None: ...
    def _on_up(self, host, generation) -> None: ...
    def _on_up_preparation_failed(self, host, generation) -> None: ...
    def _on_up_prepared(self, host, generation) -> None: ...
    def _start_reconnector(
        self,
        host,
        is_host_addition,
        on_add_reconnection=None,
        start: bool = True,
        down_event_generation=None,
        restart: bool = False,
    ): ...
    @run_in_executor
    @_lifecycle.event
    def on_down_potentially_blocking(
        self,
        host,
        is_host_addition,
        down_event_generation,
        on_add_reconnection=None,
    ) -> None: ...
    @run_in_executor
    def _restart_reconnector(
        self,
        host,
        is_host_addition,
        down_event_generation,
        on_add_reconnection=None,
    ) -> None: ...
    def on_down(
        self,
        host,
        is_host_addition,
        expect_host_to_be_down: bool = False,
        on_add_reconnection=None,
        _pool_failure=None,
    ): ...
    def on_add(
        self,
        host,
        refresh_nodes: bool = True,
        reconcile_pools_on_failure: bool = False,
        set_up_if_ignored: bool = False,
        _retry_callback_errors=None,
    ) -> None: ...
    def _on_add(
        self,
        host,
        generation,
        refresh_nodes: bool = True,
        reconcile_pools_on_failure: bool = False,
        set_up_if_ignored: bool = False,
        on_add_reconnection=None,
        retry_callback_errors=None,
    ) -> None: ...
    def _on_add_preparation_failed(
        self,
        host,
        retry_callback_errors: bool = True,
        generation=None,
        addition_token=None,
    ) -> None: ...
    def _on_add_prepared(
        self,
        host,
        distance,
        reconcile_pools_on_failure,
        set_up_if_ignored,
        on_add_reconnection,
        generation,
        addition_token,
    ): ...
    @_lifecycle.event
    def _finalize_add(
        self,
        host,
        set_up: bool = True,
        generation=None,
        addition_token=None,
        advance_health: bool = True,
    ) -> None: ...
    def _notify_pending_add(self, host, generation): ...
    def on_remove(
        self,
        host,
        trigger_reconciliation: bool = True,
        suppress_callback_errors: bool = False,
        refresh_nodes: bool = True,
    ) -> None: ...
    def _notify_host_removed(
        self,
        host,
        trigger_reconciliation,
        suppress_callback_errors,
        refresh_nodes: bool = True,
    ): ...
    def signal_connection_failure(
        self,
        host,
        connection_exc,
        is_host_addition,
        expect_host_to_be_down: bool = False,
        on_add_reconnection=None,
        _pool_failure=None,
    ): ...
    @_lifecycle.transaction
    def add_host(
        self,
        endpoint,
        datacenter=None,
        rack=None,
        signal: bool = True,
        refresh_nodes: bool = True,
        host_id=None,
        reconcile_pools_on_failure: bool = False,
        replace_existing_id: bool = True,
    ): ...
    def replace_host_endpoint(self, host, endpoint, datacenter=None, rack=None): ...
    @_lifecycle.transaction
    def replace_hosts_endpoints(self, moves): ...
    def _schedule_failed_endpoint_add_retry(self, host) -> None: ...
    def retry_failed_endpoint_add(self, host) -> None: ...
    def _retry_failed_endpoint_add(self, host, generation) -> None: ...
    def remove_host(
        self,
        host,
        trigger_reconciliation: bool = True,
        suppress_callback_errors: bool = False,
        refresh_nodes: bool = True,
    ) -> None: ...
    def register_listener(self, listener) -> None: ...
    def unregister_listener(self, listener) -> None: ...
    @property
    def listeners(self): ...
    def _ensure_core_connections(self) -> None: ...
    @staticmethod
    def _validate_refresh_schema(keyspace, table, usertype, function, aggregate) -> None: ...
    @staticmethod
    def _target_type_from_refresh_args(keyspace, table, usertype, function, aggregate): ...
    def get_control_connection_host(self): ...
    def refresh_schema_metadata(self, max_schema_agreement_wait=None) -> None: ...
    def refresh_keyspace_metadata(self, keyspace, max_schema_agreement_wait=None) -> None: ...
    def refresh_table_metadata(self, keyspace, table, max_schema_agreement_wait=None) -> None: ...
    def refresh_materialized_view_metadata(self, keyspace, view, max_schema_agreement_wait=None) -> None: ...
    def refresh_user_type_metadata(self, keyspace, user_type, max_schema_agreement_wait=None) -> None: ...
    def refresh_user_function_metadata(self, keyspace, function, max_schema_agreement_wait=None) -> None: ...
    def refresh_user_aggregate_metadata(self, keyspace, aggregate, max_schema_agreement_wait=None) -> None: ...
    def refresh_nodes(self, force_token_rebuild: bool = False) -> None: ...
    def set_meta_refresh_enabled(self, enabled) -> None: ...
    @classmethod
    def _send_chunks(cls, connection, host, chunks, set_keyspace: bool = False) -> None: ...
    def _prepare_host(self, host, continuation, failed) -> None: ...
    def _prepare_all_queries(self, host): ...
    def add_prepared(self, query_id, prepared_statement) -> None: ...

class Session:
    cluster: Cluster
    hosts: Incomplete
    keyspace: str | None
    is_shutdown: bool
    session_id: Incomplete
    _row_factory: Incomplete
    @property
    def row_factory(self): ...
    @row_factory.setter
    def row_factory(self, rf) -> None: ...
    _default_timeout: float
    @property
    def default_timeout(self): ...
    @default_timeout.setter
    def default_timeout(self, timeout) -> None: ...
    _default_consistency_level: Incomplete
    @property
    def default_consistency_level(self): ...
    @default_consistency_level.setter
    def default_consistency_level(self, cl) -> None: ...
    _default_serial_consistency_level: Incomplete
    @property
    def default_serial_consistency_level(self): ...
    @default_serial_consistency_level.setter
    def default_serial_consistency_level(self, cl) -> None: ...
    max_trace_wait: float
    default_fetch_size: int | None
    use_client_timestamp: bool
    timestamp_generator: Callable[[], int] | None
    encoder: Incomplete
    client_protocol_handler = ProtocolHandler
    _lock: Incomplete
    _pools: Incomplete
    _pool_generations: Incomplete
    _pool_intents: Incomplete
    _pool_creation_work: Incomplete
    _profile_manager: Incomplete
    _metrics: Incomplete
    _request_init_callbacks: Incomplete
    _graph_paging_available: bool
    _protocol_version: Incomplete
    _initial_connect_futures: Incomplete
    def __init__(self, cluster, hosts, keyspace=None) -> None: ...
    def execute(
        self,
        query: _Query,
        parameters: _Parameters | None = None,
        timeout: float | None = ...,
        trace: bool = False,
        custom_payload: _Payload | None = None,
        execution_profile: _Profile = ...,
        paging_state: bytes | None = None,
        host: Host | None = None,
        execute_as: str | None = None,
    ) -> ResultSet[object]: ...
    def execute_async(
        self,
        query: _Query,
        parameters: _Parameters | None = None,
        trace: bool = False,
        custom_payload: _Payload | None = None,
        timeout: float | None = ...,
        execution_profile: _Profile = ...,
        paging_state: bytes | None = None,
        host: Host | None = None,
        execute_as: str | None = None,
    ) -> ResponseFuture[object]: ...
    def execute_concurrent(
        self,
        statements_and_parameters,
        concurrency: int = 100,
        raise_on_first_error: bool = True,
        results_generator: bool = False,
        execution_profile=...,
    ): ...
    def execute_concurrent_with_args(self, statement, parameters, *args, **kwargs): ...
    def execute_concurrent_async(
        self,
        statements_and_parameters,
        concurrency: int = 100,
        raise_on_first_error: bool = False,
        execution_profile=...,
    ): ...
    def execute_graph(self, query, parameters=None, trace: bool = False, execution_profile=..., execute_as=None): ...
    def execute_graph_async(
        self,
        query,
        parameters=None,
        trace: bool = False,
        execution_profile=...,
        execute_as=None,
    ): ...
    def _maybe_set_graph_paging(self, execution_profile) -> None: ...
    def _resolve_execution_profile_options(self, execution_profile) -> None: ...
    def _transform_params(self, parameters, graph_options): ...
    def _target_analytics_master(self, future) -> None: ...
    def _on_analytics_master_result(self, response, master_future, query_future) -> None: ...
    def _create_response_future(
        self,
        query,
        parameters,
        trace,
        custom_payload,
        timeout,
        execution_profile=...,
        paging_state=None,
        host=None,
    ): ...
    def _compute_tablet_version_block(self, query, routing_key: bytes | None, routing_token: Token | None) -> int: ...
    def get_execution_profile(self, name): ...
    def _maybe_get_execution_profile(self, ep): ...
    def execution_profile_clone_update(self, ep: _Profile, **kwargs: object) -> ExecutionProfile: ...
    def add_request_init_listener(self, fn, *args, **kwargs) -> None: ...
    def remove_request_init_listener(self, fn, *args, **kwargs) -> None: ...
    def _on_request(self, response_future) -> None: ...
    def prepare(
        self,
        query: str,
        custom_payload: _Payload | None = None,
        keyspace: str | None = None,
    ) -> PreparedStatement: ...
    def prepare_on_all_hosts(self, query, excluded_host, keyspace=None) -> None: ...
    def shutdown(self) -> None: ...
    def __enter__(self) -> Session: ...
    def __exit__(self, *args) -> None: ...
    def __del__(self) -> None: ...
    def _pool_state_locked(self, host): ...
    def _pool_matches_host(self, host, pool): ...
    def _pool_intents_locked(self): ...
    def _submit_pool_creation_work(self, completion, fn, *args, **kwargs): ...
    def _pool_creation_work_done(self, completion, work_future) -> None: ...
    def _claim_pool_intent_locked(self, host): ...
    def _owns_pool_generation_locked(self, host, generation, expected_pool, endpoint=...): ...
    def _stale_pool_creation_result_locked(
        self,
        host,
        expected_pool,
        intent,
        distance,
        ignored_intent_is_success: bool = False,
    ): ...
    def _handle_pool_creation_failure(
        self,
        host,
        generation,
        expected_pool,
        intent,
        distance,
        dispatch_failure,
        owning_result,
        endpoint=...,
    ): ...
    def add_or_renew_pool(
        self,
        host,
        is_host_addition,
        on_add_reconnection=None,
        _expected_state=None,
        _expected_intent=...,
        _distance=...,
    ): ...
    def remove_pool(self, host): ...
    def update_created_pools(self, excluded_host=None, hosts=None): ...
    def on_down(self, host): ...
    def on_remove(self, host, trigger_reconciliation: bool = True) -> None: ...
    def set_keyspace(self, keyspace: str) -> None: ...
    def _set_keyspace_for_all_pools(self, keyspace, callback) -> None: ...
    def wait_for_schema_agreement(self, wait_time: float | None = None, scope: SchemaAgreementScope = ...) -> bool: ...
    def _get_schema_mismatches_for_scope(
        self,
        deadline: float,
        scope: SchemaAgreementScope,
    ) -> dict[Any, Any] | None: ...
    def _get_schema_agreement_hosts(self, scope: SchemaAgreementScope) -> tuple[Host, ...]: ...
    def _query_local_schema_version(self, host: Host, query: str, deadline: float) -> Future: ...
    def _schema_agreement_query_timeout(self, remaining: float) -> float: ...
    def user_type_registered(self, keyspace, user_type, klass): ...
    def submit(self, fn, *args, **kwargs): ...
    def get_pool_state(self): ...
    def get_pools(self) -> ValuesView[HostConnection]: ...
    def _validate_set_legacy_config(self, attr_name, value) -> None: ...

class UserTypeDoesNotExist(Exception): ...

class _ControlReconnectionHandler(_ReconnectionHandler):
    _keeps_connection: bool
    control_connection: Incomplete
    _failed_connection: Incomplete
    _is_running: bool
    _run_generation: int
    _reconnect_requested: bool
    _new_failure_detected: bool
    def __init__(self, control_connection, scheduler, schedule) -> None: ...
    def run(self): ...
    def try_reconnect(self): ...
    def on_reconnection(self, connection) -> None: ...
    def on_exception(self, exc, next_delay): ...
    def _release(self, exhausted: bool = False) -> None: ...

def _watch_callback(obj_weakref, method_name, *args, **kwargs) -> None: ...
def _clear_watcher(conn, expiring_weakref) -> None: ...

class ControlConnection:
    _SELECT_PEERS: str
    _SELECT_PEERS_NO_TOKENS_TEMPLATE: str
    _SELECT_LOCAL_COLUMNS: str
    _SELECT_LOCAL: Incomplete
    _SELECT_LOCAL_NO_TOKENS: Incomplete
    _SELECT_LOCAL_NO_TOKENS_RPC_ADDRESS: str
    _SELECT_SCHEMA_PEERS_TEMPLATE: str
    _SELECT_SCHEMA_LOCAL: str
    _SELECT_PEERS_V2: str
    _SELECT_PEERS_NO_TOKENS_V2: str
    _SELECT_SCHEMA_PEERS_V2: str
    _MINIMUM_NATIVE_ADDRESS_DSE_VERSION: Incomplete
    class PeersQueryType:
        PEERS: int
        PEERS_SCHEMA: int
    _is_shutdown: bool
    _timeout: Incomplete
    _protocol_version: Incomplete
    _metadata_request_timeout: Incomplete
    _schema_event_refresh_window: Incomplete
    _topology_event_refresh_window: Incomplete
    _status_event_refresh_window: Incomplete
    _schema_meta_enabled: bool
    _token_meta_enabled: bool
    _schema_meta_page_size: int
    _uses_peers_v2: bool
    _time = time
    _cluster: Incomplete
    _connection: Incomplete
    _lifecycle: Incomplete
    _lock: Incomplete
    _schema_agreement_lock: Incomplete
    _reconnection_handler: Incomplete
    _reconnection_lock: Incomplete
    _reconnection_exhausted_connection: Incomplete
    _reconnect_pending: bool
    _reconnect_requested: bool
    _reconnect_pending_seq: int
    _connection_generation: int
    _event_schedule_times: Incomplete
    _application_query_lock: Incomplete
    _application_keyspace: Incomplete
    _application_sessions: Incomplete
    _application_session_claims: Incomplete
    _application_requests_in_flight: int
    _application_orphaned_requests: Incomplete
    _application_keyspace_change: Incomplete
    _application_internal_keyspace_changes: Incomplete
    _application_keyspace_waiters: Incomplete
    def __init__(
        self,
        cluster,
        timeout,
        schema_event_refresh_window,
        topology_event_refresh_window,
        status_event_refresh_window,
        schema_meta_enabled: bool = True,
        token_meta_enabled: bool = True,
        schema_meta_page_size: int = 1000,
    ) -> None: ...
    def connect(self) -> None: ...
    def _set_new_connection(self, conn) -> None: ...
    def _attach_application_session(self, keyspace, session, changing_keyspace: bool = False): ...
    def _begin_application_keyspace_change(self, connection, request_id, session): ...
    def _finish_application_keyspace_change(self, connection, request_id) -> None: ...
    def _finish_internal_keyspace_change(self, connection, request_id) -> None: ...
    def _discard_application_session(self, session) -> None: ...
    def _begin_application_session_claim(self, session, new_session): ...
    def _finish_application_session_claim(self, session, request_sent) -> None: ...
    def _prune_application_sessions(self) -> None: ...
    def _leftover_application_keyspace(self): ...
    def _current_connection_has_application_orphans(self): ...
    def _get_application_keyspace(self): ...
    def _handle_orphaned_application_response(self, connection, request_id, response) -> None: ...
    def _try_connect_to_hosts(self): ...
    def _reconnect_internal(self): ...
    def _try_connect(self, endpoint): ...
    def reconnect(self) -> None: ...
    def _raise_reconnect_pending(self): ...
    def _clear_reconnect_pending(self, pending_seq) -> None: ...
    def _finish_reconnect(self, pending_seq) -> None: ...
    def _reconnect(self) -> None: ...
    def _submit(self, *args, **kwargs): ...
    def shutdown(self) -> None: ...
    def refresh_schema(self, force: bool = False, **kwargs): ...
    def _refresh_schema(
        self,
        connection,
        preloaded_results=None,
        schema_agreement_wait=None,
        force: bool = False,
        **kwargs,
    ): ...
    def refresh_node_list_and_token_map(self, force_token_rebuild: bool = False): ...
    def _refresh_node_list_and_token_map(
        self,
        connection,
        preloaded_results=None,
        force_token_rebuild: bool = False,
        revision=None,
    ) -> None: ...
    def _bind_stale_candidate(self, connection, prepared, local_row) -> None: ...
    def _apply_node_list_and_token_map(self, connection, prepared, local_row, force_token_rebuild): ...
    @staticmethod
    def _is_valid_peer(row): ...
    def _update_location_info(self, host, datacenter, rack): ...
    def _delay_for_event_type(self, event_type, delay_window): ...
    def _refresh_nodes_if_not_up(self, host) -> None: ...
    def _handle_topology_change(self, event) -> None: ...
    def _handle_status_change(self, event) -> None: ...
    def _handle_client_routes_change(self, event: dict[str, Any]) -> None: ...
    def _handle_client_routes_refresh(self, connection, timeout, change_type, connection_ids, host_ids) -> None: ...
    def _handle_schema_change(self, event) -> None: ...
    def wait_for_schema_agreement(self, connection=None, preloaded_results=None, wait_time=None): ...
    def _wait_for_schema_agreement(self, connection=None, preloaded_results=None, wait_time=None): ...
    def _get_schema_mismatches(self, peers_result, local_result, local_address): ...
    def _get_host_for_connection(self, connection): ...
    def _connection_matches_host(self, connection, host): ...
    def _get_peers_query(self, peers_query_type, connection=None): ...
    def _signal_error(self) -> None: ...
    def on_up(self, host) -> None: ...
    def on_down(self, host) -> None: ...
    def on_add(self, host, refresh_nodes: bool = True) -> None: ...
    def on_remove(self, host, trigger_reconciliation: bool = True, refresh_nodes: bool = True) -> None: ...
    def get_connections(self): ...
    def return_connection(self, connection) -> None: ...

def _stop_scheduler(scheduler, thread) -> None: ...

class _Scheduler(Thread):
    _queue: Incomplete
    _scheduled_tasks: Incomplete
    _executor: Incomplete
    is_shutdown: bool
    _count: Incomplete
    _lock: Incomplete
    _shutdown_complete: Incomplete
    _shutdown_owner: Incomplete
    daemon: bool
    def __init__(self, executor) -> None: ...
    def shutdown(self) -> None: ...
    def _drain_shutdown_callbacks(self) -> None: ...
    def schedule(self, delay, fn, *args, **kwargs): ...
    def schedule_with_shutdown(self, delay, on_shutdown, fn, *args, **kwargs): ...
    def schedule_unique(self, delay, fn, *args, **kwargs) -> None: ...
    def _insert_task(self, delay, task, on_shutdown=None): ...
    @staticmethod
    def _run_shutdown_callback(callback) -> None: ...
    def run(self) -> None: ...
    def _log_if_failed(self, future) -> None: ...

def refresh_schema_and_set_result(control_conn, response_future, connection, **kwargs) -> None: ...

class ResponseFuture(Generic[_Row]):
    query: Incomplete
    is_schema_agreed: bool
    request_encoded_size: Incomplete
    coordinator_host: Host | None
    attempted_hosts: list[Host]
    session: Session
    row_factory: _RowFactory[_Row]
    message: Incomplete
    default_timeout: float | None
    _retry_policy: Incomplete
    _profile_manager: Incomplete
    _req_id: Incomplete
    _final_result = _NOT_SET
    _col_names: Incomplete
    _col_types: Incomplete
    _final_exception: Incomplete
    _query_traces: Incomplete
    _callbacks: Incomplete
    _errbacks: Incomplete
    _current_host: Incomplete
    _connection: Incomplete
    _request_pool: Incomplete
    _query_retries: int
    _start_time: Incomplete
    _metrics: Incomplete
    _paging_state: Incomplete
    _custom_payload: Incomplete
    _warnings: Incomplete
    _timer: Incomplete
    _protocol_handler = ProtocolHandler
    _spec_execution_plan: Incomplete
    _continuous_paging_session: Incomplete
    _host: Incomplete
    _control_connection_query_attempted: bool
    _TABLET_ROUTING_CTYPE: Incomplete
    _TABLET_ROUTING_V2_CTYPE: Incomplete
    _bound_result_metadata: Incomplete
    _warned_timeout: bool
    _load_balancer: Incomplete
    timeout: float | None
    prepared_statement: PreparedStatement | None
    _callback_lock: Incomplete
    _routing_token: Incomplete
    _page_generation: int
    _retry_aborted: bool
    _event: Incomplete
    _errors: Incomplete
    _control_connection_requests: Incomplete
    _control_connection_keyspace_change: Incomplete
    _continuous_paging_state: Incomplete
    def __init__(
        self,
        session,
        message,
        query,
        timeout,
        metrics=None,
        prepared_statement=None,
        retry_policy: RetryPolicy | None=...,
        row_factory: _RowFactory[_Row] | None = None,
        load_balancer=None,
        start_time=None,
        speculative_execution_plan=None,
        continuous_paging_state=None,
        host=None,
        bound_result_metadata=...,
        routing_token=None,
    ) -> None: ...
    @property
    def _time_remaining(self): ...
    def _start_timer(self) -> None: ...
    def _cancel_timer(self) -> None: ...
    def _on_timeout(self, _attempts: int = 0): ...
    def _schema_agreement_timeout_errors(self): ...
    def _on_speculative_execute(self) -> None: ...
    query_plan: Incomplete
    def _make_query_plan(self) -> None: ...
    def send_request(self, error_no_hosts: bool = True): ...
    def _has_usable_node_pool(self): ...
    def _fallback_to_control_connection(self): ...
    def _borrow_control_connection(self, connection): ...
    def _release_control_connection_request(self, connection, request_id, provisional_session=None) -> None: ...
    def _handle_control_connection_response(self, connection, request_id, cb, response) -> None: ...
    def _orphan_control_connection_request(self, connection, request_id): ...
    def _is_keyspace_change_query(self, message=None): ...
    def _control_connection_failed(self) -> None: ...
    def _set_control_connection_keyspace(
        self,
        connection,
        host,
        keyspace,
        message=None,
        cb=None,
        request_id=...,
        provisional_session=None,
    ): ...
    def _send_control_connection_message(
        self,
        message=None,
        cb=None,
        connection=None,
        host=None,
        record_attempt: bool = True,
        record_size: bool = True,
        request_id=...,
        provisional_session=None,
    ): ...
    def _query_control_connection(self, message=None, cb=None, connection=None, host=None): ...
    def _query(self, host, message=None, cb=None): ...
    @property
    def has_more_pages(self) -> bool: ...
    @property
    def warnings(self) -> list[str] | None: ...
    @property
    def custom_payload(self) -> dict[str, bytes | None] | None: ...
    def start_fetching_next_page(self) -> None: ...
    def _reprepare(self, prepare_message, host, connection, pool) -> None: ...
    def _cache_tablet_from_payload(self, payload_key, ctype) -> None: ...
    def _set_result(self, host, connection, pool, response, page_generation=None) -> None: ...
    def _handle_continuous_paging_first_response(self, connection, response) -> None: ...
    def _set_keyspace_completed(self, errors) -> None: ...
    def _execute_after_prepare(self, host, connection, pool, response) -> None: ...
    def _is_final(self): ...
    def _finish_control_connection_keyspace_change(self) -> None: ...
    def _set_final_result(self, response) -> None: ...
    def _set_final_exception(self, response, retry_abort_generation=...) -> None: ...
    def _handle_retry_decision(self, retry_decision, response, host): ...
    def _retry(self, reuse_connection, consistency_level, host, delay) -> None: ...
    def _abort_retry(self, page_generation) -> None: ...
    def _retry_task(self, reuse_connection, host, page_generation=None) -> None: ...
    def result(self) -> ResultSet[_Row]: ...
    def get_query_trace_ids(self) -> list[UUID]: ...
    def get_query_trace(self, max_wait: float | None = None, query_cl: int = ...) -> QueryTrace | None: ...
    def get_all_query_traces(self, max_wait_per: float | None = None, query_cl: int = ...) -> list[QueryTrace]: ...
    def _get_query_trace(self, i, max_wait, query_cl): ...
    def add_callback(
        self,
        fn: Callable[Concatenate[Iterable[_Row] | ResultMessage | None, _P], object],
        *args: _P.args,
        **kwargs: _P.kwargs,
    ) -> ResponseFuture[_Row]: ...
    def add_errback(
        self,
        fn: Callable[Concatenate[Exception, _P], object],
        *args: _P.args,
        **kwargs: _P.kwargs,
    ) -> ResponseFuture[_Row]: ...
    def add_callbacks(
        self,
        callback,
        errback,
        callback_args=(),
        callback_kwargs=None,
        errback_args=(),
        errback_kwargs=None,
    ) -> None: ...
    def clear_callbacks(self) -> None: ...
    def __str__(self) -> str: ...
    __repr__ = __str__

class QueryExhausted(Exception): ...

class ResultSet(Generic[_Row]):
    response_future: ResponseFuture[_Row]
    column_names: Sequence[str] | None
    column_types: Sequence[type[_CassandraType]] | None
    _page_iter: Incomplete
    _list_mode: bool
    def __init__(self, response_future: ResponseFuture[_Row], initial_response: Iterable[_Row] | None) -> None: ...
    @property
    def has_more_pages(self) -> bool: ...
    @property
    def current_rows(self) -> Iterable[_Row]: ...
    def all(self) -> list[_Row]: ...
    def one(self) -> _Row | None: ...
    def __iter__(self) -> Iterator[_Row]: ...
    _current_rows: Incomplete
    def next(self) -> _Row: ...
    __next__ = next
    def fetch_next_page(self) -> None: ...
    def _set_current_rows(self, result) -> None: ...
    def _fetch_all(self) -> None: ...
    def _enter_list_mode(self, operator) -> None: ...
    def __eq__(self, other): ...
    @overload
    def __getitem__(self, i: int) -> _Row: ...
    @overload
    def __getitem__(self, i: slice) -> list[_Row]: ...
    def __nonzero__(self): ...
    __bool__ = __nonzero__
    def get_query_trace(self, max_wait_sec: float | None = None) -> QueryTrace | None: ...
    def get_all_query_traces(self, max_wait_sec_per: float | None = None) -> list[QueryTrace]: ...
    def cancel_continuous_paging(self) -> None: ...
    batch_regex: Incomplete
    @property
    def was_applied(self) -> bool: ...
    @property
    def paging_state(self) -> bytes | None: ...

__test__: dict[str, object]
