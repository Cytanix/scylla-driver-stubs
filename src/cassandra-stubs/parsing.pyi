# SPDX-License-Identifier: Apache-2.0
#
# Copyright DataStax, Inc.
# Copyright (C) 2026 Cytanix Ltd. (original stub contributions only)
#
# Modified by Cytanix Ltd. for scylla-driver-stubs as typing-only declarations.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/parsing.pyx
#   cassandra/parsing.pxd

from collections.abc import Iterable, Sequence
from cassandra.bytesio import BytesIOReader
from cassandra.cqltypes import _CassandraType
from cassandra.policies import ColDesc, ColumnEncryptionPolicy
from typing_extensions import Buffer, disjoint_base

__test__: dict

@disjoint_base
class ColumnParser:
    def parse_rows(self, reader: BytesIOReader, desc: ParseDesc) -> Iterable[object]: ...
    def __reduce__(self): ...

@disjoint_base
class ParseDesc:
    coldescs: list[ColDesc]
    colnames: Sequence[str]
    coltypes: Sequence[type[_CassandraType]]
    column_encryption_policy: ColumnEncryptionPolicy | None
    protocol_version: int
    def __init__(
        self, colnames: Sequence[str], coltypes: Sequence[type[_CassandraType]],
        column_encryption_policy: ColumnEncryptionPolicy | None, coldescs: list[ColDesc],
        deserializers: Buffer, protocol_version: int,
    ) -> None: ...
    def __reduce__(self): ...

@disjoint_base
class RowParser:
    def unpack_row(self, reader: BytesIOReader, desc: ParseDesc) -> object: ...
    def __reduce__(self): ...
