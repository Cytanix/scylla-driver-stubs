# SPDX-License-Identifier: Apache-2.0
#
# Copyright 2020 ScyllaDB, Inc.
#
# Transformed into stub declarations from scylla-driver 3.29.13 by stubgen.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/shard_info.py

from cassandra.c_shard_info import ShardingInfo as ShardingInfo

INT64_MIN: int
__test__: dict

class _ShardingInfo:
    def __init__(self, *args, **kwargs) -> None: ...
    def shard_id_from_token(self, *args, **kwargs): ...
