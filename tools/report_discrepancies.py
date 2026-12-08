"""Render a full-tree stubtest/Pyright reference audit without suppressing diagnostics."""

from collections import defaultdict
import argparse
import json
from pathlib import Path


def stubtest_category(symbol, diagnostic):
    if symbol.endswith((".__reduce_cython__", ".__setstate_cython__")):
        return "Intentionally unsupported Cython serialization hooks"
    if diagnostic == "variable differs from runtime type None":
        return "Class placeholders typed for initialized instances"
    if symbol.startswith("cassandra.datastax.graph.fluent.") or symbol in {
        "cassandra.column_encryption._policies",
        "cassandra.io.asyncorereactor",
        "cassandra.connection.decompress",
        "cassandra.connection.lz4",
    }:
        return "Conditional runtime or optional dependency"
    if symbol == "cassandra.io.libevwrapper.Loop.__init__":
        return "C introspection differs from the source signature"
    raise ValueError(f"Unclassified stubtest diagnostic for {symbol}. {diagnostic}")


def pyright_category(diagnostic):
    if diagnostic["rule"] == "reportIncompatibleMethodOverride":
        return "Driver inheritance uses incompatible overrides"
    raise ValueError(f"Unclassified Pyright diagnostic. {diagnostic['message']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stubtest", type=Path)
    parser.add_argument("pyright", type=Path)
    args = parser.parse_args()
    groups = defaultdict(list)
    for line in args.stubtest.read_text(encoding="utf-8").splitlines():
        symbol, _, diagnostic = line.partition(" ")
        groups[stubtest_category(symbol, diagnostic)].append((symbol, diagnostic))

    pyright = json.loads(args.pyright.read_text(encoding="utf-8"))
    if pyright["summary"]["filesAnalyzed"] != 78:
        raise ValueError("Pyright must analyze all 78 shipping files")
    for diagnostic in pyright["generalDiagnostics"]:
        path = Path(diagnostic["file"]).as_posix()
        if "/cassandra-stubs/" in path:
            path = path.rsplit("/cassandra-stubs/", 1)[-1]
        else:
            path = path.rsplit("/cassandra/", 1)[-1]
        line = diagnostic["range"]["start"]["line"] + 1
        message = " ".join(diagnostic["message"].split())
        groups[pyright_category(diagnostic)].append((f"{path}:{line}", message))

    print("# Full-tree discrepancy ledger\n")
    print("Reference run on Linux x86-64 CPython 3.14 with mypy 2.4.1 and Pyright 1.1.414.")
    print("See [coverage notes](coverage.md) for the runtime and audit scope.")
    for category, entries in sorted(groups.items()):
        print(f"\n## {category} ({len(entries)})\n")
        for symbol, diagnostic in sorted(entries):
            print(f"- `{symbol}` · {diagnostic}")


if __name__ == "__main__":
    main()
