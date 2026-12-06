# loamz-agents

Client for Loamz Agents. Every call and model is generated from the API description (`contracts/agents/v1/openapi.yaml`); by hand
are the sign-in, retries, paging, the streaming conversation and `Agent`.

```python
from loamz.agents import Agent, AgentsClient

client = AgentsClient.from_env()  # LOAMZ_URL, LOAMZ_TOKEN or LOAMZ_TOKEN_FILE, LOAMZ_WORKSPACE
agent = Agent.create(
    client, "analyst", instructions="Answer questions about taxi trips.", publish=True
)
print(agent.ask("How many trips in June?"))

for event in client.chat(
    thread_id, "And in July?"
):  # streams; client.resume(...) picks a run up again
    print(event.text, end="")

client.api.agents_list(
    client.workspace
)  # any call of the API, by its operation id; answers are models (loamz.agents.models)
for entry in client.audit():  # a lazy pager
    print(entry.action)
```

`loamz.agents.aio.AgentsClient` is the asyncio client. A failed call raises a typed `loamz.core.exceptions` error (RFC 9457 problem).
A request body of raw bytes (files) is a `File(payload=BytesIO(...))` from `loamz.agents._generated.types`.
