from cassandra.auth import PlainTextAuthProvider
from cassandra.cluster import Cluster
from cassandra.query import SimpleStatement

PlainTextAuthProvider(123, "password")
SimpleStatement("SELECT * FROM orders", fetch_size="large")


def invalid_query(cluster: Cluster) -> None:
    session = cluster.connect()
    session.execute(123)
    session.execute("SELECT * FROM orders", parameters=123)
