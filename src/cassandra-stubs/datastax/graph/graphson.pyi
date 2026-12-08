# SPDX-License-Identifier: Apache-2.0
#
# Copyright DataStax, Inc.
# Copyright (C) 2026 Cytanix Ltd. (original stub contributions only)
#
# Modified by Cytanix Ltd. for scylla-driver-stubs as typing-only declarations.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/datastax/graph/graphson.py

from _typeshed import Incomplete

__all__ = ['GraphSON1Serializer', 'GraphSON1Deserializer', 'GraphSON1TypeDeserializer', 'GraphSON2Serializer', 'GraphSON2Deserializer', 'GraphSON2Reader', 'GraphSON3Serializer', 'GraphSON3Deserializer', 'GraphSON3Reader', 'to_bigint', 'to_int', 'to_double', 'to_float', 'to_smallint', 'BooleanTypeIO', 'Int16TypeIO', 'Int32TypeIO', 'DoubleTypeIO', 'FloatTypeIO', 'UUIDTypeIO', 'BigDecimalTypeIO', 'DurationTypeIO', 'InetTypeIO', 'InstantTypeIO', 'LocalDateTypeIO', 'LocalTimeTypeIO', 'Int64TypeIO', 'BigIntegerTypeIO', 'LocalDateTypeIO', 'PolygonTypeIO', 'PointTypeIO', 'LineStringTypeIO', 'BlobTypeIO', 'GraphSON3Serializer', 'GraphSON3Deserializer', 'UserTypeIO', 'TypeWrapperTypeIO']

class _GraphSONTypeType(type):
    @property
    def graphson_type(cls): ...

class GraphSONTypeIO(metaclass=_GraphSONTypeType):
    prefix: str
    graphson_base_type: Incomplete
    cql_type: Incomplete
    @classmethod
    def definition(cls, value, writer=None): ...
    @classmethod
    def serialize(cls, value, writer=None): ...
    @classmethod
    def deserialize(cls, value, reader=None): ...
    @classmethod
    def get_specialized_serializer(cls, value): ...

class TextTypeIO(GraphSONTypeIO):
    cql_type: str

class BooleanTypeIO(GraphSONTypeIO):
    graphson_base_type: Incomplete
    cql_type: str
    @classmethod
    def serialize(cls, value, writer=None): ...

class IntegerTypeIO(GraphSONTypeIO):
    @classmethod
    def serialize(cls, value, writer=None): ...
    @classmethod
    def get_specialized_serializer(cls, value): ...

class Int16TypeIO(IntegerTypeIO):
    prefix: str
    graphson_base_type: str
    cql_type: str

class Int32TypeIO(IntegerTypeIO):
    graphson_base_type: str
    cql_type: str

class Int64TypeIO(IntegerTypeIO):
    graphson_base_type: str
    cql_type: str
    @classmethod
    def deserialize(cls, value, reader=None): ...

class FloatTypeIO(GraphSONTypeIO):
    graphson_base_type: str
    cql_type: str
    @classmethod
    def serialize(cls, value, writer=None): ...
    @classmethod
    def deserialize(cls, value, reader=None): ...

class DoubleTypeIO(FloatTypeIO):
    graphson_base_type: str
    cql_type: str

class BigIntegerTypeIO(IntegerTypeIO):
    prefix: str
    graphson_base_type: str

class LocalDateTypeIO(GraphSONTypeIO):
    FORMAT: str
    prefix: str
    graphson_base_type: str
    cql_type: str
    @classmethod
    def serialize(cls, value, writer=None): ...
    @classmethod
    def deserialize(cls, value, reader=None): ...

class InstantTypeIO(GraphSONTypeIO):
    prefix: str
    graphson_base_type: str
    cql_type: str
    @classmethod
    def serialize(cls, value, writer=None): ...
    @classmethod
    def deserialize(cls, value, reader=None): ...

class LocalTimeTypeIO(GraphSONTypeIO):
    FORMATS: Incomplete
    prefix: str
    graphson_base_type: str
    cql_type: str
    @classmethod
    def serialize(cls, value, writer=None): ...
    @classmethod
    def deserialize(cls, value, reader=None): ...

class BlobTypeIO(GraphSONTypeIO):
    prefix: str
    graphson_base_type: str
    cql_type: str
    @classmethod
    def serialize(cls, value, writer=None): ...
    @classmethod
    def deserialize(cls, value, reader=None): ...

class ByteBufferTypeIO(BlobTypeIO):
    prefix: str
    graphson_base_type: str

class UUIDTypeIO(GraphSONTypeIO):
    graphson_base_type: str
    cql_type: str
    @classmethod
    def deserialize(cls, value, reader=None): ...

class BigDecimalTypeIO(GraphSONTypeIO):
    prefix: str
    graphson_base_type: str
    cql_type: str
    @classmethod
    def deserialize(cls, value, reader=None): ...

class DurationTypeIO(GraphSONTypeIO):
    prefix: str
    graphson_base_type: str
    cql_type: str
    _duration_regex: Incomplete
    _duration_format: str
    _seconds_in_minute: int
    _seconds_in_hour: Incomplete
    _seconds_in_day: Incomplete
    @classmethod
    def serialize(cls, value, writer=None): ...
    @classmethod
    def deserialize(cls, value, reader=None): ...

class DseDurationTypeIO(GraphSONTypeIO):
    prefix: str
    graphson_base_type: str
    cql_type: str
    @classmethod
    def serialize(cls, value, writer=None): ...
    @classmethod
    def deserialize(cls, value, reader=None): ...

class TypeWrapperTypeIO(GraphSONTypeIO):
    @classmethod
    def definition(cls, value, writer=None): ...
    @classmethod
    def serialize(cls, value, writer=None): ...
    @classmethod
    def deserialize(cls, value, reader=None): ...

class PointTypeIO(GraphSONTypeIO):
    prefix: str
    graphson_base_type: str
    cql_type: str
    @classmethod
    def deserialize(cls, value, reader=None): ...

class LineStringTypeIO(GraphSONTypeIO):
    prefix: str
    graphson_base_type: str
    cql_type: str
    @classmethod
    def deserialize(cls, value, reader=None): ...

class PolygonTypeIO(GraphSONTypeIO):
    prefix: str
    graphson_base_type: str
    cql_type: str
    @classmethod
    def deserialize(cls, value, reader=None): ...

class InetTypeIO(GraphSONTypeIO):
    prefix: str
    graphson_base_type: str
    cql_type: str

class VertexTypeIO(GraphSONTypeIO):
    graphson_base_type: str
    @classmethod
    def deserialize(cls, value, reader=None): ...

class VertexPropertyTypeIO(GraphSONTypeIO):
    graphson_base_type: str
    @classmethod
    def deserialize(cls, value, reader=None): ...

class EdgeTypeIO(GraphSONTypeIO):
    graphson_base_type: str
    @classmethod
    def deserialize(cls, value, reader=None): ...

class PropertyTypeIO(GraphSONTypeIO):
    graphson_base_type: str
    @classmethod
    def deserialize(cls, value, reader=None): ...

class PathTypeIO(GraphSONTypeIO):
    graphson_base_type: str
    @classmethod
    def deserialize(cls, value, reader=None): ...

class TraversalMetricsTypeIO(GraphSONTypeIO):
    graphson_base_type: str
    @classmethod
    def deserialize(cls, value, reader=None): ...

class MetricsTypeIO(GraphSONTypeIO):
    graphson_base_type: str
    @classmethod
    def deserialize(cls, value, reader=None): ...

class JsonMapTypeIO(GraphSONTypeIO):
    @classmethod
    def serialize(cls, value, writer=None): ...

class MapTypeIO(GraphSONTypeIO):
    graphson_base_type: str
    cql_type: str
    @classmethod
    def definition(cls, value, writer=None): ...
    @classmethod
    def serialize(cls, value, writer=None): ...
    @classmethod
    def deserialize(cls, value, reader=None): ...

class ListTypeIO(GraphSONTypeIO):
    graphson_base_type: str
    cql_type: str
    @classmethod
    def definition(cls, value, writer=None): ...
    @classmethod
    def serialize(cls, value, writer=None): ...
    @classmethod
    def deserialize(cls, value, reader=None): ...

class SetTypeIO(GraphSONTypeIO):
    graphson_base_type: str
    cql_type: str
    @classmethod
    def definition(cls, value, writer=None): ...
    @classmethod
    def serialize(cls, value, writer=None): ...
    @classmethod
    def deserialize(cls, value, reader=None): ...

class BulkSetTypeIO(GraphSONTypeIO):
    graphson_base_type: str
    @classmethod
    def deserialize(cls, value, reader=None): ...

class TupleTypeIO(GraphSONTypeIO):
    prefix: str
    graphson_base_type: str
    cql_type: str
    @classmethod
    def definition(cls, value, writer=None): ...
    @classmethod
    def serialize(cls, value, writer=None): ...
    @classmethod
    def deserialize(cls, value, reader=None): ...

class UserTypeIO(GraphSONTypeIO):
    prefix: str
    graphson_base_type: str
    cql_type: str
    FROZEN_REMOVAL_REGEX: Incomplete
    @classmethod
    def cql_types_from_string(cls, typ): ...
    @classmethod
    def get_udt_definition(cls, value, writer): ...
    @classmethod
    def is_collection(cls, typ): ...
    @classmethod
    def is_udt(cls, typ, writer): ...
    @classmethod
    def field_definition(cls, types, writer, name=None): ...
    @classmethod
    def definition(cls, value, writer=None): ...
    @classmethod
    def serialize(cls, value, writer=None): ...
    @classmethod
    def deserialize(cls, value, reader=None): ...

class TTypeIO(GraphSONTypeIO):
    prefix: str
    graphson_base_type: str
    @classmethod
    def deserialize(cls, value, reader=None): ...

class _BaseGraphSONSerializer:
    _serializers: Incomplete
    @classmethod
    def register(cls, type, serializer) -> None: ...
    @classmethod
    def get_type_definitions(cls): ...
    @classmethod
    def get_serializer(cls, value): ...
    @classmethod
    def serialize(cls, value, writer=None): ...

class GraphSON1Serializer(_BaseGraphSONSerializer):
    _serializers: Incomplete

class _BaseGraphSONDeserializer:
    _deserializers: Incomplete
    @classmethod
    def get_type_definitions(cls): ...
    @classmethod
    def register(cls, graphson_type, serializer) -> None: ...
    @classmethod
    def get_deserializer(cls, graphson_type): ...
    @classmethod
    def deserialize(cls, graphson_type, value): ...

class GraphSON1Deserializer(_BaseGraphSONDeserializer):
    _TYPES: Incomplete
    _deserializers: Incomplete
    @classmethod
    def deserialize_date(cls, value): ...
    @classmethod
    def deserialize_time(cls, value): ...
    @classmethod
    def deserialize_timestamp(cls, value): ...
    @classmethod
    def deserialize_duration(cls, value): ...
    @classmethod
    def deserialize_int(cls, value): ...
    @classmethod
    def deserialize_smallint(cls, value) -> int: ...
    @classmethod
    def deserialize_varint(cls, value) -> int: ...
    @classmethod
    def deserialize_bigint(cls, value): ...
    @classmethod
    def deserialize_double(cls, value): ...
    @classmethod
    def deserialize_float(cls, value) -> float: ...
    @classmethod
    def deserialize_uuid(cls, value): ...
    @classmethod
    def deserialize_decimal(cls, value): ...
    @classmethod
    def deserialize_blob(cls, value): ...
    @classmethod
    def deserialize_point(cls, value): ...
    @classmethod
    def deserialize_linestring(cls, value): ...
    @classmethod
    def deserialize_polygon(cls, value): ...
    @classmethod
    def deserialize_inet(cls, value): ...
    @classmethod
    def deserialize_boolean(cls, value): ...
GraphSON1TypeDeserializer = GraphSON1Deserializer
GraphSON1TypeSerializer = GraphSON1Serializer

class GraphSON2Serializer(_BaseGraphSONSerializer):
    TYPE_KEY: str
    VALUE_KEY: str
    _serializers: Incomplete
    def serialize(self, value, writer=None): ...

class GraphSON2Deserializer(_BaseGraphSONDeserializer):
    _TYPES: Incomplete
    _deserializers: Incomplete

class GraphSON2Reader:
    context: Incomplete
    deserializers: Incomplete
    def __init__(self, context, extra_deserializer_map=None) -> None: ...
    def read(self, json_data): ...
    def deserialize(self, obj): ...

class TypeIOWrapper:
    type_io: Incomplete
    value: Incomplete
    def __init__(self, type_io, value) -> None: ...

to_bigint: Incomplete
to_int: Incomplete
to_smallint: Incomplete
to_double: Incomplete
to_float: Incomplete

class GraphSON3Serializer(GraphSON2Serializer):
    _serializers: Incomplete
    context: Incomplete
    user_types: Incomplete
    def __init__(self, context) -> None: ...
    def definition(self, value): ...
    def get_serializer(self, value): ...

class GraphSON3Deserializer(GraphSON2Deserializer):
    _TYPES: Incomplete
    _deserializers: Incomplete

class GraphSON3Reader(GraphSON2Reader):
    context: Incomplete
    deserializers: Incomplete
    def __init__(self, context, extra_deserializer_map=None) -> None: ...
