from cassandra.c_shard_info import ShardingInfo as ShardingInfo

INT64_MIN: int
__test__: dict

class _ShardingInfo:
    def __init__(self, *args, **kwargs) -> None: ...
    def shard_id_from_token(self, *args, **kwargs): ...
