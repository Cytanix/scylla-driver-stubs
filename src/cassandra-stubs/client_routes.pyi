# SPDX-License-Identifier: Apache-2.0
#
# Copyright 2026 ScyllaDB, Inc.
#
# Modified by Cytanix Ltd. for scylla-driver-stubs as typing-only declarations.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/client_routes.py

import enum
import threading
import uuid
from _typeshed import Incomplete
from cassandra import ConsistencyLevel as ConsistencyLevel
from cassandra.connection import Connection as Connection
from cassandra.protocol import QueryMessage as QueryMessage
from cassandra.query import dict_factory as dict_factory
from dataclasses import dataclass
from typing import Sequence

log: Incomplete

class ClientRoutesChangeType(enum.Enum):
    UPDATE_NODES = 'UPDATE_NODES'

@dataclass
class ClientRouteProxy:
    connection_id: str
    connection_addr_override: str | None = ...
    def __post_init__(self) -> None: ...

class ClientRoutesConfig:
    proxies: list[ClientRouteProxy] | tuple[ClientRouteProxy, ...]
    advanced_shard_awareness: bool
    def __init__(self, proxies: list[ClientRouteProxy] | tuple[ClientRouteProxy, ...], advanced_shard_awareness: bool = False) -> None: ...
    def __repr__(self) -> str: ...

@dataclass(frozen=True)
class _Route:
    connection_id: str
    host_id: uuid.UUID
    address: str
    port: int

class _RouteStore:
    _routes_by_host_id: dict[uuid.UUID, _Route]
    _lock: threading.Lock
    def __init__(self) -> None: ...
    def get_by_host_id(self, host_id: uuid.UUID) -> _Route | None: ...
    def get_all(self) -> list[_Route]: ...
    def _select_preferred_routes(self, new_routes: list[_Route]) -> list[_Route]: ...
    def update(self, routes: list[_Route]) -> None: ...
    def merge(self, new_routes: list[_Route], affected_host_ids: set[uuid.UUID]) -> None: ...

class _ClientRoutesHandler:
    config: ClientRoutesConfig
    ssl_enabled: bool
    _routes: _RouteStore
    _connection_ids: set[str]
    _proxy_addresses_override: dict[str, str]
    def __init__(self, config: ClientRoutesConfig, ssl_enabled: bool = False) -> None: ...
    def initialize(self, connection: Connection, timeout: float) -> None: ...
    def handle_client_routes_change(self, connection: Connection, timeout: float, change_type: ClientRoutesChangeType, connection_ids: Sequence[str], host_ids: Sequence[str]) -> None: ...
    def _query_all_routes_for_connections(self, connection: Connection, timeout: float, connection_ids: set[str]) -> list[_Route]: ...
    def _query_routes_for_change_event(self, connection: Connection, timeout: float, route_pairs: list[tuple[str, uuid.UUID]]) -> list[_Route]: ...
    def _execute_routes_query(self, connection: Connection, timeout: float, query: str, params: list) -> list[_Route]: ...
    def resolve_host(self, host_id: uuid.UUID) -> tuple[str, int] | None: ...
