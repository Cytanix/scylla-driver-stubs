import _cython_3_3_1
from _typeshed import Incomplete

HAVE_INT128: bool
__pyx_unpickle_ShardingInfo: _cython_3_3_1.cython_function_or_method
__test__: dict
_shard_id_from_token_impl: _cython_3_3_1.cython_function_or_method

class ShardingInfo:
    partitioner: Incomplete
    shard_aware_port: Incomplete
    shard_aware_port_ssl: Incomplete
    sharding_algorithm: Incomplete
    sharding_ignore_msb: Incomplete
    shards_count: Incomplete
    def __init__(self, *args, **kwargs) -> None: ...
    def shard_id_from_token(self, *args, **kwargs): ...
    def __reduce__(self): ...
    def __reduce_cython__(self, *args, **kwargs): ...
    def __setstate_cython__(self, *args, **kwargs): ...
