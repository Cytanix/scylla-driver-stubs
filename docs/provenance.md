# Licensing and stub provenance

The maintained declarations in `src/cassandra-stubs/` describe
`scylla-driver==3.29.13`, a ScyllaDB fork of the DataStax Python Driver.
The repository's `generated/cassandra/` tree is the original 75-file
stubgen baseline. The release's 78 maintained files include three
modules absent from that baseline.

## Evidence

- The upstream source archive is `scylla_driver-3.29.13.tar.gz`.
  Its SHA-256 is
  `3da9f273175dce23bbb17452471398491984abf4d6a04e836ea50ae4f804e3ed`.
  The digest matches the lockfile and the subject of the PyPI publish
  attestation. [PyPI release](https://pypi.org/project/scylla-driver/3.29.13/)
- The publish attestation identifies tag `3.29.13-scylla` and upstream
  commit `2cc0992c862f7952fc487eb5e41a5f540536f0eb`. Every corresponding
  Python, Cython and C source file listed below was byte-compared with
  the copy in the installed Linux CPython 3.14 driver wheel. The local
  LICENSE also matches the source and installed wheel licenses.
  [Upstream release tree](https://github.com/scylladb/python-driver/tree/2cc0992c862f7952fc487eb5e41a5f540536f0eb)
- The upstream source archive, wheel license metadata and recursive
  release tree have no standalone NOTICE. The release tree's
  documentation notice identifies the DataStax fork and Apache-2.0
  licensing, and the upstream README credits cqlengine's original
  authors. Both credits are reflected in this project's NOTICE.
  [Upstream documentation notice](https://github.com/scylladb/python-driver/blob/2cc0992c862f7952fc487eb5e41a5f540536f0eb/docs/_templates/notice.html)

## Declaration classifications

[The declaration ledger](stub-provenance.tsv) records each maintained
class header, callable and named assignment, including separate entries
for overloads and property accessors where applicable. The audit compares
parsed declarations independently of formatting and of changes inside a
class. Imports, star-reexports and empty namespace markers are accounted
for at file level in the table below. The original baseline entries are
all automated stubgen output.

| Origin | Count | Basis |
| --- | ---: | --- |
| `generated-baseline` | 2,650 | AST matches the preserved runtime/source stubgen baseline. |
| `generated-from-source` | 2,094 | AST matches a regenerated draft for the modules that were rebuilt from bundled Python source. The audit used mypy 2.4.1, `stubgen --no-import --include-private`, and the verified source archive. |
| `upstream-adapted` | 740 | The upstream declaration or generated antecedent was identified. The maintained typing or call shape differs from the recorded draft. |
| `upstream-adapted-indirect` | 28 | The API is established by a metaclass, descriptor, inherited constructor, dynamic export, or extension behaviour instead of a matching direct declaration. |
| `local-typing` | 44 | Locally written type aliases, type variables, protocols, or other typing aids. These support upstream APIs without representing upstream runtime declarations. |

The origin labels describe technical provenance. An AST match does not
establish authorship or the copyright status of an individual signature.
Each applicable source notice is retained verbatim in the mapped stub
header. Maintained headers identify the transformation into type
declarations. Cytanix Ltd. is credited for original stub contributions
in the 36 files where the audit found adapted or local declarations.
For source files without individual notices, the headers identify the
source and the project-wide Apache license applies to the declarations.
Apache-2.0 section 4 explains the license, modification and attribution
requirements. [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0#redistribution)

The Murmur3 C file carries separate credits for the MIT-licensed
python-smhasher implementation. Those source credits are retained in
the stub header and NOTICE for provenance. The distributions include
only the type declaration for that API. They carry no Murmur3
implementation or other driver runtime source. [python-smhasher](https://github.com/phensley/python-smhasher)

## Scope and limitations

The recorded generated baseline and the regenerated source draft document
the available evidence. The exact invocation and full log of the original
75-file generation were not recorded. This audit does not establish chain
of title for individual project contributions. The Cytanix notices are
limited to original stub contributions and make no claim over upstream
declarations or implementation.

The wheel includes LICENSE, NOTICE and all maintained stub headers. The
sdist also includes this file and the declaration ledger. The generated
baseline remains in the repository as an audit reference.

## File map

Paths in the first column are relative to `src/cassandra-stubs/` and, if
present in the baseline, `generated/cassandra/`. All source paths are
relative to the pinned upstream archive. “Same declarations” reflects
identical pre-header file content. “Refined” includes changes to imports,
declarations or formatting.

| Stub path | Pinned source files | Generated baseline | Upstream file notices |
| --- | --- | --- | --- |
| `__init__.pyi` | `cassandra/__init__.py` | Refined | Copyright DataStax, Inc. |
| `_lifecycle.pyi` | `cassandra/_lifecycle.py` | Same declarations | Copyright DataStax, Inc. |
| `application_info.pyi` | `cassandra/application_info.py` | Same declarations | Copyright 2025 ScyllaDB, Inc. |
| `auth.pyi` | `cassandra/auth.py` | Refined | Copyright DataStax, Inc. |
| `bytesio.pyi` | `cassandra/bytesio.pyx`, `cassandra/bytesio.pxd` | Refined | Copyright DataStax, Inc. |
| `c_shard_info.pyi` | `cassandra/c_shard_info.pyx` | Refined | Copyright 2020 ScyllaDB, Inc. |
| `client_routes.pyi` | `cassandra/client_routes.py` | Same declarations | Copyright 2026 ScyllaDB, Inc. |
| `cluster.pyi` | `cassandra/cluster.py` | Absent | Copyright DataStax, Inc. |
| `cmurmur3.pyi` | `cassandra/cmurmur3.c` | Refined | Copyright (c) 2011 Austin Appleby (Murmur3 routine); Copyright (c) 2011 Patrick Hensley (Python wrapper, packaging); Copyright DataStax (Minor modifications to match Cassandra's MM3 hashes) |
| `column_encryption/_policies.pyi` | `cassandra/column_encryption/_policies.py` | Absent | Copyright DataStax, Inc. |
| `column_encryption/policies.pyi` | `cassandra/column_encryption/policies.py` | Absent | Copyright DataStax, Inc. |
| `concurrent.pyi` | `cassandra/concurrent.py` | Refined | Copyright DataStax, Inc. |
| `connection.pyi` | `cassandra/connection.py` | Refined | Copyright DataStax, Inc. |
| `cqlengine/__init__.pyi` | `cassandra/cqlengine/__init__.py` | Same declarations | Copyright DataStax, Inc. |
| `cqlengine/columns.pyi` | `cassandra/cqlengine/columns.py` | Same declarations | Copyright DataStax, Inc. |
| `cqlengine/connection.pyi` | `cassandra/cqlengine/connection.py` | Same declarations | Copyright DataStax, Inc. |
| `cqlengine/functions.pyi` | `cassandra/cqlengine/functions.py` | Same declarations | Copyright DataStax, Inc. |
| `cqlengine/management.pyi` | `cassandra/cqlengine/management.py` | Same declarations | Copyright DataStax, Inc. |
| `cqlengine/models.pyi` | `cassandra/cqlengine/models.py` | Refined | Copyright DataStax, Inc. |
| `cqlengine/named.pyi` | `cassandra/cqlengine/named.py` | Same declarations | Copyright DataStax, Inc. |
| `cqlengine/operators.pyi` | `cassandra/cqlengine/operators.py` | Refined | Copyright DataStax, Inc. |
| `cqlengine/query.pyi` | `cassandra/cqlengine/query.py` | Refined | Copyright DataStax, Inc. |
| `cqlengine/statements.pyi` | `cassandra/cqlengine/statements.py` | Refined | Copyright DataStax, Inc. |
| `cqlengine/usertype.pyi` | `cassandra/cqlengine/usertype.py` | Same declarations | Copyright DataStax, Inc. |
| `cqltypes.pyi` | `cassandra/cqltypes.py` | Refined | Copyright DataStax, Inc. |
| `cython_deps.pyi` | `cassandra/cython_deps.py` | Refined | No file notice |
| `cython_lz4.pyi` | `cassandra/cython_lz4.pyx` | Refined | Copyright 2026 ScyllaDB, Inc. |
| `cython_marshal.pyi` | `cassandra/cython_marshal.pyx` | Same declarations | Copyright DataStax, Inc. |
| `cython_utils.pyi` | `cassandra/cython_utils.pyx`, `cassandra/cython_utils.pxd` | Same declarations | Copyright DataStax, Inc. |
| `datastax/__init__.pyi` | `cassandra/datastax/__init__.py` | Same declarations | Copyright DataStax, Inc. |
| `datastax/cloud/__init__.pyi` | `cassandra/datastax/cloud/__init__.py` | Same declarations | Copyright DataStax, Inc. |
| `datastax/graph/__init__.pyi` | `cassandra/datastax/graph/__init__.py` | Same declarations | Copyright DataStax, Inc. |
| `datastax/graph/fluent/__init__.pyi` | `cassandra/datastax/graph/fluent/__init__.py` | Refined | Copyright DataStax, Inc. |
| `datastax/graph/fluent/_predicates.pyi` | `cassandra/datastax/graph/fluent/_predicates.py` | Same declarations | Copyright DataStax, Inc. |
| `datastax/graph/fluent/_query.pyi` | `cassandra/datastax/graph/fluent/_query.py` | Refined | Copyright DataStax, Inc. |
| `datastax/graph/fluent/_serializers.pyi` | `cassandra/datastax/graph/fluent/_serializers.py` | Refined | Copyright DataStax, Inc. |
| `datastax/graph/fluent/predicates.pyi` | `cassandra/datastax/graph/fluent/predicates.py` | Same declarations | Copyright DataStax, Inc. |
| `datastax/graph/fluent/query.pyi` | `cassandra/datastax/graph/fluent/query.py` | Same declarations | Copyright DataStax, Inc. |
| `datastax/graph/fluent/serializers.pyi` | `cassandra/datastax/graph/fluent/serializers.py` | Same declarations | Copyright DataStax, Inc. |
| `datastax/graph/graphson.pyi` | `cassandra/datastax/graph/graphson.py` | Refined | Copyright DataStax, Inc. |
| `datastax/graph/query.pyi` | `cassandra/datastax/graph/query.py` | Refined | Copyright DataStax, Inc. |
| `datastax/graph/types.pyi` | `cassandra/datastax/graph/types.py` | Refined | Copyright DataStax, Inc. |
| `deserializers.pyi` | `cassandra/deserializers.pyx`, `cassandra/deserializers.pxd` | Refined | Copyright DataStax, Inc. |
| `driver_config.pyi` | `cassandra/driver_config.py` | Same declarations | Copyright 2026 ScyllaDB, Inc. |
| `encoder.pyi` | `cassandra/encoder.py` | Same declarations | Copyright DataStax, Inc. |
| `graph/__init__.pyi` | `cassandra/graph/__init__.py` | Same declarations | Copyright DataStax, Inc. |
| `graph/graphson.pyi` | `cassandra/graph/graphson.py` | Same declarations | Copyright DataStax, Inc. |
| `graph/query.pyi` | `cassandra/graph/query.py` | Same declarations | Copyright DataStax, Inc. |
| `graph/types.pyi` | `cassandra/graph/types.py` | Same declarations | Copyright DataStax, Inc. |
| `io/__init__.pyi` | `cassandra/io/__init__.py` | Same declarations | Copyright DataStax, Inc. |
| `io/asyncioreactor.pyi` | `cassandra/io/asyncioreactor.py` | Refined | No file notice |
| `io/asyncorereactor.pyi` | `cassandra/io/asyncorereactor.py` | Refined | Copyright DataStax, Inc. |
| `io/libevreactor.pyi` | `cassandra/io/libevreactor.py` | Refined | Copyright DataStax, Inc. |
| `io/libevwrapper.pyi` | `cassandra/io/libevwrapper.c` | Refined | No file notice |
| `ioutils.pyi` | `cassandra/ioutils.pyx` | Same declarations | Copyright DataStax, Inc. |
| `lwt_info.pyi` | `cassandra/lwt_info.py` | Same declarations | Copyright 2020 ScyllaDB, Inc. |
| `marshal.pyi` | `cassandra/marshal.py` | Same declarations | Copyright DataStax, Inc. |
| `metadata.pyi` | `cassandra/metadata.py` | Refined | Copyright DataStax, Inc. |
| `metrics.pyi` | `cassandra/metrics.py` | Same declarations | Copyright DataStax, Inc. |
| `murmur3.pyi` | `cassandra/murmur3.py` | Refined | No file notice |
| `numpy_parser.pyi` | `cassandra/numpy_parser.pyx` | Refined | Copyright DataStax, Inc. |
| `numpy_support.pyi` | `cassandra/numpy_support.py` | Same declarations | No file notice |
| `obj_parser.pyi` | `cassandra/obj_parser.pyx` | Refined | Copyright DataStax, Inc. |
| `parsing.pyi` | `cassandra/parsing.pyx`, `cassandra/parsing.pxd` | Refined | Copyright DataStax, Inc. |
| `policies.pyi` | `cassandra/policies.py` | Refined | Copyright DataStax, Inc. |
| `pool.pyi` | `cassandra/pool.py` | Refined | Copyright DataStax, Inc. |
| `protocol.pyi` | `cassandra/protocol.py` | Refined | Copyright DataStax, Inc. |
| `protocol_features.pyi` | `cassandra/protocol_features.py` | Same declarations | No file notice |
| `query.pyi` | `cassandra/query.py` | Refined | Copyright DataStax, Inc. |
| `row_parser.pyi` | `cassandra/row_parser.pyx` | Refined | Copyright DataStax, Inc. |
| `scylla/__init__.pyi` | `cassandra/scylla/__init__.py` | Same declarations | No file notice |
| `segment.pyi` | `cassandra/segment.py` | Same declarations | Copyright DataStax, Inc. |
| `shard_info.pyi` | `cassandra/shard_info.py` | Refined | Copyright 2020 ScyllaDB, Inc. |
| `ssl_session_cache.pyi` | `cassandra/ssl_session_cache.py` | Same declarations | Copyright 2026 ScyllaDB, Inc. |
| `tablets.pyi` | `cassandra/tablets.py` | Same declarations | No file notice |
| `timestamps.pyi` | `cassandra/timestamps.py` | Same declarations | Copyright DataStax, Inc. |
| `type_codes.pyi` | `cassandra/type_codes.py`, `cassandra/type_codes.pxd` | Same declarations | Copyright DataStax, Inc. |
| `util.pyi` | `cassandra/util.py` | Refined | Copyright DataStax, Inc. |
