from cassandra.parsing import ParseDesc
import cassandra.cqltypes as cqltypes
import cassandra.parsing
import numpy.dtypes
from cassandra.numpy_support import _require_numpy as _require_numpy
from typing import ClassVar

__test__: dict
_cqltype_to_numpy: dict
arrDescDtype: numpy.dtypes.VoidDType
def make_array(coltype, array_size: int): ...
def make_arrays(desc: ParseDesc, array_size: int): ...
def make_native_byteorder(arr): ...
obj_dtype: numpy.dtypes.ObjectDType

class NumpyParser(cassandra.parsing.ColumnParser):
    @classmethod
    def __init__(cls, *args, **kwargs) -> None: ...
    def parse_rows(self, *args, **kwargs): ...
    def __reduce__(self): ...
