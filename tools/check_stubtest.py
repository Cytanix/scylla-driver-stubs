"""Compare the priority API and selected native helpers with the pinned runtime."""

from pathlib import Path
import subprocess
import sys

MODULES = [
    "auth",
    "cluster",
    "policies",
    "query",
    "protocol",
    "metadata",
    "bytesio",
    "c_shard_info",
    "cmurmur3",
    "cython_lz4",
    "cqlengine",
    "datastax.graph.graphson",
    "datastax.graph.query",
    "datastax.graph.types",
    "io.asyncioreactor",
    "io.libevreactor",
    "row_parser",
]
ALLOWLIST = Path(__file__).resolve().parents[1] / "tests" / "stubtest.allowlist"

if __name__ == "__main__":
    raise SystemExit(subprocess.call([
        sys.executable, "-m", "mypy.stubtest", "--allowlist", str(ALLOWLIST),
        *(f"cassandra.{name}" for name in MODULES),
    ]))
