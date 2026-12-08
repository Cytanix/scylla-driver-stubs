# SPDX-License-Identifier: Apache-2.0
#
# Copyright DataStax, Inc.
# Copyright (C) 2026 Cytanix Ltd. (original stub contributions only)
#
# Modified by Cytanix Ltd. for scylla-driver-stubs as typing-only declarations.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/cqltypes.py

from _typeshed import Incomplete
from cassandra import util as util
from cassandra.marshal import double_pack as double_pack, double_unpack as double_unpack, float_pack as float_pack, float_unpack as float_unpack, int16_pack as int16_pack, int16_unpack as int16_unpack, int32_pack as int32_pack, int32_unpack as int32_unpack, int64_pack as int64_pack, int64_unpack as int64_unpack, int8_pack as int8_pack, int8_unpack as int8_unpack, point_be as point_be, point_le as point_le, uint16_unpack as uint16_unpack, uint32_pack as uint32_pack, uint32_unpack as uint32_unpack, uvint_pack as uvint_pack, uvint_unpack as uvint_unpack, varint_pack as varint_pack, varint_unpack as varint_unpack, vints_pack as vints_pack, vints_unpack as vints_unpack

_little_endian_flag: int
apache_cassandra_type_prefix: str
cassandra_empty_type: str
cql_empty_type: str
log: Incomplete
_number_types: Incomplete

def _name_from_hex_string(encoded_name): ...
def trim_if_startswith(s, prefix): ...

_casstypes: Incomplete
_cqltypes: Incomplete
cql_type_scanner: Incomplete

def cql_types_from_string(cql_type): ...

class CassandraTypeType(type):
    def __new__(metacls, name, bases, dct): ...

casstype_scanner: Incomplete

def cqltype_to_python(cql_string): ...
def python_to_cqltype(types): ...
def _strip_frozen_from_python(types): ...
def strip_frozen(cql): ...
def lookup_casstype_simple(casstype): ...
def parse_casstype_args(typestring): ...
def lookup_casstype(casstype): ...
def is_reversed_casstype(data_type): ...

class EmptyValue:
    def __str__(self) -> str: ...
    __repr__ = __str__

EMPTY: Incomplete

class _CassandraType(metaclass=CassandraTypeType):
    subtypes: Incomplete
    num_subtypes: int | str
    empty_binary_ok: bool
    _apply_parameters_cache: Incomplete
    _apply_parameters_cache_lock: Incomplete
    support_empty_values: bool
    def __repr__(self) -> str: ...
    @classmethod
    def from_binary(cls, byts, protocol_version): ...
    @classmethod
    def to_binary(cls, val, protocol_version): ...
    @staticmethod
    def deserialize(byts, protocol_version): ...
    @staticmethod
    def serialize(val, protocol_version): ...
    @classmethod
    def cass_parameterized_type_with(cls, subtypes, full: bool = False): ...
    @classmethod
    def apply_parameters(cls, subtypes, names=None): ...
    @classmethod
    def cql_parameterized_type(cls): ...
    @classmethod
    def cass_parameterized_type(cls, full: bool = False): ...
    @classmethod
    def serial_size(cls) -> None: ...
    cassname: str
CassandraType = _CassandraType

class _UnrecognizedType(_CassandraType):
    num_subtypes: int | str
    cassname: str

def mkUnrecognizedType(casstypename): ...

class BytesType(_CassandraType):
    typename: str
    empty_binary_ok: bool
    @staticmethod
    def serialize(val, protocol_version): ...
    cassname: str

class DecimalType(_CassandraType):
    typename: str
    @staticmethod
    def deserialize(byts, protocol_version): ...
    @staticmethod
    def serialize(dec, protocol_version): ...
    cassname: str

class UUIDType(_CassandraType):
    typename: str
    @staticmethod
    def deserialize(byts, protocol_version): ...
    @staticmethod
    def serialize(uuid, protocol_version): ...
    @classmethod
    def serial_size(cls): ...
    cassname: str

class BooleanType(_CassandraType):
    typename: str
    @staticmethod
    def deserialize(byts, protocol_version): ...
    @staticmethod
    def serialize(truth, protocol_version): ...
    @classmethod
    def serial_size(cls): ...
    cassname: str

class ByteType(_CassandraType):
    typename: str
    @staticmethod
    def deserialize(byts, protocol_version): ...
    @staticmethod
    def serialize(byts, protocol_version): ...
    cassname: str

class AsciiType(_CassandraType):
    typename: str
    empty_binary_ok: bool
    @staticmethod
    def deserialize(byts, protocol_version): ...
    @staticmethod
    def serialize(var, protocol_version): ...
    cassname: str

class FloatType(_CassandraType):
    typename: str
    @staticmethod
    def deserialize(byts, protocol_version): ...
    @staticmethod
    def serialize(byts, protocol_version): ...
    @classmethod
    def serial_size(cls): ...
    cassname: str

class DoubleType(_CassandraType):
    typename: str
    @staticmethod
    def deserialize(byts, protocol_version): ...
    @staticmethod
    def serialize(byts, protocol_version): ...
    @classmethod
    def serial_size(cls): ...
    cassname: str

class LongType(_CassandraType):
    typename: str
    @staticmethod
    def deserialize(byts, protocol_version): ...
    @staticmethod
    def serialize(byts, protocol_version): ...
    @classmethod
    def serial_size(cls): ...
    cassname: str

class Int32Type(_CassandraType):
    typename: str
    @staticmethod
    def deserialize(byts, protocol_version): ...
    @staticmethod
    def serialize(byts, protocol_version): ...
    @classmethod
    def serial_size(cls): ...
    cassname: str

class IntegerType(_CassandraType):
    typename: str
    @staticmethod
    def deserialize(byts, protocol_version): ...
    @staticmethod
    def serialize(byts, protocol_version): ...
    cassname: str

class InetAddressType(_CassandraType):
    typename: str
    @staticmethod
    def deserialize(byts, protocol_version): ...
    @staticmethod
    def serialize(addr, protocol_version): ...
    cassname: str

class CounterColumnType(LongType):
    typename: str
    cassname: str

cql_timestamp_formats: Incomplete
_have_warned_about_timestamps: bool

class DateType(_CassandraType):
    typename: str
    @staticmethod
    def interpret_datestring(val): ...
    @staticmethod
    def deserialize(byts, protocol_version): ...
    @staticmethod
    def serialize(v, protocol_version): ...
    @classmethod
    def serial_size(cls): ...
    cassname: str

class TimestampType(DateType):
    cassname: str

class TimeUUIDType(DateType):
    typename: str
    def my_timestamp(self): ...
    @staticmethod
    def deserialize(byts, protocol_version): ...
    @staticmethod
    def serialize(timeuuid, protocol_version): ...
    @classmethod
    def serial_size(cls): ...
    cassname: str

class SimpleDateType(_CassandraType):
    typename: str
    date_format: str
    EPOCH_OFFSET_DAYS: Incomplete
    @staticmethod
    def deserialize(byts, protocol_version): ...
    @staticmethod
    def serialize(val, protocol_version): ...
    cassname: str

class ShortType(_CassandraType):
    typename: str
    @staticmethod
    def deserialize(byts, protocol_version): ...
    @staticmethod
    def serialize(byts, protocol_version): ...
    cassname: str

class TimeType(_CassandraType):
    typename: str
    @staticmethod
    def deserialize(byts, protocol_version): ...
    @staticmethod
    def serialize(val, protocol_version): ...
    cassname: str

class DurationType(_CassandraType):
    typename: str
    @staticmethod
    def deserialize(byts, protocol_version): ...
    @staticmethod
    def serialize(duration, protocol_version): ...
    cassname: str

class UTF8Type(_CassandraType):
    typename: str
    empty_binary_ok: bool
    @staticmethod
    def deserialize(byts, protocol_version): ...
    @staticmethod
    def serialize(ustr, protocol_version): ...
    cassname: str

class VarcharType(UTF8Type):
    typename: str
    cassname: str

class _ParameterizedType(_CassandraType):
    num_subtypes: int | str
    @classmethod
    def deserialize(cls, byts, protocol_version): ...
    @classmethod
    def serialize(cls, val, protocol_version): ...
    cassname: str

class _SimpleParameterizedType(_ParameterizedType):
    @classmethod
    def deserialize_safe(cls, byts, protocol_version): ...
    @classmethod
    def serialize_safe(cls, items, protocol_version): ...
    cassname: str

class ListType(_SimpleParameterizedType):
    typename: str
    num_subtypes: int | str
    adapter = list
    cassname: str

class SetType(_SimpleParameterizedType):
    typename: str
    num_subtypes: int | str
    adapter: Incomplete
    cassname: str

class MapType(_ParameterizedType):
    typename: str
    num_subtypes: int | str
    @classmethod
    def deserialize_safe(cls, byts, protocol_version): ...
    @classmethod
    def serialize_safe(cls, themap, protocol_version): ...
    cassname: str

class TupleType(_ParameterizedType):
    typename: str
    @classmethod
    def deserialize_safe(cls, byts, protocol_version): ...
    @classmethod
    def serialize_safe(cls, val, protocol_version): ...
    @classmethod
    def cql_parameterized_type(cls): ...
    cassname: str

class UserType(TupleType):
    typename: str
    _cache: Incomplete
    _module: Incomplete
    @classmethod
    def make_udt_class(cls, keyspace, udt_name, field_names, field_types): ...
    @classmethod
    def evict_udt_class(cls, keyspace, udt_name) -> None: ...
    @classmethod
    def apply_parameters(cls, subtypes, names): ...
    @classmethod
    def cql_parameterized_type(cls): ...
    @classmethod
    def deserialize_safe(cls, byts, protocol_version): ...
    @classmethod
    def serialize_safe(cls, val, protocol_version): ...
    @classmethod
    def _make_registered_udt_namedtuple(cls, keyspace, name, field_names): ...
    @classmethod
    def _make_udt_tuple_type(cls, name, field_names): ...
    cassname: str

class CompositeType(_ParameterizedType):
    typename: str
    @classmethod
    def cql_parameterized_type(cls): ...
    @classmethod
    def deserialize_safe(cls, byts, protocol_version): ...
    cassname: str

class DynamicCompositeType(_ParameterizedType):
    typename: str
    @classmethod
    def cql_parameterized_type(cls): ...
    cassname: str

class ColumnToCollectionType(_ParameterizedType):
    typename: str
    cassname: str

class ReversedType(_ParameterizedType):
    typename: str
    num_subtypes: int | str
    @classmethod
    def deserialize_safe(cls, byts, protocol_version): ...
    @classmethod
    def serialize_safe(cls, val, protocol_version): ...
    cassname: str

class FrozenType(_ParameterizedType):
    typename: str
    num_subtypes: int | str
    @classmethod
    def deserialize_safe(cls, byts, protocol_version): ...
    @classmethod
    def serialize_safe(cls, val, protocol_version): ...
    cassname: str

def is_counter_type(t): ...
def cql_typename(casstypename): ...

class WKBGeometryType:
    POINT: int
    LINESTRING: int
    POLYGON: int

class PointType(CassandraType):
    typename: str
    _type: Incomplete
    @staticmethod
    def serialize(val, protocol_version): ...
    @staticmethod
    def deserialize(byts, protocol_version): ...
    cassname: str

class LineStringType(CassandraType):
    typename: str
    _type: Incomplete
    @staticmethod
    def serialize(val, protocol_version): ...
    @staticmethod
    def deserialize(byts, protocol_version): ...
    cassname: str

class PolygonType(CassandraType):
    typename: str
    _type: Incomplete
    _ring_count: Incomplete
    @staticmethod
    def serialize(val, protocol_version): ...
    @staticmethod
    def deserialize(byts, protocol_version): ...
    cassname: str

class BoundKind:
    SINGLE_DATE: str
    CLOSED_RANGE: str
    OPEN_RANGE_HIGH: str
    OPEN_RANGE_LOW: str
    BOTH_OPEN_RANGE: str
    SINGLE_DATE_OPEN: str
    VALID_RANGE_BOUNDS: Incomplete
    _bound_str_to_int_map: Incomplete
    _bound_int_to_str_map: Incomplete
    @classmethod
    def to_int(cls, bound_str): ...
    @classmethod
    def to_str(cls, bound_int): ...

class DateRangeType(CassandraType):
    typename: str
    _precision_str_to_int_map: Incomplete
    _precision_int_to_str_map: Incomplete
    @classmethod
    def _encode_precision(cls, precision_str): ...
    @classmethod
    def _decode_precision(cls, precision_int): ...
    @classmethod
    def deserialize(cls, byts, protocol_version): ...
    @classmethod
    def serialize(cls, v, protocol_version): ...
    cassname: str

class VectorType(_CassandraType):
    typename: str
    vector_size: int
    subtype: Incomplete
    @classmethod
    def serial_size(cls): ...
    @classmethod
    def apply_parameters(cls, params, names): ...
    @classmethod
    def deserialize(cls, byts, protocol_version): ...
    @classmethod
    def serialize(cls, v, protocol_version): ...
    @classmethod
    def cql_parameterized_type(cls): ...
    cassname: str

__test__: dict[str, object]
