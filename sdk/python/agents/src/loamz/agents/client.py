"""`AgentsClient(endpoint, credential)`: Loamz Agents.

Every call of the API is on `client.api`, made from the API description (see `loamz.core.operations`). What is written by hand here is
what a generated call cannot be: the streaming answer of a conversation, and `Agent`, the few lines that make asking an agent one call.

    client = AgentsClient("https://agents.example.com", DefaultLoamzCredential())
    agent = Agent.create(client, "w1", "analyst", instructions="You answer questions about taxi trips.", publish=True)
    print(agent.ask("How many trips were there in June?"))
"""

from __future__ import annotations

from collections.abc import AsyncIterator, Iterator

import httpx

from loamz.agents import events
from loamz.agents._generated.models import NewAgent, NewThread, PublishAgent
from loamz.agents.events import Event
from loamz.core.credentials import TokenSource
from loamz.core.operations import AsyncOperations, Operations
from loamz.core.transport import AsyncTransport, RetryPolicy, SyncTransport

PACKAGE = "loamz.agents._generated"
#: Operations whose answer is a stream: they have methods of their own here.
STREAMING = frozenset({"threads_send_message", "threads_run_events"})


def _base(workspace: str, thread: str) -> str:
    return f"/api/v1/workspaces/{workspace}/threads/{thread}"


class AgentsClient:
    def __init__(
        self,
        endpoint: str,
        credential: TokenSource = None,
        *,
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

    def __enter__(self) -> AgentsClient:
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()

    def close(self) -> None:
        self._t.close()

    def chat(self, workspace: str, thread: str, text: str) -> Iterator[Event]:
        """Says `text` in a conversation and yields what the run tells as it happens, ending with `run.completed` or `run.failed`."""
        response = self._t.send(
            "POST",
            f"{_base(workspace, thread)}/messages",
            json={"text": text},
            idempotent=False,
            stream=True,
        )
        return self._stream(response)

    def resume(self, workspace: str, thread: str, run: str, after: int = 0) -> Iterator[Event]:
        """Carries on reading a run from the event after `after` (a connection that dropped, or a run started elsewhere)."""
        response = self._t.send(
            "GET",
            f"{_base(workspace, thread)}/runs/{run}/events",
            params={"after": after},
            stream=True,
        )
        return self._stream(response)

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

    async def __aenter__(self) -> AsyncAgentsClient:
        return self

    async def __aexit__(self, *exc: object) -> None:
        await self.close()

    async def close(self) -> None:
        await self._t.close()

    async def chat(self, workspace: str, thread: str, text: str) -> AsyncIterator[Event]:
        response = await self._t.send(
            "POST",
            f"{_base(workspace, thread)}/messages",
            json={"text": text},
            idempotent=False,
            stream=True,
        )
        async for event in self._stream(response):
            yield event

    async def resume(
        self, workspace: str, thread: str, run: str, after: int = 0
    ) -> AsyncIterator[Event]:
        response = await self._t.send(
            "GET",
            f"{_base(workspace, thread)}/runs/{run}/events",
            params={"after": after},
            stream=True,
        )
        async for event in self._stream(response):
            yield event

    async def _stream(self, response: httpx.Response) -> AsyncIterator[Event]:
        try:
            await self._t.check(response)
            async for event in events.aread(response):
                yield event
        finally:
            await response.aclose()


class Agent:
    """One agent of a workspace, to talk to."""

    def __init__(self, client: AgentsClient, workspace: str, id: str) -> None:
        self.client, self.workspace, self.id = client, workspace, id

    @classmethod
    def create(
        cls,
        client: AgentsClient,
        workspace: str,
        name: str,
        *,
        instructions: str,
        tools: list[str] | None = None,
        catalogs: list[str] | None = None,
        knowledge: list[str] | None = None,
        publish: bool = False,
    ) -> Agent:
        """Makes an agent (its first version), and publishes it to the workspace when asked."""
        body = NewAgent(instructions=instructions, name=name)
        for field, value in (("tools", tools), ("catalogs", catalogs), ("knowledge", knowledge)):
            if value is not None:
                setattr(body, field, value)
        made = client.api.agents_create(workspace, body=body)
        if publish:
            client.api.agents_publish(workspace, made.id, body=PublishAgent(version=1))
        return cls(client, workspace, made.id)

    def ask(self, text: str, *, thread: str | None = None) -> str:
        """Says `text` to the agent and returns its answer (in a new conversation unless `thread` is given)."""
        if thread is None:
            thread = self.client.api.threads_create(
                self.workspace, body=NewThread(agent_id=self.id)
            ).id
        answer: list[str] = []
        for event in self.client.chat(self.workspace, thread, text):
            answer.append(event.text)
            if event.name == "run.failed":
                raise RuntimeError(str(event.data.get("reason", "the run failed")))
        return "".join(answer)
