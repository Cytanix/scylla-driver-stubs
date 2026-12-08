# SPDX-License-Identifier: Apache-2.0
#
# Copyright (c) 2011 Austin Appleby (Murmur3 routine)
# Copyright (c) 2011 Patrick Hensley (Python wrapper, packaging)
# Copyright DataStax (Minor modifications to match Cassandra's MM3 hashes)
# Copyright (C) 2026 Cytanix Ltd. (original stub contributions only)
#
# Modified by Cytanix Ltd. for scylla-driver-stubs as typing-only declarations.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/cmurmur3.c
#
# The upstream C source credits the MIT-licensed python-smhasher.
# These declarations describe its API. See NOTICE for attribution.

def murmur3(key: bytes | str, seed: int = 0, /) -> int: ...
