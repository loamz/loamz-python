"""The Agents client over a stand-in server: the generated calls run on the shared transport, and a conversation streams."""

import json
from pathlib import Path

import httpx
import pytest
import yaml

from loamz.agents import Agent, AgentsClient
from loamz.agents.client import STREAMING
from loamz.agents.models import AgentList, NewAgent
from loamz.core.exceptions import HttpResponseError

SPEC = Path(__file__).parents[4] / "contracts" / "agents" / "v1" / "openapi.yaml"
WS = "w1"


def client(handler, **kw) -> AgentsClient:
    return AgentsClient(
        "http://agents.test", "token-1", transport=httpx.MockTransport(handler), **kw
    )


def problem(status: int, detail: str) -> httpx.Response:
    return httpx.Response(
        status,
        json={"type": "about:blank", "title": "x", "status": status, "detail": detail},
        headers={"content-type": "application/problem+json"},
    )


def test_every_operation_of_the_api_is_a_method_or_has_a_method_of_its_own():
    spec = yaml.safe_load(SPEC.read_text())
    named = {
        op["operationId"]
        for item in spec["paths"].values()
        for op in item.values()
        if isinstance(op, dict) and "operationId" in op
    }
    with client(lambda r: httpx.Response(200)) as c:
        callable_now = set(dir(c.api))
    assert named - STREAMING == callable_now


def test_a_generated_call_is_signed_and_its_answer_is_a_typed_model():
    seen = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return httpx.Response(
            200,
            json={
                "items": [
                    {
                        "id": "a1",
                        "name": "analyst",
                        "mine": True,
                        "published_version": 1,
                        "latest_version": 1,
                        "created_ms": 1,
                        "updated_ms": 2,
                    }
                ]
            },
        )

    with client(handler) as c:
        listed = c.api.agents_list(WS)
    assert isinstance(listed, AgentList)
    assert listed.items[0].name == "analyst"
    assert seen[0].url.path == f"/api/v1/workspaces/{WS}/agents"
    assert seen[0].headers["authorization"] == "Bearer token-1"
    assert "traceparent" in seen[0].headers


def test_a_body_goes_as_json_and_an_error_is_a_typed_exception():
    sent = []

    def handler(request: httpx.Request) -> httpx.Response:
        sent.append(json.loads(request.content))
        return problem(409, "an agent named analyst exists in this workspace")

    with client(handler) as c, pytest.raises(HttpResponseError) as raised:
        c.api.agents_create(WS, body=NewAgent(instructions="x", name="analyst"))
    assert sent == [{"instructions": "x", "name": "analyst"}]
    assert raised.value.status == 409


def test_a_read_is_retried_when_the_server_is_briefly_unavailable_and_a_write_is_not():
    calls = {"GET": 0, "POST": 0}

    def handler(request: httpx.Request) -> httpx.Response:
        calls[request.method] += 1
        if request.method == "GET" and calls["GET"] == 1:
            return problem(503, "starting")
        if request.method == "POST":
            return problem(503, "starting")
        return httpx.Response(200, json={"items": []})

    from loamz.core.transport import RetryPolicy

    policy = RetryPolicy(backoff=0.0, max_delay=0.0)
    with client(handler, retry=policy) as c:
        c.api.agents_list(WS)
        with pytest.raises(HttpResponseError):
            c.api.agents_create(WS, body=NewAgent(instructions="x", name="a"))
    assert calls == {"GET": 2, "POST": 1}


SSE = (
    'id: 1\nevent: run.started\ndata: {"type":"run.started","run_id":"r1"}\n\n'
    ": keep-alive\n\n"
    'id: 2\nevent: message.delta\ndata: {"type":"message.delta","text":"Hel"}\n\n'
    'id: 3\nevent: message.delta\ndata: {"type":"message.delta","text":"lo"}\n\n'
    'id: 4\nevent: run.completed\ndata: {"type":"run.completed","text":"Hello"}\n\n'
)


def test_a_conversation_streams_its_events_and_can_be_resumed_from_the_last_one_seen():
    urls = []

    def handler(request: httpx.Request) -> httpx.Response:
        urls.append((request.method, request.url.path, request.url.query.decode()))
        return httpx.Response(200, text=SSE, headers={"content-type": "text/event-stream"})

    with client(handler) as c:
        got = list(c.chat(WS, "t1", "hi"))
        again = list(c.resume(WS, "t1", "r1", after=2))
    assert [e.name for e in got] == [
        "run.started",
        "message.delta",
        "message.delta",
        "run.completed",
    ]
    assert "".join(e.text for e in got) == "Hello"
    assert [e.id for e in got] == [1, 2, 3, 4]
    assert got[-1].ends_the_run
    assert urls[0][:2] == ("POST", f"/api/v1/workspaces/{WS}/threads/t1/messages")
    assert urls[1] == ("GET", f"/api/v1/workspaces/{WS}/threads/t1/runs/r1/events", "after=2")
    assert len(again) == 4


def test_a_refused_stream_is_a_typed_exception_before_any_event():
    with client(lambda r: problem(409, "the thread is still answering")) as c:
        with pytest.raises(HttpResponseError) as raised:
            list(c.chat(WS, "t1", "hi"))
    assert raised.value.status == 409


def test_an_agent_is_made_published_and_asked_in_a_new_conversation():
    log = []

    def handler(request: httpx.Request) -> httpx.Response:
        path = request.url.path
        log.append((request.method, path))
        if request.method == "POST" and path.endswith("/agents"):
            return httpx.Response(
                201,
                json={
                    "id": "a1",
                    "name": "analyst",
                    "mine": True,
                    "published_version": 0,
                    "latest_version": 1,
                    "created_ms": 1,
                    "updated_ms": 1,
                },
            )
        if path.endswith("/publish"):
            assert json.loads(request.content) == {"version": 1}
            return httpx.Response(204)
        if path.endswith("/threads"):
            assert json.loads(request.content) == {"agent_id": "a1"}
            return httpx.Response(
                201,
                json={"id": "t1", "title": "", "agent_id": "a1", "created_ms": 1, "updated_ms": 1},
            )
        return httpx.Response(200, text=SSE, headers={"content-type": "text/event-stream"})

    with client(handler) as c:
        agent = Agent.create(c, WS, "analyst", instructions="You analyse.", publish=True)
        assert agent.ask("hi") == "Hello"
    assert [m for m, _ in log] == ["POST", "POST", "POST", "POST"]
