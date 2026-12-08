# SPDX-License-Identifier: Apache-2.0
#
# Copyright DataStax, Inc.
#
# Modified by Cytanix Ltd. for scylla-driver-stubs as typing-only declarations.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/datastax/graph/fluent/_predicates.py

from _typeshed import Incomplete

__all__ = ['GeoP', 'TextDistanceP', 'Search', 'CqlCollection', 'GeoUnit', 'Geo']

class GeoP:
    operator: Incomplete
    value: Incomplete
    other: Incomplete
    def __init__(self, operator, value, other=None) -> None: ...
    @staticmethod
    def inside(*args, **kwargs): ...
    def __eq__(self, other): ...
    def __repr__(self) -> str: ...

class TextDistanceP:
    operator: Incomplete
    value: Incomplete
    distance: Incomplete
    def __init__(self, operator, value, distance) -> None: ...
    @staticmethod
    def fuzzy(*args): ...
    @staticmethod
    def token_fuzzy(*args): ...
    @staticmethod
    def phrase(*args): ...
    def __eq__(self, other): ...
    def __repr__(self) -> str: ...

class Search:
    @staticmethod
    def token(value): ...
    @staticmethod
    def token_prefix(value): ...
    @staticmethod
    def token_regex(value): ...
    @staticmethod
    def prefix(value): ...
    @staticmethod
    def regex(value): ...
    @staticmethod
    def fuzzy(value, distance): ...
    @staticmethod
    def token_fuzzy(value, distance): ...
    @staticmethod
    def phrase(value, proximity): ...

class CqlCollection:
    @staticmethod
    def contains(value): ...
    @staticmethod
    def contains_value(value): ...
    @staticmethod
    def contains_key(value): ...
    @staticmethod
    def entry_eq(value): ...

class GeoUnit:
    _EARTH_MEAN_RADIUS_KM: float
    _DEGREES_TO_RADIANS: Incomplete
    _DEG_TO_KM: Incomplete
    _KM_TO_DEG: Incomplete
    _MILES_TO_KM: float
    MILES: Incomplete
    KILOMETERS = _KM_TO_DEG
    METERS: Incomplete
    DEGREES: int

class Geo:
    @staticmethod
    def inside(value, units=...): ...
