"""What a streaming run tells, read from server-sent events: `run.started`, `message.delta`, `tool.started`, `tool.finished` and
then `run.completed` or `run.failed`. Written here because it is a dozen lines of a plain format."""

from __future__ import annotations

import json
from collections.abc import AsyncIterator, Iterator
from dataclasses import dataclass, field
from typing import Any

import httpx

END = ("run.completed", "run.failed")


@dataclass(frozen=True)
class Event:
    name: str
    #: The event's number in its run; pass the last one seen to `resume` to carry on from there.
    id: int
    data: dict[str, Any] = field(default_factory=dict)

    @property
    def text(self) -> str:
        """The piece of the answer this event carries (only `message.delta` has one)."""
        return str(self.data.get("text", "")) if self.name == "message.delta" else ""

    @property
    def ends_the_run(self) -> bool:
        return self.name in END


def _event(name: str, ident: str, data: list[str]) -> Event | None:
    if not name and not data:
        return None
    try:
        body = json.loads("\n".join(data)) if data else {}
    except ValueError:
        body = {"raw": "\n".join(data)}
    return Event(
        name or "message",
        int(ident) if ident.isdigit() else 0,
        body if isinstance(body, dict) else {"value": body},
    )


def read(response: httpx.Response) -> Iterator[Event]:
    name, ident, data = "", "", []
    for line in response.iter_lines():
        if line == "":
            if (event := _event(name, ident, data)) is not None:
                yield event
            name, ident, data = "", "", []
        elif line.startswith(":"):
            continue
        else:
            key, _, value = line.partition(":")
            value = value.removeprefix(" ")
            if key == "event":
                name = value
            elif key == "id":
                ident = value
            elif key == "data":
                data.append(value)
    if (event := _event(name, ident, data)) is not None:
        yield event


async def aread(response: httpx.Response) -> AsyncIterator[Event]:
    name, ident, data = "", "", []
    async for line in response.aiter_lines():
        if line == "":
            if (event := _event(name, ident, data)) is not None:
                yield event
            name, ident, data = "", "", []
        elif line.startswith(":"):
            continue
        else:
            key, _, value = line.partition(":")
            value = value.removeprefix(" ")
            if key == "event":
                name = value
            elif key == "id":
                ident = value
            elif key == "data":
                data.append(value)
    if (event := _event(name, ident, data)) is not None:
        yield event
