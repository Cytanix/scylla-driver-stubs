# SPDX-License-Identifier: Apache-2.0
#
# Copyright DataStax, Inc.
# Copyright (C) 2026 Cytanix Ltd. (original stub contributions only)
#
# Modified by Cytanix Ltd. for scylla-driver-stubs as typing-only declarations.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/bytesio.pyx
#   cassandra/bytesio.pxd

from typing_extensions import disjoint_base

__test__: dict[str, object]

@disjoint_base
class BytesIOReader:
    def __init__(self, buf: bytes) -> None: ...
    def __reduce__(self) -> tuple[object, ...]: ...
