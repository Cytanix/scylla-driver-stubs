# ScyllaDB Python driver type stubs

This independent Apache-2.0 stub-only distribution provides typing for
`scylla-driver==3.29.13` under its normal `cassandra` import namespace. The
wheel uses the PEP 561 `cassandra-stubs` layout and declares the matching
driver as an installation dependency.

The package metadata supports Python 3.10 and newer, matching the pinned
driver. Development and CI use CPython 3.14. Consumer type checks also target
Python 3.10.

## Install a local build

```sh
uv build
uv pip install dist/scylla_driver_stubs-0.1.0-py3-none-any.whl
```

Applications continue to use ordinary driver imports:

```python
from cassandra.auth import PlainTextAuthProvider
from cassandra.cluster import Cluster

with Cluster(["127.0.0.1"], auth_provider=PlainTextAuthProvider("user", "password")) as cluster:
    with cluster.connect("sales") as session:
        statement = session.prepare("SELECT * FROM orders WHERE customer_id = ?")
        rows = session.execute(statement.bind((42,)))
```

CQL result rows depend on the schema and on the row factory configured for
each request. The stubs represent rows from an arbitrary session as `object`.
An application can narrow each row at the schema boundary. `ResultSet` and
`ResponseFuture` also carry a static row type for use in annotations. The
runtime classes are not subscriptable, so quote those annotations or use
postponed evaluation.

## Run the checks

```sh
uv sync --locked --no-install-project
uv build
uv pip install --no-deps dist/scylla_driver_stubs-0.1.0-py3-none-any.whl
uv run --no-sync mypy src/cassandra-stubs
uv run --no-sync pytest -q
uv run --no-sync python tools/check_stubtest.py
```

The tests inspect the built wheel, check syntax at the Python 3.10 grammar
level, confirm that runtime imports load from the driver wheel, and check
both valid and invalid external consumers with mypy and Pyright. They
require neither a database nor an application-level stub search path.

See the [coverage notes](docs/coverage.md) and the
[per-module inventory and API differences](docs/module-audit.md). The
original generation is preserved in `generated/cassandra/`; maintained
stubs live in `src/cassandra-stubs/`.

See [LICENSE](LICENSE) and [NOTICE](NOTICE) for licensing and attribution.
See the [provenance audit](docs/provenance.md) for upstream source mappings and declaration origins.
