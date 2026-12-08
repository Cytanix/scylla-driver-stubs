# SPDX-License-Identifier: Apache-2.0
#
# Copyright DataStax, Inc.
#
# Modified by Cytanix Ltd. for scylla-driver-stubs as typing-only declarations.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/cqlengine/__init__.py

from _typeshed import Incomplete

CACHING_ALL: str
CACHING_KEYS_ONLY: str
CACHING_ROWS_ONLY: str
CACHING_NONE: str

class CQLEngineException(Exception): ...
class ValidationError(CQLEngineException): ...

class UnicodeMixin:
    __str__: Incomplete
