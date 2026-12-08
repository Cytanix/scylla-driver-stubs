from cassandra.parsing import ColumnParser
from cassandra.deserializers import make_deserializers as make_deserializers
from cassandra.obj_parser import TupleRowParser as TupleRowParser
from cassandra.policies import ColDesc as ColDesc

__test__: dict
def make_recv_results_rows(colparser: ColumnParser): ...
