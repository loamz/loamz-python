"""What a streaming run tells, read from server-sent events: `run.started`, `message.delta`, `tool.started`, `tool.finished` and
then `run.completed` or `run.failed`. The server-sent format is a dozen lines, written here; what each event carries is the
generated `StreamEvent` of the API description."""

from __future__ import annotations

import json
from collections.abc import AsyncIterator, Iterator
from dataclasses import dataclass

import httpx

from loamz.agents._generated.models import (
    StreamEventType0,
    StreamEventType1,
    StreamEventType2,
    StreamEventType3,
    StreamEventType4,
    StreamEventType5,
)

StreamEvent = (
    StreamEventType0
    | StreamEventType1
    | StreamEventType2
    | StreamEventType3
    | StreamEventType4
    | StreamEventType5
)
"""One event, as the generated model of its kind (`run.started` is `StreamEventType0`, ... `run.failed` is `StreamEventType5`)."""

END = ("run.completed", "run.failed")


def _body(data: object) -> StreamEvent | None:
    """The generated model for an event's data; None for a kind this client does not know (a newer server)."""
    if not isinstance(data, dict):
        return None
    match data.get("type"):
        case "run.started":
            return StreamEventType0.from_dict(data)
        case "message.delta":
            return StreamEventType1.from_dict(data)
        case "tool.started":
            return StreamEventType2.from_dict(data)
        case "tool.finished":
            return StreamEventType3.from_dict(data)
        case "run.completed":
            return StreamEventType4.from_dict(data)
        case "run.failed":
            return StreamEventType5.from_dict(data)
    return None


@dataclass(frozen=True)
class Event:
    #: The event's number in its run; pass the last one seen to `resume` to carry on from there.
    id: int
    body: StreamEvent

    @property
    def name(self) -> str:
        return str(self.body.type_)

    @property
    def text(self) -> str:
        """The piece of the answer this event carries (only `message.delta` has one)."""
        return self.body.text if isinstance(self.body, StreamEventType1) else ""

    @property
    def ends_the_run(self) -> bool:
        return self.name in END


class _Parser:
    """The server-sent-events line format: `feed` each line, then `finish`; each returns an event once one is complete."""

    def __init__(self) -> None:
        self._ident = ""
        self._data: list[str] = []

    def _event(self) -> Event | None:
        data, ident = self._data, self._ident
        self._ident, self._data = "", []
        if not data:
            return None
        try:
            body = _body(json.loads("\n".join(data)))
        except ValueError:
            return None
        return None if body is None else Event(int(ident) if ident.isdigit() else 0, body)

    def feed(self, line: str) -> Event | None:
        if line == "":
            return self._event()
        if line.startswith(":"):
            return None
        key, _, value = line.partition(":")
        value = value.removeprefix(" ")
        if key == "id":
            self._ident = value
        elif key == "data":
            self._data.append(value)
        return None

    def finish(self) -> Event | None:
        return self._event()


def read(response: httpx.Response) -> Iterator[Event]:
    parser = _Parser()
    for line in response.iter_lines():
        if (event := parser.feed(line)) is not None:
            yield event
    if (event := parser.finish()) is not None:
        yield event


async def aread(response: httpx.Response) -> AsyncIterator[Event]:
    parser = _Parser()
    async for line in response.aiter_lines():
        if (event := parser.feed(line)) is not None:
            yield event
    if (event := parser.finish()) is not None:
        yield event
