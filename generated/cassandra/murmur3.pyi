# SPDX-License-Identifier: Apache-2.0
#
# The corresponding source file has no file-level copyright notice.
#
# Transformed into stub declarations from scylla-driver 3.29.13 by stubgen.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/murmur3.py

from _typeshed import Incomplete
from cassandra.cmurmur3 import murmur3 as murmur3

def body_and_tail(data): ...
def rotl64(x, r): ...
def fmix(k): ...

INT64_MAX: Incomplete
INT64_MIN: Incomplete
INT64_OVF_OFFSET: Incomplete
INT64_OVF_DIV: Incomplete

def truncate_int64(x): ...
def _murmur3(data): ...
murmur3 = _murmur3
