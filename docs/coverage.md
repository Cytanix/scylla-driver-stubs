# Coverage and verification

The baseline was audited against the installed Linux x86-64 CPython 3.14
wheel for `scylla-driver==3.29.13` before the shipping stubs were changed.
The wheel contains 78 Python-importable module paths. The 75 generated
stubs each map to an installed path. All 78 paths now have a shipping stub.

| Missing from generation | Initial finding | Shipping treatment |
| --- | --- | --- |
| `cassandra.cluster` | Import-based stubgen reproduced a syntax error while parsing `cassandra.protocol.cython_protocol_handler.<locals>.CythonProtocolHandler` as a type. | Recovered from the bundled Python source. Refined sessions, connection configuration, execution profiles, query futures, callbacks, paging and result sets. |
| `cassandra.column_encryption.policies` | Public facade was absent from the generated tree. It imports on this installation, and its encryption exports require `cryptography`. | Declared the source facade and its optional API. |
| `cassandra.column_encryption._policies` | Runtime import raised `ModuleNotFoundError` for the absent optional `cryptography` dependency. | Recovered from bundled Python source. |

The column-encryption declarations describe classes from this driver version.
The driver currently raises when opening a session with a column-encryption
policy, as documented in its `Session.__init__` implementation.

## Reading the audit

The [module audit](module-audit.md) records each generated and shipping path,
the runtime import outcome, and gaps against runtime definitions and bundled
Python source. Definition counts include directly declared public members and
constructors. Signature comparisons use parameter names, kinds and
requiredness. Annotation precision, inherited members, conditional or
dynamically exposed names, and attributes assigned in method bodies need
separate review. A signature-shape difference can also reflect a deliberate
typing distinction, such as supplying overloads for slicing a result set.

Refresh the checked-in audit using the same Linux driver build:

```sh
uv run --no-sync python tools/audit_coverage.py > docs/module-audit.md
```

## Native and optional modules

On the audited installation, 23 import paths have native extensions. Ten
also ship Python source. The maintained stubs recover the Python call shapes
for these ten paths, including `cluster`, `query`, `protocol` and `metadata`.
Native-only modules use the bundled Cython or C source and inspected
exports where available. Version-specific synthetic `_cython_*` imports and
generated Cython pickling internals are absent from the shipping surface.
Some private/native callable signatures, especially the parser and
deserializer families, remain provisional. C-level-only symbols sit outside
the Python stub API.

The stub wheel covers paths found in the reference runtime wheel. Availability
of native extensions and optional extras at runtime varies with platform and
driver build. The audit records failed imports for the optional Gremlin
modules, column encryption, and the legacy asyncore reactor on the reference
installation.

## Verification status

| Status | API and verification scope |
| --- | --- |
| Fully verified within the recorded scope | The 78-file wheel inventory, PEP 561 package layout, Python 3.10 grammar, and installed package separation. Runtime smoke tests passed on Linux x86-64 for CPython 3.10–3.15 and PyPy 3.11.15 (pp73). The scoped runtime comparison passed for 27 modules, including cqlengine, the Graph query/types/GraphSON modules, asyncio and libev, and selected native helpers. |
| Partially verified | External consumer checks cover typed model query chains, Graph settings/results, timer APIs and parser return types. Live database behaviour, broader cqlengine and Graph APIs, optional dependencies and parser internals have narrower coverage. AES column-encryption primitives passed with cryptography 51.0.1 on CPython 3.13. |
| Intentionally unsupported | Cython-generated pickling hooks and C-only declarations are outside the maintained public stub surface. The asyncore reactor is unavailable on standard Python 3.12 and newer. Gremlin fluent APIs remain source-only declarations where the driver cannot load them. On CPython 3.13, both gremlinpython 3.7.4 and 3.8.3 fail to import the fluent API because the pinned driver imports `TraversalSideEffects`. |

The workflow includes compatibility jobs for Linux x86-64 and ARM64,
macOS Intel and ARM64, and Windows x86-64. Only Linux x86-64 was run locally.
The pinned driver has pp73 PyPy wheels for Linux and macOS, and a pp80 wheel
for Windows. PyPy 3.11.16 uses pp80; installation from a binary wheel on this
Linux host requires the pp73 interpreter used in the passing smoke test.

## Full-tree diagnostics

The initial unfiltered `stubtest` run reported 386 diagnostics on the
reference wheel. The final run reported 141. The
[discrepancy ledger](discrepancies.md) classifies each remaining `stubtest`
diagnostic and every full-tree Pyright diagnostic. Pyright analyzes all 78
files and still flags 32 incompatible override diagnostics. These include
source-defined CQL codec keyword names, GraphSON class-to-instance method
overrides, metadata parser overrides, and the read-only bound statement
routing key. The independent consumer tests pass strict Pyright checks.

Regenerate the full report from the installed wheel. The first two commands
return a nonzero status when they report discrepancies.

```sh
uv run --no-sync stubtest --concise cassandra > /tmp/scylla-stubtest.txt
uv run --no-sync python tools/check_pyright.py > /tmp/scylla-pyright.json
uv run --no-sync python tools/report_discrepancies.py /tmp/scylla-stubtest.txt /tmp/scylla-pyright.json > docs/discrepancies.md
```
