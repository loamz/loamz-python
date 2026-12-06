"""`AgentsClient(endpoint, credential)`: Loamz Agents.

Every call of the API is on `client.api`, made from the API description (see `loamz.core.operations`). What is written by hand here is
what a generated call cannot be: the streaming answer of a conversation, the audit trail as a pager, signing in from the environment,
and `Agent`, the few lines that make asking an agent one call.

    client = AgentsClient.from_env()    # LOAMZ_URL, LOAMZ_TOKEN or LOAMZ_TOKEN_FILE (or a profile), LOAMZ_WORKSPACE
    agent = Agent.create(client, "analyst", instructions="You answer questions about taxi trips.", publish=True)
    print(agent.ask("How many trips were there in June?"))
"""

from __future__ import annotations

import os
from collections.abc import AsyncIterator, Iterator

import httpx

from loamz.agents import events
from loamz.agents._generated.models import (
    EntryList,
    EntryView,
    NewAgent,
    NewMessage,
    NewThread,
    PublishAgent,
)
from loamz.agents._generated.types import UNSET
from loamz.agents.events import Event
from loamz.core.credentials import TokenSource
from loamz.core.operations import AsyncOperations, Operations
from loamz.core.paging import AsyncItemPaged, ItemPaged
from loamz.core.transport import AsyncTransport, RetryPolicy, SyncTransport
from loamz.identity import DefaultLoamzCredential, default_endpoint

PACKAGE = "loamz.agents._generated"
#: Operations whose answer is a stream: they have methods of their own here.
STREAMING = frozenset({"threads_send_message", "threads_run_events"})
WORKSPACE_ENV = "LOAMZ_WORKSPACE"


def _base(workspace: str, thread: str) -> str:
    return f"/api/v1/workspaces/{workspace}/threads/{thread}"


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
        #: The workspace `chat`, `resume`, `audit` and `Agent` use when none is given.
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

    def chat(self, thread: str, text: str, *, workspace: str | None = None) -> Iterator[Event]:
        """Says `text` in a conversation and yields what the run tells as it happens, ending with `run.completed` or `run.failed`."""
        response = self._t.send(
            "POST",
            f"{_base(_workspace(workspace, self.workspace), thread)}/messages",
            json=NewMessage(text=text).to_dict(),
            idempotent=False,
            stream=True,
        )
        return self._stream(response)

    def resume(
        self, thread: str, run: str, after: int = 0, *, workspace: str | None = None
    ) -> Iterator[Event]:
        """Carries on reading a run from the event after `after` (a connection that dropped, or a run started elsewhere)."""
        response = self._t.send(
            "GET",
            f"{_base(_workspace(workspace, self.workspace), thread)}/runs/{run}/events",
            params={"after": after},
            stream=True,
        )
        return self._stream(response)

    def audit(self, *, workspace: str | None = None, limit: int = 100) -> ItemPaged[EntryView]:
        """The workspace's audit trail, oldest first, fetched a page at a time as you iterate. Admins only."""
        ws = _workspace(workspace, self.workspace)

        def page(token: str | None) -> tuple[list[EntryView], str | None]:
            got: EntryList = self.api.audit_list(ws, after=int(token or 0), limit=limit)
            return got.items, _next(got)

        return ItemPaged(page)

    def _stream(self, response: httpx.Response) -> Iterator[Event]:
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
        self, thread: str, text: str, *, workspace: str | None = None
    ) -> AsyncIterator[Event]:
        response = await self._t.send(
            "POST",
            f"{_base(_workspace(workspace, self.workspace), thread)}/messages",
            json=NewMessage(text=text).to_dict(),
            idempotent=False,
            stream=True,
        )
        async for event in self._stream(response):
            yield event

    async def resume(
        self, thread: str, run: str, after: int = 0, *, workspace: str | None = None
    ) -> AsyncIterator[Event]:
        response = await self._t.send(
            "GET",
            f"{_base(_workspace(workspace, self.workspace), thread)}/runs/{run}/events",
            params={"after": after},
            stream=True,
        )
        async for event in self._stream(response):
            yield event

    def audit(self, *, workspace: str | None = None, limit: int = 100) -> AsyncItemPaged[EntryView]:
        ws = _workspace(workspace, self.workspace)

        async def page(token: str | None) -> tuple[list[EntryView], str | None]:
            got: EntryList = await self.api.audit_list(ws, after=int(token or 0), limit=limit)
            return got.items, _next(got)

        return AsyncItemPaged(page)

    async def _stream(self, response: httpx.Response) -> AsyncIterator[Event]:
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
        catalogs: list[str] | None = None,
        knowledge: list[str] | None = None,
        skills: list[str] | None = None,
        publish: bool = False,
        workspace: str | None = None,
    ) -> Agent:
        """Makes an agent (its first version), and publishes it to the workspace when asked."""
        ws = _workspace(workspace, client.workspace)
        body = NewAgent(
            instructions=instructions,
            name=name,
            tools=UNSET if tools is None else tools,
            catalogs=UNSET if catalogs is None else catalogs,
            knowledge=UNSET if knowledge is None else knowledge,
            skills=UNSET if skills is None else skills,
        )
        made = client.api.agents_create(ws, body=body)
        if publish:
            client.api.agents_publish(ws, made.id, body=PublishAgent(version=1))
        return cls(client, made.id, ws)

    def ask(self, text: str, *, thread: str | None = None) -> str:
        """Says `text` to the agent and returns its answer (in a new conversation unless `thread` is given)."""
        thread_id: str = (
            thread
            if thread is not None
            else self.client.api.threads_create(self.workspace, body=NewThread(agent_id=self.id)).id
        )
        answer: list[str] = []
        for event in self.client.chat(thread_id, text, workspace=self.workspace):
            answer.append(event.text)
            if isinstance(event.body, events.StreamEventType5):
                raise RuntimeError(event.body.reason)
        return "".join(answer)
