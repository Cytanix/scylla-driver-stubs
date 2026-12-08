from asyncio import AbstractEventLoop
from collections.abc import Iterator
from typing_extensions import assert_type

from cassandra.bytesio import BytesIOReader
from cassandra.cqlengine import columns
from cassandra.cqlengine.models import Model
from cassandra.cqlengine.query import ModelQuerySet
from cassandra.datastax.graph.types import Vertex
from cassandra.graph.query import GraphOptions, Result, SimpleGraphStatement
from cassandra.io.asyncioreactor import AsyncioTimer
from cassandra.io.libevwrapper import Loop, Timer
from cassandra.obj_parser import LazyParser, ListParser
from cassandra.parsing import ParseDesc


class Account(Model):
    account_id = columns.Integer(primary_key=True)


def account_by_id(account_id: int) -> Account | None:
    query = assert_type(Account.objects.filter(account_id=account_id), ModelQuerySet[Account])
    return assert_type(query.limit(1).first(), Account | None)


def graph_query() -> str:
    options = GraphOptions(graph_name="movies")
    options.graph_source = "g"
    assert_type(options.graph_source, bytes | None)
    assert_type(Result({"id": "writer"}).as_vertex(), Vertex)
    return assert_type(SimpleGraphStatement("g.V()").query, str)


def schedule(loop: AbstractEventLoop, ev_loop: Loop) -> None:
    timer = AsyncioTimer(0.1, lambda: None, loop)
    timer.cancel()
    watcher = Timer(ev_loop, lambda: None)
    watcher.start(0.1)
    watcher.stop()


def decode(reader: BytesIOReader, desc: ParseDesc) -> list[tuple[object, ...]]:
    assert_type(LazyParser().parse_rows(reader, desc), Iterator[tuple[object, ...]])
    return assert_type(ListParser().parse_rows(reader, desc), list[tuple[object, ...]])
