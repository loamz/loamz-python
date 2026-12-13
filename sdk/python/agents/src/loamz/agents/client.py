"""`AgentsClient(endpoint, credential)`: Loamz Agents.

Every call of the API is on `client.api`, made from the API description (see `loamz.core.operations`). What is written by hand here is
what a generated call cannot be: the stream of a conversation, the audit trail as a pager, signing in from the environment,
and `Agent`, the few lines that make asking an agent one call.

    client = AgentsClient.from_env()    # LOAMZ_URL, LOAMZ_TOKEN or LOAMZ_TOKEN_FILE (or a profile), LOAMZ_WORKSPACE
    agent = Agent.create(client, "analyst", instructions="You answer questions about taxi trips.", publish=True)
    print(agent.ask("How many trips were there in June?"))
"""

from __future__ import annotations

import os
from collections.abc import AsyncGenerator, AsyncIterator, Generator, Iterator
from contextlib import aclosing, closing

import httpx

from loamz.agents import events
from loamz.agents._generated.models import (
    AgentDefinitionConnections,
    EntryList,
    EntryView,
    NewAgent,
    NewMessageBody,
    NewSessionBody,
    PublishAgent,
    SessionDetail,
    SessionState,
)
from loamz.agents._generated.types import UNSET
from loamz.agents.events import Event, RunCompleted, RunFailed, RunWaiting, Turn
from loamz.core.credentials import TokenSource
from loamz.core.exceptions import ServiceUnavailableError
from loamz.core.operations import AsyncOperations, Operations
from loamz.core.paging import AsyncItemPaged, ItemPaged
from loamz.core.transport import AsyncTransport, RetryPolicy, SyncTransport
from loamz.identity import DefaultLoamzCredential, default_endpoint

PACKAGE = "loamz.agents._generated"
#: Operations whose answer is a stream: they have methods of their own here.
STREAMING = frozenset({"sessions_live"})
#: Seconds to wait before coming back to a stream that broke.
PAUSE = 1.0
#: How a stream breaks: the connection is lost, or the server cannot be reached for a moment.
BROKEN = (httpx.TransportError, ServiceUnavailableError)
WAITS = "the agent waits for a decision: see `asks` of the conversation, and answer with `api.approvals_decide`"
WORKSPACE_ENV = "LOAMZ_WORKSPACE"


def _live(workspace: str, session: str) -> str:
    return f"/api/v1/workspaces/{workspace}/sessions/{session}/live"


def _after(after: int | None) -> dict[str, int]:
    return {} if after is None else {"after": after}


def _endpoint() -> str:
    endpoint = default_endpoint()
    if endpoint is None:
        raise LookupError(
            "no Loamz Agents address: set LOAMZ_URL (or add `endpoint` to a profile in ~/.loamz/config)"
        )
    return endpoint


def _workspace(given: str | None, default: str | None) -> str:
    chosen = given or default
    if not chosen:
        raise LookupError(f"no workspace: pass one, or set {WORKSPACE_ENV}")
    return chosen


def _next(page: EntryList) -> str | None:
    return None if page.next_ is UNSET or page.next_ is None else str(page.next_)


class AgentsClient:
    def __init__(
        self,
        endpoint: str,
        credential: TokenSource = None,
        *,
        workspace: str | None = None,
        timeout: float = 600,
        retry: RetryPolicy | None = RetryPolicy(),
        transport: httpx.BaseTransport | None = None,
    ) -> None:
        self._t = SyncTransport(
            base_url=endpoint.rstrip("/"),
            credential=credential,
            timeout=timeout,
            retry=retry,
            transport=transport,
        )
        self.api = Operations(self._t, PACKAGE, STREAMING)
        #: The workspace `chat`, `live`, `audit` and `Agent` use when none is given.
        self.workspace = workspace

    @classmethod
    def from_env(
        cls, *, timeout: float = 600, retry: RetryPolicy | None = RetryPolicy()
    ) -> AgentsClient:
        """The client the environment describes: `LOAMZ_URL`, a credential (`LOAMZ_TOKEN`, `LOAMZ_TOKEN_FILE`, a service account
        or a `~/.loamz/config` profile) and `LOAMZ_WORKSPACE`."""
        return cls(
            _endpoint(),
            DefaultLoamzCredential(),
            workspace=os.environ.get(WORKSPACE_ENV) or None,
            timeout=timeout,
            retry=retry,
        )

    def __enter__(self) -> AgentsClient:
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()

    def close(self) -> None:
        self._t.close()

    def chat(self, session: str, text: str, *, workspace: str | None = None) -> Iterator[Event]:
        """Says `text` in a conversation and yields what the agent does with it as it happens, ending with `run.completed`,
        `run.waiting` (a person has to decide) or `run.failed`. A connection that drops is taken up again. If the answer ended in the
        meantime, the last event is `session.changed`: read it with `api.sessions_get`. After `message.reset`, forget the text so far."""
        ws = _workspace(workspace, self.workspace)
        turn = Turn(self.api.sessions_send(ws, session, body=NewMessageBody(text=text)))
        while True:
            try:
                with closing(self.live(session, turn.seen, workspace=ws)) as happening:
                    for event in happening:
                        if turn.take(event):
                            yield event
                        if turn.over:
                            return
                        if turn.behind:
                            break
            except BROKEN:
                pass
            self._t.sleep(PAUSE)
            if (end := turn.look(self.api.sessions_get(ws, session))) is not None:
                yield end
                return

    def live(
        self, session: str, after: int | None = None, *, workspace: str | None = None
    ) -> Generator[Event]:
        """Everything that happens in a conversation, whoever or whatever made the agent work, after the event `after` (or from now
        on). It ends when the server ends it; go on with the `id` of the last event."""
        url = _live(_workspace(workspace, self.workspace), session)
        return self._stream(self._t.send("GET", url, params=_after(after), stream=True))

    def audit(self, *, workspace: str | None = None, limit: int = 100) -> ItemPaged[EntryView]:
        """The workspace's audit trail, oldest first, fetched a page at a time as you iterate. Admins only."""
        ws = _workspace(workspace, self.workspace)

        def page(token: str | None) -> tuple[list[EntryView], str | None]:
            got: EntryList = self.api.audit_list(ws, after=int(token or 0), limit=limit)
            return got.items, _next(got)

        return ItemPaged(page)

    def _stream(self, response: httpx.Response) -> Generator[Event]:
        try:
            self._t.check(response)
            yield from events.read(response)
        finally:
            response.close()


class AsyncAgentsClient:
    def __init__(
        self,
        endpoint: str,
        credential: TokenSource = None,
        *,
        workspace: str | None = None,
        timeout: float = 600,
        retry: RetryPolicy | None = RetryPolicy(),
        transport: httpx.AsyncBaseTransport | None = None,
    ) -> None:
        self._t = AsyncTransport(
            base_url=endpoint.rstrip("/"),
            credential=credential,
            timeout=timeout,
            retry=retry,
            transport=transport,
        )
        self.api = AsyncOperations(self._t, PACKAGE, STREAMING)
        self.workspace = workspace

    @classmethod
    def from_env(
        cls, *, timeout: float = 600, retry: RetryPolicy | None = RetryPolicy()
    ) -> AsyncAgentsClient:
        """Like `AgentsClient.from_env`."""
        return cls(
            _endpoint(),
            DefaultLoamzCredential(),
            workspace=os.environ.get(WORKSPACE_ENV) or None,
            timeout=timeout,
            retry=retry,
        )

    async def __aenter__(self) -> AsyncAgentsClient:
        return self

    async def __aexit__(self, *exc: object) -> None:
        await self.close()

    async def close(self) -> None:
        await self._t.close()

    async def chat(
        self, session: str, text: str, *, workspace: str | None = None
    ) -> AsyncIterator[Event]:
        """Like `AgentsClient.chat`."""
        ws = _workspace(workspace, self.workspace)
        turn = Turn(await self.api.sessions_send(ws, session, body=NewMessageBody(text=text)))
        while True:
            try:
                async with aclosing(self.live(session, turn.seen, workspace=ws)) as happening:
                    async for event in happening:
                        if turn.take(event):
                            yield event
                        if turn.over:
                            return
                        if turn.behind:
                            break
            except BROKEN:
                pass
            await self._t.sleep(PAUSE)
            if (end := turn.look(await self.api.sessions_get(ws, session))) is not None:
                yield end
                return

    async def live(
        self, session: str, after: int | None = None, *, workspace: str | None = None
    ) -> AsyncGenerator[Event]:
        """Like `AgentsClient.live`."""
        url = _live(_workspace(workspace, self.workspace), session)
        response = await self._t.send("GET", url, params=_after(after), stream=True)
        async with aclosing(self._stream(response)) as happening:
            async for event in happening:
                yield event

    def audit(self, *, workspace: str | None = None, limit: int = 100) -> AsyncItemPaged[EntryView]:
        ws = _workspace(workspace, self.workspace)

        async def page(token: str | None) -> tuple[list[EntryView], str | None]:
            got: EntryList = await self.api.audit_list(ws, after=int(token or 0), limit=limit)
            return got.items, _next(got)

        return AsyncItemPaged(page)

    async def _stream(self, response: httpx.Response) -> AsyncGenerator[Event]:
        try:
            await self._t.check(response)
            async for event in events.aread(response):
                yield event
        finally:
            await response.aclose()


class Agent:
    """One agent of a workspace, to talk to."""

    def __init__(self, client: AgentsClient, id: str, workspace: str | None = None) -> None:
        self.client, self.id = client, id
        self.workspace = _workspace(workspace, client.workspace)

    @classmethod
    def create(
        cls,
        client: AgentsClient,
        name: str,
        *,
        instructions: str,
        tools: list[str] | None = None,
        connections: dict[str, list[str]] | None = None,
        knowledge: list[str] | None = None,
        skills: list[str] | None = None,
        publish: bool = False,
        workspace: str | None = None,
    ) -> Agent:
        """Makes an agent (its first version), and publishes it to the workspace when asked.

        `connections` says which parts of the workspace's connections it may use, by what their tools are named after:
        `{"loamz-data": ["<catalog id>"]}`.
        """
        ws = _workspace(workspace, client.workspace)
        body = NewAgent(
            instructions=instructions,
            name=name,
            tools=UNSET if tools is None else tools,
            connections=UNSET
            if connections is None
            else AgentDefinitionConnections.from_dict(connections),
            knowledge=UNSET if knowledge is None else knowledge,
            skills=UNSET if skills is None else skills,
        )
        made = client.api.agents_create(ws, body=body)
        if publish:
            client.api.agents_publish(ws, made.id, body=PublishAgent(version=1))
        return cls(client, made.id, ws)

    def ask(self, text: str, *, session: str | None = None) -> str:
        """Says `text` to the agent and returns its answer (in a new conversation unless `session` is given)."""
        api, ws = self.client.api, self.workspace
        if session is None:
            session = api.sessions_create(ws, body=NewSessionBody(agent_id=self.id)).id
        for event in self.client.chat(session, text, workspace=ws):
            match event.body:
                case RunCompleted():
                    return event.body.text
                case RunFailed():
                    raise RuntimeError(event.body.reason)
                case RunWaiting():
                    raise RuntimeError(WAITS)
        return _answer(api.sessions_get(ws, session))


def _answer(at: SessionDetail) -> str:
    """The answer as the conversation has it, when it ended while nobody listened."""
    if at.state is SessionState.WAITING:
        raise RuntimeError(WAITS)
    if at.failure:
        raise RuntimeError(at.failure)
    return next((m.text for m in reversed(at.messages) if m.role == "assistant"), "")
