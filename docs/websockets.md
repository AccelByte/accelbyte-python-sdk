# WebSocket services

A service with a WebSocket spec exposes `<Svc>Ws(sdk)`; its REST endpoints,
if any, stay on `<Svc>(sdk)` in the same package:

| Package | REST | WebSocket | Wire format |
|---|---|---|---|
| `accelbyte_sdk.services.lobby` | `Lobby` | `LobbyWs` | awesomeformat |
| `accelbyte_sdk.services.chat` | `Chat` | `ChatWs` | JSON-RPC 2.0 |
| `accelbyte_sdk.services.dshub` | — | `DshubWs` | JSON envelope |
| `accelbyte_sdk.services.watchdog` | — | `WatchdogWs` | keyed JSON |

`connect()` sends the SDK's current access token (except `WatchdogWs`, the
local AMS watchdog takes none), so log in first. The WebSocket URL comes
from `base_url` (or a `service_urls` override) with `https` mapped to
`wss`; a plain `http`/`ws` URL is a `ConfigError` for any host, localhost
included. The one plain-`ws` target is the AMS watchdog, set with
`with_url` (below) or the default of the managed watchdog service:

```python
from accelbyte_sdk.services.lobby import LobbyWs, RequestFriendsNotif

async with LobbyWs(sdk) as lobby:
    await lobby.connect()

    async def on_request(notif: RequestFriendsNotif) -> None:
        print("friend request", notif)

    lobby.on_request_friends_notif(on_request)
    result = await lobby.request_friends(friend_id="abc")
```

- Request methods return `Result[<Response>]`. A non-zero lobby `code`, a
  JSON-RPC `error`, a timeout or a dropped connection comes back as
  `result.err`. Watchdog requests have no response and return `Result[None]`.
- `on_<notif>(handler)` / `off_<notif>(handler)` subscribe async handlers
  to server notifications.
- Session headers: the id the server assigns on connect (Lobby
  `connectNotif`, Chat `eventConnected`) is sent back on reconnect.
  DSHub and the watchdog need the DS id up front:
  `DshubWs(sdk).with_server_id(ds_id)` (`X-Ab-ServerID`),
  `WatchdogWs(sdk).with_url("ws://localhost:5555/watchdog").with_ds_id(ds_id)`
  (`ams-dsid`). `connect(extra_headers)` adds or overrides headers.
- `Wrappers(sdk).get_lobby()` (also `get_chat`, `get_dshub`,
  `get_watchdog`) returns a cached, reconnect-aware `Managed*Service`
  around the generated service; the `ws_reconnect_*` settings tune it.
  `is_connected` and `state` (a `WSState`) are properties: `lobby.state`, not `lobby.state()`.
  `get_watchdog()` adds `connect_and_ready()`, which sends `ready` and
  runs the heartbeat. Its URL is the `url` argument, then
  `AMS_WATCHDOG_URL`, then `ws://localhost:5555/watchdog`.
- The socket is a `WebSocketConnection`; the default is
  `DefaultWebSocketConnection`, which logs frames through `sdk.debugger`
  with tokens redacted (payloads only with `log_http_body` and `TRACE`). Pass `LobbyWs(sdk, connection=...)` to replace it.
- The socket handling lives in core (`accelbyte_sdk.core.ws.ws_service_base`
  plus one codec module per wire format); generated services only declare
  their messages.

See [`services/lobby/examples`](../services/lobby/examples) for a runnable
friend-request flow.
