# SPDX-License-Identifier: Apache-2.0
#
# The corresponding source file has no file-level copyright notice.
#
# Modified by Cytanix Ltd. for scylla-driver-stubs as typing-only declarations.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/protocol_features.py

from _typeshed import Incomplete
from cassandra.lwt_info import _LwtInfo as _LwtInfo
from cassandra.shard_info import _ShardingInfo as _ShardingInfo

log: Incomplete
LWT_ADD_METADATA_MARK: str
LWT_OPTIMIZATION_META_BIT_MASK: str
RATE_LIMIT_ERROR_EXTENSION: str
TABLETS_ROUTING_V1: str
USE_METADATA_ID: str
TABLETS_ROUTING_V2: str

class ProtocolFeatures:
    rate_limit_error: Incomplete
    shard_id: int
    sharding_info: Incomplete
    tablets_routing_v1: bool
    tablets_routing_v2: bool
    lwt_info: Incomplete
    use_metadata_id: bool
    def __init__(self, *, rate_limit_error=None, shard_id: int = 0, sharding_info=None, tablets_routing_v1: bool = False, tablets_routing_v2: bool = False, lwt_info=None, use_metadata_id: bool = False) -> None: ...
    @staticmethod
    def parse_from_supported(supported): ...
    @staticmethod
    def maybe_parse_rate_limit_error(supported): ...
    @staticmethod
    def get_cql_extension_field(vals, key): ...
    def add_startup_options(self, options) -> None: ...
    @staticmethod
    def parse_sharding_info(options): ...
    @staticmethod
    def parse_tablets_info(options): ...
    @staticmethod
    def parse_tablets_v2_info(options): ...
    @staticmethod
    def parse_use_metadata_id(options): ...
    @staticmethod
    def parse_lwt_info(options): ...
