# SPDX-License-Identifier: Apache-2.0
#
# Copyright DataStax, Inc.
# Copyright (C) 2026 Cytanix Ltd. (original stub contributions only)
#
# Modified by Cytanix Ltd. for scylla-driver-stubs as typing-only declarations.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/obj_parser.pyx

from collections.abc import Iterator
from cassandra.bytesio import BytesIOReader
from cassandra.parsing import ParseDesc
import cassandra.parsing
from cassandra import DriverException as DriverException
from cassandra.deserializers import find_deserializer as find_deserializer
from typing import ClassVar

__test__: dict
def parse_rows_lazy(reader: BytesIOReader, desc: ParseDesc) -> Iterator[tuple[object, ...]]: ...

class LazyParser(cassandra.parsing.ColumnParser):
    def parse_rows(self, reader: BytesIOReader, desc: ParseDesc) -> Iterator[tuple[object, ...]]: ...
    def __reduce__(self): ...

class ListParser(cassandra.parsing.ColumnParser):
    def parse_rows(self, reader: BytesIOReader, desc: ParseDesc) -> list[tuple[object, ...]]: ...
    def __reduce__(self): ...

class TupleRowParser(cassandra.parsing.RowParser):
    def unpack_row(self, reader: BytesIOReader, desc: ParseDesc) -> tuple[object, ...]: ...
    def __reduce__(self): ...
