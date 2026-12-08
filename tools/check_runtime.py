"""Exercise the installed wheel with the matching driver on each runtime."""

from importlib.metadata import distribution
from io import BytesIO
from pathlib import Path
import platform
import sys

from cassandra import cluster
from cassandra.auth import PlainTextAuthProvider
from cassandra.cqlengine import columns
from cassandra.cqlengine.models import Model
from cassandra.graph.query import GraphOptions, graph_result_row_factory
from cassandra.protocol import read_string, write_string


class Account(Model):
    account_id = columns.Integer(primary_key=True)


def main():
    driver = distribution("scylla-driver")
    stubs = distribution("scylla-driver-stubs")
    assert driver.version == "3.29.13"
    runtime_paths = {file.locate().resolve() for file in driver.files or ()}
    assert Path(cluster.__file__).resolve() in runtime_paths
    stub_paths = {file.as_posix() for file in stubs.files or ()}
    assert "cassandra-stubs/cluster.pyi" in stub_paths
    assert "cassandra-stubs/py.typed" in stub_paths

    assert Account.objects.filter(account_id=1).limit(1).model is Account
    options = GraphOptions(graph_name="movies")
    assert options.graph_name == b"movies"
    assert graph_result_row_factory(["result"], [('{"result": 42}',)])[0].value == 42
    auth = PlainTextAuthProvider("user", "password").new_authenticator("127.0.0.1")
    assert auth.evaluate_challenge(b"PLAIN-START") == b"\x00user\x00password"
    stream = BytesIO()
    write_string(stream, "orders")
    stream.seek(0)
    assert read_string(stream) == "orders"
    print(f"{platform.python_implementation()} {sys.version.split()[0]} on {platform.system()} {platform.machine()}: passed")


if __name__ == "__main__":
    main()
