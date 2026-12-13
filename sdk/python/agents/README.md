# loamz-agents

Client for Loamz Agents. Every call and model is generated from the API description (`contracts/agents/v1/openapi.yaml`); by hand
are the sign-in, retries, paging, the streaming conversation and `Agent`.

```python
from loamz.agents import Agent, AgentsClient
from loamz.agents.models import NewSessionBody

client = AgentsClient.from_env()  # LOAMZ_URL, LOAMZ_TOKEN or LOAMZ_TOKEN_FILE, LOAMZ_WORKSPACE
agent = Agent.create(
    client, "analyst", instructions="Answer questions about taxi trips.", publish=True
)
print(agent.ask("How many trips in June?"))

session = client.api.sessions_create(client.workspace, body=NewSessionBody(agent_id=agent.id)).id
for event in client.chat(
    session, "And in July?"
):  # as it happens; a dropped connection is taken up again
    print(event.text, end="")
for event in client.live(session):  # everything that happens in it, whoever made the agent work
    print(event.name)

client.api.agents_list(
    client.workspace
)  # any call of the API, by its operation id; answers are models (loamz.agents.models)
for entry in client.audit():  # a lazy pager
    print(entry.action)
```

`loamz.agents.aio.AgentsClient` is the asyncio client. A failed call raises a typed `loamz.core.exceptions` error (RFC 9457 problem).
A request body of raw bytes (files) is a `File(payload=BytesIO(...))` from `loamz.agents._generated.types`.
