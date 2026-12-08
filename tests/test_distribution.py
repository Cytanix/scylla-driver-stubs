import ast
from importlib.metadata import distribution
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tarfile import open as open_tar
from zipfile import ZipFile

import pytest

ROOT = Path(__file__).resolve().parents[1]
STUBS = ROOT / "src" / "cassandra-stubs"


def test_stub_syntax():
    for source in ROOT.glob("generated/cassandra/**/*.pyi"):
        ast.parse(source.read_text(), filename=str(source), feature_version=(3, 10))
    for source in STUBS.rglob("*.pyi"):
        ast.parse(source.read_text(), filename=str(source), feature_version=(3, 10))


def test_wheel_contains_only_stubs_and_metadata():
    wheels = list((ROOT / "dist").glob("scylla_driver_stubs-*.whl"))
    assert len(wheels) == 1
    with ZipFile(wheels[0]) as archive:
        package = {
            name for name in archive.namelist()
            if name.startswith("cassandra-stubs/") and not name.endswith("/")
        }
        expected = {
            f"cassandra-stubs/{source.relative_to(STUBS).as_posix()}"
            for source in STUBS.rglob("*.pyi")
        }
        assert package == expected | {"cassandra-stubs/py.typed"}
        assert archive.read("cassandra-stubs/py.typed") == b"partial\n"
        assert all(name.startswith("cassandra-stubs/") or ".dist-info/" in name for name in archive.namelist())
        metadata = next(name for name in archive.namelist() if name.endswith(".dist-info/METADATA"))
        assert b"Requires-Dist: scylla-driver==3.29.13" in archive.read(metadata)
        metadata_dir = metadata.rsplit("/", 1)[0]
        assert b"License-Expression: Apache-2.0" in archive.read(metadata)
        for filename in ("LICENSE", "NOTICE"):
            assert archive.read(f"{metadata_dir}/licenses/{filename}") == (ROOT / filename).read_bytes()
            assert f"License-File: {filename}".encode() in archive.read(metadata)
        for source in STUBS.rglob("*.pyi"):
            path = f"cassandra-stubs/{source.relative_to(STUBS).as_posix()}"
            assert archive.read(path) == source.read_bytes()


def test_source_distribution_retains_license_and_provenance():
    sdists = list((ROOT / "dist").glob("scylla_driver_stubs-*.tar.gz"))
    assert len(sdists) == 1
    with open_tar(sdists[0], "r:gz") as archive:
        prefix = sdists[0].name.removesuffix(".tar.gz")
        for relative in ("LICENSE", "NOTICE", "docs/provenance.md", "docs/stub-provenance.tsv"):
            member = archive.extractfile(f"{prefix}/{relative}")
            assert member is not None
            assert member.read() == (ROOT / relative).read_bytes()
        for source in STUBS.rglob("*.pyi"):
            path = source.relative_to(ROOT).as_posix()
            member = archive.extractfile(f"{prefix}/{path}")
            assert member is not None
            content = member.read()
            assert content == source.read_bytes()
            assert content.startswith(b"# SPDX-License-Identifier: Apache-2.0\n")
            assert b"# Modified by Cytanix Ltd." in content.partition(b"\n\n")[0]


def test_runtime_and_installed_stub_wheel_are_separate():
    from cassandra import cluster

    runtime = distribution("scylla-driver")
    stubs = distribution("scylla-driver-stubs")
    assert runtime.version == "3.29.13"
    assert Path(cluster.__file__).resolve() in {
        entry.locate().resolve() for entry in runtime.files or ()
    }
    shipped = next(entry.locate() for entry in stubs.files or () if str(entry) == "cassandra-stubs/cluster.pyi")
    assert shipped.resolve() != (STUBS / "cluster.pyi").resolve()
    assert shipped.read_bytes() == (STUBS / "cluster.pyi").read_bytes()


@pytest.mark.parametrize("checker", ["mypy", "pyright"])
@pytest.mark.parametrize("filename", ["orders.py", "integrations.py", "invalid_orders.py"])
def test_external_consumer(checker, filename, tmp_path):
    shutil.copy(ROOT / "tests" / "consumer" / filename, tmp_path)
    environment = {key: value for key, value in os.environ.items() if key not in {"MYPYPATH", "PYTHONPATH"}}
    if checker == "mypy":
        command = [sys.executable, "-m", "mypy", "--strict", "--python-version", "3.10", "--config-file=", filename]
        error_line = rf"{filename}:(\d+): error:"
    else:
        venv = Path(sys.prefix)
        config = {
            "venvPath": str(venv.parent),
            "venv": venv.name,
            "pythonVersion": "3.10",
            "typeCheckingMode": "strict",
        }
        (tmp_path / "pyrightconfig.json").write_text(json.dumps(config), encoding="utf-8")
        command = [sys.executable, "-m", "pyright", filename]
        error_line = rf"{filename}:(\d+):\d+ - error:"
    result = subprocess.run(command, cwd=tmp_path, env=environment, capture_output=True, text=True)
    output = result.stdout + result.stderr
    if filename != "invalid_orders.py":
        assert result.returncode == 0, output
    else:
        assert result.returncode == 1, output
        assert set(re.findall(error_line, output)) == {"5", "6", "11", "12"}, output


def test_driver_api_smoke():
    from io import BytesIO

    from cassandra import ConsistencyLevel
    from cassandra.auth import PlainTextAuthProvider
    from cassandra.metadata import Metadata
    from cassandra.policies import ExponentialBackoffRetryPolicy
    from cassandra.protocol import read_string, write_string
    from cassandra.query import FETCH_SIZE_UNSET, SimpleStatement

    auth = PlainTextAuthProvider("user", "password").new_authenticator("127.0.0.1")
    assert auth.evaluate_challenge(b"PLAIN-START") == b"\x00user\x00password"
    statement = SimpleStatement("SELECT * FROM orders", fetch_size=FETCH_SIZE_UNSET)
    assert statement.fetch_size is FETCH_SIZE_UNSET
    assert Metadata().keyspaces == {}
    backoff = ExponentialBackoffRetryPolicy(0)
    assert backoff.on_request_error(statement, ConsistencyLevel.ONE, TimeoutError(), 0) == (
        backoff.RETHROW, None, None,
    )
    stream = BytesIO()
    write_string(stream, "orders")
    stream.seek(0)
    assert read_string(stream) == "orders"


def test_native_parser_and_graph_smoke():
    from cassandra.bytesio import BytesIOReader
    from cassandra.cqltypes import Int32Type
    from cassandra.policies import ColDesc
    from cassandra.datastax.graph.query import GraphOptions, graph_result_row_factory
    from cassandra.deserializers import make_deserializers
    from cassandra.obj_parser import ListParser
    from cassandra.parsing import ParseDesc

    options = GraphOptions(graph_name="movies")
    assert options.graph_name == b"movies"
    assert graph_result_row_factory(["result"], [('{"result": 42}',)])[0].value == 42
    desc = ParseDesc(["id"], [Int32Type], None, [ColDesc("ks", "tbl", "id")], make_deserializers([Int32Type]), 4)
    assert ListParser().parse_rows(BytesIOReader(b"\x00\x00\x00\x00"), desc) == []
