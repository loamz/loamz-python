"""What happens in a conversation, read from server-sent events: `message.taken`, `run.started`, `message.delta`, `tool.started`,
`tool.finished` and then `run.completed`, `run.waiting` or `run.failed`. The server-sent format is a dozen lines, written here; what
each event carries is the generated `StreamEvent` of the API description."""

from __future__ import annotations

import json
from collections.abc import AsyncIterator, Iterator
from dataclasses import dataclass

import httpx

from loamz.agents._generated.models import (
    Accepted,
    SessionDetail,
    SessionState,
)
from loamz.agents._generated.models import (
    StreamEventType0 as MessageTaken,
)
from loamz.agents._generated.models import (
    StreamEventType1 as RunStarted,
)
from loamz.agents._generated.models import (
    StreamEventType2 as MessageDelta,
)
from loamz.agents._generated.models import (
    StreamEventType3 as MessageReset,
)
from loamz.agents._generated.models import (
    StreamEventType4 as ToolStarted,
)
from loamz.agents._generated.models import (
    StreamEventType5 as ToolFinished,
)
from loamz.agents._generated.models import (
    StreamEventType6 as RunCompleted,
)
from loamz.agents._generated.models import (
    StreamEventType7 as RunWaiting,
)
from loamz.agents._generated.models import (
    StreamEventType8 as RunFailed,
)
from loamz.agents._generated.models import (
    StreamEventType9 as SessionChanged,
)
from loamz.agents._generated.models.stream_event_type_9_type import StreamEventType9Type

StreamEvent = (
    MessageTaken
    | RunStarted
    | MessageDelta
    | MessageReset
    | ToolStarted
    | ToolFinished
    | RunCompleted
    | RunWaiting
    | RunFailed
    | SessionChanged
)
"""One event. The generator numbers the kinds; here they have names."""


def _body(data: object) -> StreamEvent | None:
    """The generated model for an event's data; None for a kind this client does not know (a newer server)."""
    if not isinstance(data, dict):
        return None
    match data.get("type"):
        case "message.taken":
            return MessageTaken.from_dict(data)
        case "run.started":
            return RunStarted.from_dict(data)
        case "message.delta":
            return MessageDelta.from_dict(data)
        case "message.reset":
            return MessageReset.from_dict(data)
        case "tool.started":
            return ToolStarted.from_dict(data)
        case "tool.finished":
            return ToolFinished.from_dict(data)
        case "run.completed":
            return RunCompleted.from_dict(data)
        case "run.waiting":
            return RunWaiting.from_dict(data)
        case "run.failed":
            return RunFailed.from_dict(data)
        case "session.changed":
            return SessionChanged.from_dict(data)
    return None


@dataclass(frozen=True)
class Event:
    #: The event's number in its conversation; pass the last one seen to `live` to carry on from there.
    id: int
    body: StreamEvent

    @property
    def name(self) -> str:
        return str(self.body.type_)

    @property
    def text(self) -> str:
        """The piece of the answer this event carries (only `message.delta` has one)."""
        return self.body.text if isinstance(self.body, MessageDelta) else ""

    @property
    def ends_the_run(self) -> bool:
        return isinstance(self.body, RunCompleted | RunWaiting | RunFailed)


class Turn:
    """Which events of a conversation are the answer to one message, and where to go on when the stream broke."""

    def __init__(self, sent: Accepted) -> None:
        self._message = sent.id
        self._taken = False
        #: The number of the last event seen.
        self.seen = sent.live
        self.over = False
        #: Some events are gone: the conversation has to be read.
        self.behind = False

    def take(self, event: Event) -> bool:
        """Whether the event belongs to the answer."""
        self.seen = event.id
        if isinstance(event.body, SessionChanged):
            self.behind = True
            return False
        if isinstance(event.body, MessageTaken) and event.body.id == self._message:
            self._taken = True
        self.over = self._taken and event.ends_the_run
        return self._taken

    def look(self, at: SessionDetail) -> Event | None:
        """After a break: goes on if the agent still works, or says with `session.changed` that the rest is in the conversation."""
        self.behind = False
        if at.state in (SessionState.QUEUED, SessionState.WORKING):
            self._taken |= any(m.id == self._message and not m.unread for m in at.messages)
            return None
        self.over = True
        return Event(at.live, SessionChanged(StreamEventType9Type.SESSION_CHANGED))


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
