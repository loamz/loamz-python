"""The Agents client over a stand-in server: the generated calls run on the shared transport, and a conversation streams."""

import json
from io import BytesIO
from pathlib import Path

import httpx
import pytest
import yaml

from loamz.agents import Agent, AgentsClient, AsyncAgentsClient
from loamz.agents._generated.types import File
from loamz.agents.client import STREAMING
from loamz.agents.events import RunStarted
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


def sse(*events: tuple[int, dict[str, object]]) -> str:
    return "".join(f"id: {n}\nevent: {e['type']}\ndata: {json.dumps(e)}\n\n" for n, e in events)


def taken(message: str) -> dict[str, object]:
    return {
        "type": "message.taken",
        "id": message,
        "cause": "message",
        "text": "hi",
        "files": [],
        "created_ms": 1,
    }


def delta(text: str) -> dict[str, object]:
    return {"type": "message.delta", "text": text}


def completed(text: str) -> dict[str, object]:
    return {
        "type": "run.completed",
        "text": text,
        "input_tokens": 3,
        "output_tokens": 2,
        "cached_tokens": 1,
    }


START = {"type": "run.started", "run_id": "r1", "model": "m"}
ANSWER = (
    # The end of what an earlier message led to is not the answer.
    sse((11, completed("earlier")))
    + ": keep-alive\n\n"
    + sse((12, taken("m1")), (13, START), (14, delta("Hel")), (15, delta("lo")))
    + sse((16, completed("Hello")), (17, delta("what comes later")))
)


class Server:
    """A stand-in with one conversation: it accepts a message and gives out `streams`, one for each time the client listens."""

    def __init__(self, *streams: str, **at: object) -> None:
        self.streams = list(streams)
        self.at = {"state": "idle", "messages": [], "live": 20} | at
        self.log: list[tuple[str, str]] = []

    def __call__(self, request: httpx.Request) -> httpx.Response:
        path = request.url.path.removeprefix(f"/api/v1/workspaces/{WS}/")
        self.log.append(
            (request.method, path + (f"?{q}" if (q := request.url.query.decode()) else ""))
        )
        about = {
            "id": "s1",
            "kind": "chat",
            "title": "",
            "agent_id": "a1",
            "created_ms": 1,
            "updated_ms": 1,
        }
        if path.endswith("/messages"):
            assert json.loads(request.content) == {"text": "hi"}
            return httpx.Response(202, json={"id": "m1", "live": 10})
        if path.endswith("/live"):
            return httpx.Response(
                200, text=self.streams.pop(0), headers={"content-type": "text/event-stream"}
            )
        if path == "sessions":
            assert json.loads(request.content) == {"agent_id": "a1"}
            return httpx.Response(201, json=about)
        return httpx.Response(200, json=about | {"asks": []} | self.at)


def said(id: str, role: str, text: str, unread: bool = False) -> dict[str, object]:
    return {
        "id": id,
        "role": role,
        "text": text,
        "calls": [],
        "failed": False,
        "files": [],
        "unread": unread,
        "created_ms": 1,
    }


@pytest.fixture(autouse=True)
def no_pause(monkeypatch):
    monkeypatch.setattr("loamz.agents.client.PAUSE", 0)


def test_a_message_is_sent_and_its_answer_is_read_from_the_stream_of_the_conversation():
    server = Server(ANSWER, ANSWER)
    with client(server, workspace=WS) as c:
        got = list(c.chat("s1", "hi"))
        all_of_it = list(c.live("s1"))
    assert [(e.id, e.name) for e in got] == [
        (12, "message.taken"),
        (13, "run.started"),
        (14, "message.delta"),
        (15, "message.delta"),
        (16, "run.completed"),
    ]
    assert "".join(e.text for e in got) == "Hello"
    assert isinstance(got[1].body, RunStarted) and got[1].body.run_id == "r1"
    assert got[-1].ends_the_run
    assert len(all_of_it) == 7
    assert server.log == [
        ("POST", "sessions/s1/messages"),
        ("GET", "sessions/s1/live?after=10"),
        ("GET", "sessions/s1/live"),
    ]


BREAKS = sse((12, taken("m1")), (13, START), (14, delta("Hel")))
GAP = sse((40, {"type": "session.changed"}))


@pytest.mark.parametrize("first", [BREAKS, GAP], ids=["broken", "gap"])
def test_a_stream_that_breaks_is_taken_up_where_it_was_while_the_agent_still_works(first):
    again = sse((50, {"type": "message.reset"}), (51, delta("Hello")), (52, completed("Hello")))
    server = Server(first, again, state="working", messages=[said("m1", "user", "hi")])
    with client(server, workspace=WS) as c:
        got = list(c.chat("s1", "hi"))
    assert [e.name for e in got][-3:] == ["message.reset", "message.delta", "run.completed"]
    seen = 14 if first is BREAKS else 40
    assert server.log[-2:] == [("GET", "sessions/s1"), ("GET", f"sessions/s1/live?after={seen}")]


def test_an_answer_that_ended_while_nobody_listened_is_read_from_the_conversation():
    both = [said("m1", "user", "hi"), said("a1", "assistant", "Hello")]
    with client(Server(BREAKS, BREAKS, messages=both), workspace=WS) as c:
        assert list(c.chat("s1", "hi"))[-1].name == "session.changed"
        assert Agent(c, "a1").ask("hi", session="s1") == "Hello"
    for at, reason in [
        ({"state": "failed", "failure": "no model"}, "no model"),
        ({"state": "waiting"}, "decision"),
    ]:
        with (
            client(Server(BREAKS, **at), workspace=WS) as c,
            pytest.raises(RuntimeError, match=reason),
        ):
            Agent(c, "a1").ask("hi", session="s1")


async def test_the_asyncio_client_does_the_same():
    again = sse((51, completed("Hello")))
    server = Server(BREAKS, again, state="working", messages=[said("m1", "user", "hi")])
    transport = httpx.MockTransport(server)
    async with AsyncAgentsClient("http://agents.test", "t", transport=transport, workspace=WS) as c:
        got = [e.name async for e in c.chat("s1", "hi")]
    assert got == ["message.taken", "run.started", "message.delta", "run.completed"]


def test_a_refused_message_is_a_typed_exception_before_any_event():
    with client(lambda r: problem(409, "too many messages wait")) as c:
        with pytest.raises(HttpResponseError) as raised:
            list(c.chat("s1", "hi", workspace=WS))
    assert raised.value.status == 409


def test_an_agent_is_made_published_and_asked_in_a_new_conversation():
    server = Server(ANSWER)

    def handler(request: httpx.Request) -> httpx.Response:
        if request.url.path.endswith("/agents"):
            assert json.loads(request.content)["connections"] == {"loamz-data": ["sales"]}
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
        if request.url.path.endswith("/publish"):
            assert json.loads(request.content) == {"version": 1}
            return httpx.Response(204)
        return server(request)

    with client(handler) as c:
        agent = Agent.create(
            c,
            "analyst",
            instructions="You analyse.",
            connections={"loamz-data": ["sales"]},
            publish=True,
            workspace=WS,
        )
        assert agent.ask("hi") == "Hello"
    assert server.log[0] == ("POST", "sessions")


@pytest.mark.parametrize(
    ("end", "reason"),
    [
        ({"type": "run.failed", "reason": "no model"}, "no model"),
        ({"type": "run.waiting"}, "decision"),
    ],
)
def test_ask_raises_when_there_is_no_answer_and_an_unknown_event_is_skipped(end, reason):
    stream = sse((12, taken("m1")), (13, {"type": "future.thing"}), (14, end))
    with client(Server(stream, stream), workspace=WS) as c:
        assert [e.name for e in c.chat("s1", "hi")] == ["message.taken", end["type"]]
        with pytest.raises(RuntimeError, match=reason):
            Agent(c, "a1").ask("hi", session="s1")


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
        list(c.chat("s1", "hi"))


def test_the_vendored_description_is_the_one_its_hash_and_commit_say():
    import hashlib

    folder = SPEC.parent
    assert hashlib.sha256(SPEC.read_bytes()).hexdigest() == (folder / "SHA256").read_text().strip()
    assert len((folder / "COMMIT").read_text().strip()) == 40
