# SPDX-License-Identifier: Apache-2.0
#
# Copyright DataStax, Inc.
#
# Transformed into stub declarations from scylla-driver 3.29.13 by stubgen.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/bytesio.pyx
#   cassandra/bytesio.pxd

import _cython_3_3_1
from typing import ClassVar

__pyx_unpickle_BytesIOReader: _cython_3_3_1.cython_function_or_method
__test__: dict

class BytesIOReader:
    __pyx_vtable__: ClassVar[PyCapsule] = ...
    def __init__(self, *args, **kwargs) -> None: ...
    def __reduce__(self): ...
    def __reduce_cython__(self, *args, **kwargs): ...
    def __setstate_cython__(self, *args, **kwargs): ...
