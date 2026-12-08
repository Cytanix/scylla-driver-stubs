# SPDX-License-Identifier: Apache-2.0
#
# Copyright DataStax, Inc.
# Copyright (C) 2026 Cytanix Ltd. (original stub contributions only)
#
# Modified by Cytanix Ltd. for scylla-driver-stubs as typing-only declarations.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/datastax/graph/fluent/__init__.py

from _typeshed import Incomplete
from cassandra.datastax.graph.fluent.serializers import GremlinGraphSONReaderV2, GremlinGraphSONReaderV3
from cassandra.datastax.graph.query import _GraphSONContextRowFactory
from collections.abc import Generator
from gremlin_python.driver.remote_connection import RemoteConnection  # type: ignore[import-not-found, import-untyped]

HAVE_GREMLIN: bool

__all__ = ['BaseGraphRowFactory', 'graph_traversal_row_factory', 'graph_traversal_dse_object_row_factory', 'DSESessionRemoteGraphConnection', 'DseGraph']

class BaseGraphRowFactory(_GraphSONContextRowFactory):
    def __call__(self, column_names, rows) -> Generator[Incomplete]: ...

class _GremlinGraphSON2RowFactory(BaseGraphRowFactory):
    graphson_reader_class = GremlinGraphSONReaderV2
    graphson_reader_kwargs: Incomplete

class _DseGraphSON2RowFactory(BaseGraphRowFactory):
    graphson_reader_class = GremlinGraphSONReaderV2
    graphson_reader_kwargs: Incomplete
gremlin_graphson2_traversal_row_factory = _GremlinGraphSON2RowFactory
graph_traversal_row_factory = gremlin_graphson2_traversal_row_factory
dse_graphson2_traversal_row_factory = _DseGraphSON2RowFactory
graph_traversal_dse_object_row_factory = dse_graphson2_traversal_row_factory

class _GremlinGraphSON3RowFactory(BaseGraphRowFactory):
    graphson_reader_class = GremlinGraphSONReaderV3
    graphson_reader_kwargs: Incomplete

class _DseGraphSON3RowFactory(BaseGraphRowFactory):
    graphson_reader_class = GremlinGraphSONReaderV3
    graphson_reader_kwargs: Incomplete
gremlin_graphson3_traversal_row_factory = _GremlinGraphSON3RowFactory
dse_graphson3_traversal_row_factory = _DseGraphSON3RowFactory

class DSESessionRemoteGraphConnection(RemoteConnection):
    session: Incomplete
    graph_name: Incomplete
    execution_profile: Incomplete
    def __init__(self, session, graph_name=None, execution_profile=...) -> None: ...
    @staticmethod
    def _traversers_generator(traversers) -> Generator[Incomplete]: ...
    def _prepare_query(self, bytecode): ...
    @staticmethod
    def _handle_query_results(result_set, gremlin_future) -> None: ...
    @staticmethod
    def _handle_query_error(response, gremlin_future) -> None: ...
    def submit(self, bytecode): ...
    def submitAsync(self, bytecode): ...
    def __str__(self) -> str: ...
    __repr__ = __str__

class DseGraph:
    DSE_GRAPH_QUERY_LANGUAGE: str
    DSE_GRAPH_QUERY_PROTOCOL: Incomplete
    @staticmethod
    def query_from_traversal(traversal, graph_protocol=..., context=None): ...
    @staticmethod
    def traversal_source(session=None, graph_name=None, execution_profile=..., traversal_class=None): ...
    @staticmethod
    def create_execution_profile(graph_name, graph_protocol=..., **kwargs): ...
    @staticmethod
    def batch(*args, **kwargs): ...
