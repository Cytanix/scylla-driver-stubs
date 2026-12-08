# SPDX-License-Identifier: Apache-2.0
#
# Copyright DataStax, Inc.
# Copyright (C) 2026 Cytanix Ltd. (original stub contributions only)
#
# Modified by Cytanix Ltd. for scylla-driver-stubs as typing-only declarations.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/row_parser.pyx

from collections.abc import Mapping, Sequence
from typing import Protocol
from cassandra.deserializers import make_deserializers as make_deserializers
from cassandra.obj_parser import TupleRowParser as TupleRowParser
from cassandra.parsing import ColumnParser
from cassandra.policies import ColDesc as ColDesc, ColumnEncryptionPolicy
from cassandra.protocol import ColumnMetadata, ResultMessage

__test__: dict[str, object]

class _ResultBuffer(Protocol):
    def read(self, size: int = ..., /) -> bytes: ...

class _RecvResultsRows(Protocol):
    def __call__(
        self,
        message: ResultMessage,
        /,
        f: _ResultBuffer,
        protocol_version: int,
        user_type_map: Mapping[str, Mapping[str, type[object]]],
        result_metadata: Sequence[ColumnMetadata] | None,
        column_encryption_policy: ColumnEncryptionPolicy | None,
    ) -> None: ...

def make_recv_results_rows(colparser: ColumnParser) -> _RecvResultsRows: ...
