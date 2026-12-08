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

## Check scope and remaining work

- Mypy checks the 78 shipping stub files. The independent consumer tests
  also exercise wheel resolution and valid and invalid examples with strict
  mypy and Pyright.
- `stubtest` checks the six priority modules and four native modules
  (`bytesio`, `c_shard_info`, `cmurmur3` and `cython_lz4`). The exact-symbol
  allowlist documents class-level initialization placeholders and
  Cython-generated serialization methods.
- This is a partial PEP 561 package. Much of the per-member annotation work for
  cqlengine, Graph, reactor internals, and Cython parsers is still provisional.
  A full-tree Pyright authoring check and an all-module `stubtest` run are
  outside the passing suite. Full-tree Pyright still reports incompatible
  overrides on generated declarations in areas such as `cqltypes` and Graph.
- Coverage reflects one Linux CPython 3.14 reference wheel. Database-backed
  execution, optional extras, other platform wheels and runtime execution on
  Python 3.10 through 3.13 have yet to be verified.
