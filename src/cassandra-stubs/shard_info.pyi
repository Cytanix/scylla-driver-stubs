from _typeshed import Incomplete
from cassandra.murmur3 import INT64_MIN as INT64_MIN

log: Incomplete

class _ShardingInfo:
    shards_count: Incomplete
    partitioner: Incomplete
    sharding_algorithm: Incomplete
    sharding_ignore_msb: Incomplete
    shard_aware_port: Incomplete
    shard_aware_port_ssl: Incomplete
    def __init__(self, shard_id, shards_count, partitioner, sharding_algorithm, sharding_ignore_msb, shard_aware_port, shard_aware_port_ssl) -> None: ...
    def shard_id_from_token(self, token): ...
from cassandra.c_shard_info import ShardingInfo as ShardingInfo

__test__: dict[str, object]
