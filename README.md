# Managed Agents Python SDK

Generated preview **1.0.0a6**, requires Python 3.11+. This is a breaking redesign.
Install this release from PyPI with `python -m pip install "ucloud-managed-agents==1.0.0a6"`.
Package: `ucloud-managed-agents`; import: `ucloud_managed_agents`.

```python
from ucloud_managed_agents import Client

with Client() as client:  # MANAGED_AGENTS_API_URL / MANAGED_AGENTS_API_KEY
    models = client.models.list_models()
    print(models)
```

Every operation has generated, typed resources and request/response models under
`ucloud_managed_agents.api` / `ucloud_managed_agents.models`. API methods use OpenAPI operation IDs in snake_case,
for example `client.sessions.create_session(request_session_create=...)`.

```python
with Client() as client:
    turn = client.start_turn("session-id", "Hello", idempotency_key="unique-request-id")
    result = turn.wait(timeout=60)
    print(result.status, result.answer, result.pending_actions)
    # Explicit approval or function results only; the SDK does not execute/approve them.
    # turn.confirm("tool-use-id", "allow")
    # turn.submit_function_result("custom-tool-use-id", "result")
```

`client.sessions.stream_events(id)` returns an incremental typed SSE iterator. Use `with` to close it;
`event.actual_instance` is the discriminated model. `client.follow(id, reconnects=2)` explicitly combines
stream-first subscription with cursor-paged history; it deduplicates overlap and delivers processed_at updates.
Exiting a generator early requires its `.close()` (or `contextlib.closing`). Client.close closes active streams.
Malformed events fail immediately; only transport loss/EOF is eligible for bounded reconnection.
Neither closing a stream nor a local wait timeout interrupts the remote Turn.

`client.pages("listEvents", id="session-id", order="asc")` follows contract pagination with loop detection.
`client.upload_file(path)` sends SHA-256 checked parts; `client.download_file(id, binary_destination)` streams
bytes to a file-like destination. No HTTP request is automatically replayed. Pass an idempotency key when
retrying a supported write yourself. HTTP errors use `ucloud_managed_agents.exceptions.ApiException`.

## Local errors

These errors are raised by the SDK itself and can be imported from `ucloud_managed_agents`. Each one is also
caught by the built-in type in the second column.

| Error | Also a | Raised by | Attributes |
|---|---|---|---|
| `InvalidApiKey` | `ValueError` | `Client(...)` | none |
| `UnknownOperation` | `KeyError` | `invoke`, `submit`, `pages` | `operation`, `suggestions` |
| `TurnWaitTimeout` | `TimeoutError` | `Turn.wait` | `session_id`, `input_event_id`, `last_result`, `last_status`, `last_pending_actions` |
| `EventMergeLimitExceeded` | `BufferError` | `follow` | `session_id`, `max_seen`, `last_event_id` |

**API key.** A key may contain only ASCII characters without control characters. `Client(...)` checks this
before any request, for both the `api_key` argument and `MANAGED_AGENTS_API_KEY`. The error says where the key
came from and never contains any part of it. A valid key is sent unchanged; whitespace is not trimmed.

**Operation IDs.** `invoke`, `submit` and `pages` take the exact OpenAPI ID, such as `sendEvent`.
`Client.operations()` returns all of them as a sorted tuple. An unknown ID sends no request, and similar IDs are
only suggested, never called. `pages` is a generator, so it raises when iteration starts.

**Waiting for a Turn.** `turn.wait(timeout=60)` raises `TurnWaitTimeout` at the local deadline, including when
the deadline cuts off a poll in progress. `last_result`, `last_status` and `last_pending_actions` come from the
latest successful poll; no pending actions is an empty list. Each poll asks the server to wait for at most 5 seconds
and keeps part of the remaining time (half, up to 1 second) for the answer, so a short wait such as `timeout=3`
also reports the last state. All three are `None` only if no answer arrived in time, or with `timeout=0`, which sends
no request. The state can be slightly older than the deadline. The remote Turn keeps running and `wait` can be called again. Connection failures before the deadline and HTTP errors are raised
unchanged.

**Long Sessions.** `follow` remembers event IDs to remove duplicates. `max_seen` (default 100,000) limits the
distinct IDs in one `follow` call, counting history, live events and reconnects together. Only the ID and whether
`processed_at` was set are kept: about 12 MB for 100,000 events. A larger limit uses proportionally more.
Beyond the limit `follow` raises `EventMergeLimitExceeded` without delivering that event; it never drops old IDs.
`reconnects` does not apply to this error, and a lost connection raises other types, such as
`ucloud_managed_agents.lifecycle.StreamDisconnected`.

The API cannot resume from an event ID, so `last_event_id` is for diagnosis and is not a resume position. To recover,
call `follow` again with a larger `max_seen`. It reads the history from the start, so skip what you already handled:

```python
from ucloud_managed_agents import Client, EventMergeLimitExceeded

handled = set()
max_seen = 100_000
with Client() as client:
    while True:
        try:
            for event in client.follow("session-id", max_seen=max_seen):
                item = event.actual_instance
                key = (item.id, bool(item.processed_at))  # an event is delivered again once it is processed
                if key not in handled:
                    print(item.type, item.id)
                    handled.add(key)
        except EventMergeLimitExceeded as error:
            max_seen = error.max_seen * 2
```

Only MANAGED_AGENTS_* variables are read. Set MANAGED_AGENTS_CA_FILE for a private CA; TLS verification
stays enabled. Authentication is never forwarded through redirects. No token-level deltas or async client
are advertised. See [AGENTS.md](AGENTS.md) and SOURCE-MANIFEST.json for the controlled generation policy.
