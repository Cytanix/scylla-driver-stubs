# SPDX-License-Identifier: Apache-2.0
#
# Copyright 2026 ScyllaDB, Inc.
# Copyright (C) 2026 Cytanix Ltd. (original stub contributions only)
#
# Modified by Cytanix Ltd. for scylla-driver-stubs as typing-only declarations.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/cython_lz4.pyx

__test__: dict
def lz4_compress(data: bytes) -> bytes: ...
def lz4_decompress(data: bytes) -> bytes: ...
