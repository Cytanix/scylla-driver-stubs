# SPDX-License-Identifier: Apache-2.0
#
# Copyright DataStax, Inc.
#
# Transformed into stub declarations from scylla-driver 3.29.13 by stubgen.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/numpy_parser.pyx

import _cython_3_3_1
import cassandra.cqltypes as cqltypes
import cassandra.parsing
import numpy.dtypes
from cassandra.numpy_support import _require_numpy as _require_numpy
from typing import ClassVar

__pyx_unpickle_NumpyParser: _cython_3_3_1.cython_function_or_method
__test__: dict
_cqltype_to_numpy: dict
arrDescDtype: numpy.dtypes.VoidDType
make_array: _cython_3_3_1.cython_function_or_method
make_arrays: _cython_3_3_1.cython_function_or_method
make_native_byteorder: _cython_3_3_1.cython_function_or_method
obj_dtype: numpy.dtypes.ObjectDType

class NumpyParser(cassandra.parsing.ColumnParser):
    __pyx_vtable__: ClassVar[PyCapsule] = ...
    @classmethod
    def __init__(cls, *args, **kwargs) -> None: ...
    def parse_rows(self, *args, **kwargs): ...
    def __reduce__(self): ...
    def __reduce_cython__(self, *args, **kwargs): ...
    def __setstate_cython__(self, *args, **kwargs): ...
