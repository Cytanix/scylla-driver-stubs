# SPDX-License-Identifier: Apache-2.0
#
# Copyright 2020 ScyllaDB, Inc.
# Copyright (C) 2026 Cytanix Ltd. (original stub contributions only)
#
# Modified by Cytanix Ltd. for scylla-driver-stubs as typing-only declarations.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/c_shard_info.pyx

from typing import SupportsInt
from typing_extensions import disjoint_base

HAVE_INT128: bool
__test__: dict[str, object]

def _shard_id_from_token_impl(
    token_input: int,
    shards_count: int,
    sharding_ignore_msb: int,
    portable: bool,
) -> int: ...

@disjoint_base
class ShardingInfo:
    @property
    def partitioner(self) -> str: ...
    @property
    def shard_aware_port(self) -> int: ...
    @property
    def shard_aware_port_ssl(self) -> int: ...
    @property
    def sharding_algorithm(self) -> str: ...
    @property
    def sharding_ignore_msb(self) -> int: ...
    @property
    def shards_count(self) -> int: ...
    def __init__(
        self,
        shard_id: object,
        shards_count: SupportsInt | str,
        partitioner: str,
        sharding_algorithm: str,
        sharding_ignore_msb: SupportsInt | str,
        shard_aware_port: SupportsInt | str | None,
        shard_aware_port_ssl: SupportsInt | str | None,
    ) -> None: ...
    def shard_id_from_token(self, token_input: int) -> int: ...
    def __reduce__(self) -> tuple[object, ...]: ...
