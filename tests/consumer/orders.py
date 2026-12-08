from collections.abc import Iterable
from io import BytesIO
from typing_extensions import assert_type

from cassandra import ConsistencyLevel
from cassandra.auth import PlainTextAuthProvider
from cassandra.cluster import Cluster, ExecutionProfile, ResponseFuture, ResultSet
from cassandra.metadata import KeyspaceMetadata
from cassandra.policies import DCAwareRoundRobinPolicy, TokenAwarePolicy
from cassandra.protocol import ResultMessage, read_string, write_string
from cassandra.query import BatchStatement, BoundStatement, SimpleStatement, dict_factory


def log_page(rows: Iterable[object] | ResultMessage | None, *, job: str) -> None:
    print(job, rows)


def log_error(error: Exception) -> None:
    print(error)


def load_orders(username: str, password: str, customer_id: int) -> list[object]:
    profile = ExecutionProfile(
        load_balancing_policy=TokenAwarePolicy(DCAwareRoundRobinPolicy("dc1")),
        consistency_level=ConsistencyLevel.LOCAL_QUORUM,
        row_factory=dict_factory,
    )
    auth = PlainTextAuthProvider(username, password)
    with Cluster(["127.0.0.1"], auth_provider=auth, execution_profiles={"orders": profile}) as cluster:
        assert_type(cluster.metadata.keyspaces["sales"], KeyspaceMetadata)
        with cluster.connect("sales") as session:
            prepared = session.prepare("SELECT * FROM orders WHERE customer_id = ?")
            bound = assert_type(prepared.bind((customer_id,)), BoundStatement)
            future = session.execute_async(bound, execution_profile="orders")
            assert_type(future.add_callback(log_page, job="orders"), ResponseFuture[object])
            future.add_errback(log_error)
            results = assert_type(future.result(), ResultSet[object])
            assert_type(results.has_more_pages, bool)
            return assert_type(results.all(), list[object])


def insert_orders(cluster: Cluster, customers: list[int]) -> None:
    with cluster.connect("sales") as session:
        statement = session.prepare("INSERT INTO orders (customer_id) VALUES (?)")
        batch = BatchStatement()
        batch.add_all([statement] * len(customers), [(customer,) for customer in customers])
        session.execute(batch)
        query = SimpleStatement("SELECT * FROM orders", fetch_size=100)
        assert_type(session.execute(query), ResultSet[object])


def round_trip(label: str) -> str:
    stream = BytesIO()
    write_string(stream, label)
    stream.seek(0)
    return assert_type(read_string(stream), str)


def to_dicts(names: list[str], rows: list[tuple[int, ...]]) -> list[dict[str, int]]:
    return assert_type(dict_factory(names, rows), list[dict[str, int]])
