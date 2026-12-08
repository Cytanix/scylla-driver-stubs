# SPDX-License-Identifier: Apache-2.0
#
# Copyright DataStax, Inc.
# Copyright (C) 2026 Cytanix Ltd. (original stub contributions only)
#
# Modified by Cytanix Ltd. for scylla-driver-stubs as typing-only declarations.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/cqlengine/operators.py

from _typeshed import Incomplete
from cassandra.cqlengine import UnicodeMixin as UnicodeMixin

class QueryOperatorException(Exception): ...

class BaseQueryOperator(UnicodeMixin):
    symbol: Incomplete
    cql_symbol: Incomplete
    def __unicode__(self): ...

class OpMapMeta(type):
    def __init__(cls, name, bases, dct) -> None: ...

class BaseWhereOperator(BaseQueryOperator, metaclass=OpMapMeta):
    opmap: dict[str, type[BaseWhereOperator]]
    @classmethod
    def get_operator(cls, symbol): ...

class EqualsOperator(BaseWhereOperator):
    symbol: str
    cql_symbol: str

class NotEqualsOperator(BaseWhereOperator):
    symbol: str
    cql_symbol: str

class InOperator(EqualsOperator):
    symbol: str
    cql_symbol: str

class GreaterThanOperator(BaseWhereOperator):
    symbol: str
    cql_symbol: str

class GreaterThanOrEqualOperator(BaseWhereOperator):
    symbol: str
    cql_symbol: str

class LessThanOperator(BaseWhereOperator):
    symbol: str
    cql_symbol: str

class LessThanOrEqualOperator(BaseWhereOperator):
    symbol: str
    cql_symbol: str

class ContainsOperator(EqualsOperator):
    symbol: str
    cql_symbol: str

class LikeOperator(EqualsOperator):
    symbol: str
    cql_symbol: str

class IsNotNullOperator(EqualsOperator):
    symbol: str
    cql_symbol: str
