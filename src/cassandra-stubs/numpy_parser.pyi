# SPDX-License-Identifier: Apache-2.0
#
# Copyright DataStax, Inc.
# Copyright (C) 2026 Cytanix Ltd. (original stub contributions only)
#
# Modified by Cytanix Ltd. for scylla-driver-stubs as typing-only declarations.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/numpy_parser.pyx

from cassandra.bytesio import BytesIOReader
from cassandra.parsing import ParseDesc
import cassandra.cqltypes as cqltypes
import cassandra.parsing
from numpy import dtype, generic, object_, void
from numpy.typing import NDArray
from cassandra.numpy_support import _require_numpy as _require_numpy
from typing import ClassVar

__test__: dict
_cqltype_to_numpy: dict
arrDescDtype: dtype[void]
def make_array(coltype: type[cqltypes._CassandraType], array_size: int) -> NDArray[generic]: ...
def make_arrays(desc: ParseDesc, array_size: int) -> tuple[NDArray[void], list[NDArray[generic]]]: ...
def make_native_byteorder(arr: NDArray[generic]) -> NDArray[generic]: ...
obj_dtype: dtype[object_]

class NumpyParser(cassandra.parsing.ColumnParser):
    def parse_rows(self, reader: BytesIOReader, desc: ParseDesc) -> dict[str, NDArray[generic]]: ...
    def __reduce__(self): ...
