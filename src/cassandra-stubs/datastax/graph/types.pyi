# SPDX-License-Identifier: Apache-2.0
#
# Copyright DataStax, Inc.
# Copyright (C) 2026 Cytanix Ltd. (original stub contributions only)
#
# Modified by Cytanix Ltd. for scylla-driver-stubs as typing-only declarations.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/datastax/graph/types.py

from _typeshed import Incomplete

__all__ = ['Element', 'Vertex', 'Edge', 'VertexProperty', 'Path', 'T']

class Element:
    element_type: Incomplete
    _attrs: Incomplete
    id: Incomplete
    label: Incomplete
    type: Incomplete
    properties: Incomplete
    def __init__(self, id, label, type, properties) -> None: ...
    @staticmethod
    def _extract_properties(properties): ...
    def __eq__(self, other): ...
    def __str__(self) -> str: ...

class Vertex(Element):
    element_type: str
    @staticmethod
    def _extract_properties(properties): ...
    def __repr__(self) -> str: ...

class VertexProperty:
    label: Incomplete
    value: Incomplete
    properties: Incomplete
    def __init__(self, label, value, properties=None) -> None: ...
    def __eq__(self, other): ...
    def __repr__(self) -> str: ...

class Edge(Element):
    element_type: str
    _attrs: Incomplete
    inV: Incomplete
    inVLabel: Incomplete
    outV: Incomplete
    outVLabel: Incomplete
    def __init__(self, id, label, type, properties, inV, inVLabel, outV, outVLabel) -> None: ...
    def __repr__(self) -> str: ...

class Path:
    labels: Incomplete
    objects: Incomplete
    def __init__(self, labels, objects) -> None: ...
    def __eq__(self, other): ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...

class T:
    id_: T
    name_to_value: dict[str, T]
    name: Incomplete
    val: Incomplete
    id: Incomplete
    key: Incomplete
    label: Incomplete
    value: Incomplete
    def __init__(self, name, val) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
