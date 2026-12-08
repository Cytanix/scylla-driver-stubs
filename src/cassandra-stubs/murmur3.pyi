# SPDX-License-Identifier: Apache-2.0
#
# The corresponding source file has no file-level copyright notice.
# Copyright (C) 2026 Cytanix Ltd. (original stub contributions only)
#
# Modified by Cytanix Ltd. for scylla-driver-stubs as typing-only declarations.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/murmur3.py

from _typeshed import Incomplete

def body_and_tail(data): ...
def rotl64(x, r): ...
def fmix(k): ...

INT64_MAX: Incomplete
INT64_MIN: Incomplete
INT64_OVF_OFFSET: Incomplete
INT64_OVF_DIV: Incomplete

def truncate_int64(x): ...
def _murmur3(data): ...
def murmur3(data: bytes, /) -> int: ...
