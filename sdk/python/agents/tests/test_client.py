"""The Agents client over a stand-in server: the generated calls run on the shared transport, and a conversation streams."""

import json
from io import BytesIO
from pathlib import Path

import httpx
import pytest
import yaml

from loamz.agents import Agent, AgentsClient
from loamz.agents._generated.types import File
from loamz.agents.client import STREAMING
from loamz.agents.models import AgentList, NewAgent, StreamEventType0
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
                        "summary": "",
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
    'id: 1\nevent: run.started\ndata: {"type":"run.started","run_id":"r1","model":"m"}\n\n'
    ": keep-alive\n\n"
    'id: 2\nevent: message.delta\ndata: {"type":"message.delta","text":"Hel"}\n\n'
    'id: 3\nevent: message.delta\ndata: {"type":"message.delta","text":"lo"}\n\n'
    'id: 4\nevent: run.completed\ndata: {"type":"run.completed","text":"Hello","input_tokens":3,"output_tokens":2}\n\n'
)


def test_a_conversation_streams_its_events_and_can_be_resumed_from_the_last_one_seen():
    urls = []

    def handler(request: httpx.Request) -> httpx.Response:
        urls.append((request.method, request.url.path, request.url.query.decode()))
        return httpx.Response(200, text=SSE, headers={"content-type": "text/event-stream"})

    with client(handler) as c:
        got = list(c.chat("t1", "hi", workspace=WS))
        again = list(c.resume("t1", "r1", after=2, workspace=WS))
    assert [e.name for e in got] == [
        "run.started",
        "message.delta",
        "message.delta",
        "run.completed",
    ]
    assert "".join(e.text for e in got) == "Hello"
    assert [e.id for e in got] == [1, 2, 3, 4]
    assert isinstance(got[0].body, StreamEventType0) and got[0].body.run_id == "r1"
    assert got[-1].ends_the_run
    assert urls[0][:2] == ("POST", f"/api/v1/workspaces/{WS}/threads/t1/messages")
    assert urls[1] == ("GET", f"/api/v1/workspaces/{WS}/threads/t1/runs/r1/events", "after=2")
    assert len(again) == 4


def test_a_refused_stream_is_a_typed_exception_before_any_event():
    with client(lambda r: problem(409, "the thread is still answering")) as c:
        with pytest.raises(HttpResponseError) as raised:
            list(c.chat("t1", "hi", workspace=WS))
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
                    "summary": "",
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
        agent = Agent.create(c, "analyst", instructions="You analyse.", publish=True, workspace=WS)
        assert agent.ask("hi") == "Hello"
    assert [m for m, _ in log] == ["POST", "POST", "POST", "POST"]


def test_a_failed_run_raises_from_ask_and_an_unknown_event_is_skipped():
    failing = (
        'id: 1\nevent: future.thing\ndata: {"type":"future.thing"}\n\n'
        'id: 2\nevent: run.failed\ndata: {"type":"run.failed","reason":"no model"}\n\n'
    )

    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, text=failing, headers={"content-type": "text/event-stream"})

    with client(handler) as c:
        assert [e.name for e in c.chat("t1", "hi", workspace=WS)] == ["run.failed"]
        with pytest.raises(RuntimeError, match="no model"):
            Agent(c, "a1", WS).ask("hi", thread="t1")


def test_the_audit_trail_is_a_pager_that_follows_next():
    afters = []

    def entry(seq: int) -> dict[str, object]:
        return {
            "seq": seq,
            "at_ms": 1,
            "actor": "u",
            "action": "agent.create",
            "target": "a",
            "detail": "",
        }

    def handler(request: httpx.Request) -> httpx.Response:
        after = int(request.url.params["after"])
        afters.append(after)
        if after == 0:
            return httpx.Response(200, json={"items": [entry(1), entry(2)], "next": 2})
        return httpx.Response(200, json={"items": [entry(3)]})

    with client(handler, workspace=WS) as c:
        assert [e.seq for e in c.audit(limit=2)] == [1, 2, 3]
    assert afters == [0, 2]


def test_a_file_goes_as_raw_bytes_and_comes_back_as_bytes():
    seen = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append((request.method, request.headers.get("content-type", ""), request.content))
        if request.method == "GET":
            return httpx.Response(
                200, content=b"a,b\n1,2\n", headers={"content-type": "application/octet-stream"}
            )
        return httpx.Response(204)

    with client(handler) as c:
        c.api.files_write(WS, "files", "x.csv", body=File(payload=BytesIO(b"a,b\n")))
        got = c.api.files_read(WS, "files", "x.csv")
    assert seen[0] == ("PUT", "application/octet-stream", b"a,b\n")
    assert got.payload.read() == b"a,b\n1,2\n"


def test_from_env_reads_the_address_a_token_file_and_the_workspace(monkeypatch, tmp_path):
    token = tmp_path / "token"
    token.write_text("first\n")
    for name in ("LOAMZ_TOKEN", "LOAMZ_CLIENT_ID", "LOAMZ_PROFILE"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("LOAMZ_URL", "http://agents.test/")
    monkeypatch.setenv("LOAMZ_TOKEN_FILE", str(token))
    monkeypatch.setenv("LOAMZ_WORKSPACE", WS)
    seen = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append((request.url.path, request.headers["authorization"]))
        return httpx.Response(200, json={"items": []})

    with AgentsClient.from_env() as c:
        c._t.http = httpx.Client(
            base_url="http://agents.test", transport=httpx.MockTransport(handler)
        )
        assert c.workspace == WS
        c.api.agents_list(WS)
        token.write_text("second\n")  # a refreshed file is the current token
        c.api.agents_list(WS)
    assert seen == [(f"/api/v1/workspaces/{WS}/agents", "Bearer first")] + [
        (f"/api/v1/workspaces/{WS}/agents", "Bearer second")
    ]


def test_without_a_workspace_or_address_the_error_says_what_to_set(monkeypatch):
    monkeypatch.delenv("LOAMZ_URL", raising=False)
    monkeypatch.setenv("LOAMZ_PROFILE", "none-such")
    with pytest.raises(LookupError, match="LOAMZ_URL"):
        AgentsClient.from_env()
    with (
        client(lambda r: httpx.Response(200)) as c,
        pytest.raises(LookupError, match="LOAMZ_WORKSPACE"),
    ):
        list(c.chat("t1", "hi"))


def test_the_vendored_description_is_the_one_its_hash_and_commit_say():
    import hashlib

    folder = SPEC.parent
    assert hashlib.sha256(SPEC.read_bytes()).hexdigest() == (folder / "SHA256").read_text().strip()
    assert len((folder / "COMMIT").read_text().strip()) == 40
