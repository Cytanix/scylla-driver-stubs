# SPDX-License-Identifier: Apache-2.0
#
# Copyright 2020 ScyllaDB, Inc.
#
# Modified by Cytanix Ltd. for scylla-driver-stubs as typing-only declarations.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/lwt_info.py

from _typeshed import Incomplete

class _LwtInfo:
    lwt_meta_bit_mask: Incomplete
    def __init__(self, lwt_meta_bit_mask) -> None: ...
    def get_lwt_flag(self, flags): ...
