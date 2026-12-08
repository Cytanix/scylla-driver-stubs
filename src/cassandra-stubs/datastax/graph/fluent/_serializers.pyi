# SPDX-License-Identifier: Apache-2.0
#
# Copyright DataStax, Inc.
#
# Modified by Cytanix Ltd. for scylla-driver-stubs as typing-only declarations.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/datastax/graph/fluent/_serializers.py

from _typeshed import Incomplete
from gremlin_python.structure.io.graphsonV2d0 import GraphSONReader as GraphSONReaderV2  # type: ignore[import-not-found, import-untyped]
from gremlin_python.structure.io.graphsonV3d0 import GraphSONReader as GraphSONReaderV3  # type: ignore[import-not-found, import-untyped]

__all__ = ['GremlinGraphSONReaderV2', 'GremlinGraphSONReader', 'GremlinGraphSONReaderV3', 'GeoPSerializer', 'TextDistancePSerializer', 'DistanceIO', 'GremlinUserTypeIO', 'dse_graphson2_serializers', 'serializers', 'dse_graphson2_deserializers', 'deserializers', 'gremlin_graphson2_deserializers', 'gremlin_deserializers', 'dse_graphson3_serializers', 'dse_graphson3_deserializers', 'gremlin_graphson3_deserializers']

class _GremlinGraphSONTypeSerializer:
    TYPE_KEY: str
    VALUE_KEY: str
    serializer: Incomplete
    def __init__(self, serializer) -> None: ...
    def dictify(self, v, writer): ...
    def definition(self, value, writer=None): ...
    def get_specialized_serializer(self, value): ...

class _GremlinGraphSONTypeDeserializer:
    deserializer: Incomplete
    def __init__(self, deserializer) -> None: ...
    def objectify(self, v, reader): ...

class _GremlinGraphSONReader:
    context: Incomplete
    def __init__(self, context, deserializer_map=None) -> None: ...
    def deserialize(self, obj): ...

class GremlinGraphSONReaderV2(_GremlinGraphSONReader, GraphSONReaderV2): ...
GremlinGraphSONReader = GremlinGraphSONReaderV2

class GremlinGraphSONReaderV3(_GremlinGraphSONReader, GraphSONReaderV3): ...

class GeoPSerializer:
    @classmethod
    def dictify(cls, p, writer): ...

class TextDistancePSerializer:
    @classmethod
    def dictify(cls, p, writer): ...

class DistanceIO:
    @classmethod
    def dictify(cls, v, _): ...

GremlinUserTypeIO: Incomplete
dse_graphson2_serializers: Incomplete
serializers = dse_graphson2_serializers
dse_graphson2_deserializers: Incomplete
deserializers = dse_graphson2_deserializers
gremlin_graphson2_deserializers: Incomplete
gremlin_deserializers = gremlin_graphson2_deserializers
dse_graphson3_serializers: Incomplete
dse_graphson3_deserializers: Incomplete
gremlin_graphson3_deserializers: Incomplete
