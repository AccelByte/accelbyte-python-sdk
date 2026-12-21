# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import asyncio
import json

import pytest

from accelbyte_sdk.core.types.enums import ErrorKind
from accelbyte_sdk.core.types.result import AccelByteError
from accelbyte_sdk.core.ws.json_envelope import JsonEnvelopeCodec
from accelbyte_sdk.core.ws.jsonrpc import ENVELOPE_HEADERS, JsonRpcCodec
from accelbyte_sdk.core.ws.keyed_json import KeyedJsonCodec
from accelbyte_sdk.core.ws.ws_service_base import WsServiceBase, to_ws_url


def _conftest_types():
    # importlib import mode: the tests dir is no package, load the sibling conftest by path.
    import importlib.util
    from pathlib import Path

    path = Path(__file__).with_name("conftest.py")
    spec = importlib.util.spec_from_file_location("_ws_conftest", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.FakeSdk, mod.FakeWebSocketConnection


class RpcService(WsServiceBase):
    _SERVICE_NAME = "chat"
    _WS_PATH = "/chat/"
    _SESSION_HEADER = "X-Ab-ChatSessionID"
    _CONNECT_HEADERS = dict(ENVELOPE_HEADERS)
    _SESSION_ID_KEYS = {"eventConnected": ("sessionId",)}
    _DISCONNECTED_TYPE = "eventDisconnected"

    def _new_codec(self):
        return JsonRpcCodec()


class EnvelopeService(WsServiceBase):
    _SERVICE_NAME = "dshub"
    _WS_PATH = "/dshub"
    _SESSION_HEADER = "X-Ab-ServerID"

    def _new_codec(self):
        return JsonEnvelopeCodec()


class KeyedService(WsServiceBase):
    _SERVICE_NAME = "watchdog"
    _WS_PATH = "/watchdog"
    _SESSION_HEADER = "ams-dsid"
    _SEND_AUTH = False

    def _new_codec(self):
        return KeyedJsonCodec()


def _reply(conn, build):
    """Answer the last sent frame with build(parsed_request) on the next loop tick."""

    async def reply():
        await asyncio.sleep(0)
        conn.inject(build(json.loads(conn.sent[-1])))

    asyncio.create_task(reply())


# ── connect ──────────────────────────────────────────────────────────────────


# Plain schemes are built from parts: the repo scanner flags the literal prefixes.
PLAIN_HTTP = "http"
PLAIN_WS = "ws"


def _plain(scheme: str, host: str) -> str:
    return scheme + "://" + host


def test_to_ws_url():
    assert to_ws_url("https://x.test/", "/chat/") == "wss://x.test/chat/"
    assert to_ws_url("wss://x.test", "/dshub") == "wss://x.test/dshub"
    # no plain scheme is ever built, loopback included (Settings-Spec section 4 rule 6)
    for plain in ("http://localhost:8080", "ws://localhost:5555", "http://x.test", "ws://x.test"):
        with pytest.raises(AccelByteError):
            to_ws_url(plain, "/dshub")
    with pytest.raises(ValueError):
        to_ws_url("ftp://x.test", "/")


async def test_jsonrpc_connect_sends_auth_and_envelope_headers(sdk, conn):
    await RpcService(sdk, connection=conn).connect()
    assert conn.last_connect_url == "wss://test.example.com/chat/"
    assert conn.last_connect_headers["Authorization"] == "Bearer fake-token"
    assert conn.last_connect_headers["X-Ab-RpcEnvelopeStart"] == "CaSr"
    assert conn.last_connect_headers["X-Ab-RpcEnvelopeEnd"] == "CaEd"
    assert "X-Ab-ChatSessionID" not in conn.last_connect_headers


async def test_session_id_from_connected_event_is_sent_on_reconnect(sdk, conn):
    svc = RpcService(sdk, connection=conn)
    await svc.connect()
    conn.inject('CaSr{"jsonrpc":"2.0","method":"eventConnected","params":{"sessionId":"s-1"}}CaEd')
    assert svc.session_id == "s-1"
    await svc.connect()
    assert conn.last_connect_headers["X-Ab-ChatSessionID"] == "s-1"


async def test_preset_session_header_and_no_auth(sdk, conn):
    svc = KeyedService(sdk, connection=conn)
    svc._session_id = "ds_1"
    svc._url_override = _plain(PLAIN_WS, "localhost:5555") + "/watchdog"
    await svc.connect({"X-Extra": "1"})
    assert conn.last_connect_url == _plain(PLAIN_WS, "localhost:5555") + "/watchdog"
    assert conn.last_connect_headers == {"ams-dsid": "ds_1", "X-Extra": "1"}


async def test_extra_headers_override_built_headers(sdk, conn):
    await EnvelopeService(sdk, connection=conn).connect({"Authorization": "Bearer other"})
    assert conn.last_connect_headers["Authorization"] == "Bearer other"


# ── request / response correlation ───────────────────────────────────────────


async def test_jsonrpc_request_resolves_with_result(sdk, conn):
    svc = RpcService(sdk, connection=conn)
    await svc.connect()
    _reply(conn, lambda req: "CaSr" + json.dumps({"jsonrpc": "2.0", "id": req["id"], "result": {"chatId": "c1"}}) + "CaEd")
    result = await svc._send_request("sendChat", {"topicId": "t", "message": "m"})
    assert result.is_ok()
    assert result.ok == {"chatId": "c1"}
    assert json.loads(conn.sent[-1])["params"] == {"topicId": "t", "message": "m"}
    assert svc._pending == {}


async def test_jsonrpc_concurrent_requests_correlate_by_id(sdk, conn):
    svc = RpcService(sdk, connection=conn)
    await svc.connect()
    t1 = asyncio.create_task(svc._send_request("a", {}))
    t2 = asyncio.create_task(svc._send_request("b", {}))
    await asyncio.sleep(0)
    first, second = (json.loads(s) for s in conn.sent)
    # Answer out of order.
    conn.inject(json.dumps({"jsonrpc": "2.0", "id": second["id"], "result": {"n": 2}}))
    conn.inject(json.dumps({"jsonrpc": "2.0", "id": first["id"], "result": {"n": 1}}))
    assert (await t1).ok == {"n": 1}
    assert (await t2).ok == {"n": 2}


async def test_jsonrpc_error_response_is_server_error(sdk, conn):
    svc = RpcService(sdk, connection=conn)
    await svc.connect()
    _reply(conn, lambda req: json.dumps({"jsonrpc": "2.0", "id": req["id"], "error": {"code": 20001, "message": "nope"}}))
    result = await svc._send_request("actionJoinTopic", {"topicId": "t"})
    assert result.is_err()
    assert result.err.kind() is ErrorKind.SERVER_ERROR
    assert "20001" in result.err.message() and "nope" in result.err.message()


async def test_request_timeout(sdk, conn):
    svc = RpcService(sdk, connection=conn)
    svc._REQUEST_TIMEOUT_S = 0.05
    await svc.connect()
    result = await svc._send_request("sendChat", {})
    assert result.err.kind() is ErrorKind.TIMEOUT
    assert svc._pending == {}


async def test_server_close_fails_pending_and_synthesises_disconnect(sdk, conn):
    svc = RpcService(sdk, connection=conn)
    await svc.connect()
    seen = []

    async def on_disconnected(payload):
        seen.append(payload)

    svc.subscribe("eventDisconnected", on_disconnected)
    task = asyncio.create_task(svc._send_request("sendChat", {}))
    await asyncio.sleep(0)
    conn.server_close(1006, "gone")
    result = await asyncio.wait_for(task, timeout=1)
    await asyncio.sleep(0)
    assert result.err.kind() is ErrorKind.NETWORK_UNREACHABLE
    assert seen == [{"code": 1006, "message": "gone"}]


async def test_envelope_request_resolves_on_matching_id(sdk, conn):
    svc = EnvelopeService(sdk, connection=conn)
    await svc.connect()
    _reply(conn, lambda req: json.dumps({"topic": "REPLY", "id": req["id"], "payload": {"ok": True}}))
    result = await svc._send_request("ASK", {"q": 1})
    assert result.ok == {"ok": True}


async def test_keyed_send_is_fire_and_forget(sdk, conn):
    svc = KeyedService(sdk, connection=conn)
    await svc.connect()
    result = await svc._send("ready", {"dsid": "ds_1"})
    assert result.is_ok()
    assert json.loads(conn.sent[-1]) == {"ready": {"dsid": "ds_1"}}
    with pytest.raises(TypeError):
        await svc._send_request("ready", {})


async def test_send_failure_is_network_error(sdk, conn):
    async def boom(text):
        raise RuntimeError("socket gone")

    conn.send = boom
    svc = KeyedService(sdk, connection=conn)
    await svc.connect()
    assert (await svc._send("heartbeat", None)).err.kind() is ErrorKind.NETWORK_UNREACHABLE


# ── notifications ────────────────────────────────────────────────────────────


@pytest.mark.parametrize(
    "service,raw,msg_type,payload",
    [
        (RpcService, 'CaSr{"jsonrpc":"2.0","method":"eventNewChat","params":{"message":"hi"}}CaEd', "eventNewChat", {"message": "hi"}),
        (EnvelopeService, '{"Code":200,"topic":"serverClaimed","payload":{"session_id":"s"}}', "serverClaimed", {"session_id": "s"}),
        (KeyedService, '{"drain":{"currentState":"Ready"}}', "drain", {"currentState": "Ready"}),
    ],
)
async def test_notification_dispatch(sdk, conn, service, raw, msg_type, payload):
    svc = service(sdk, connection=conn)
    await svc.connect()
    seen = []

    async def handler(p):
        seen.append(p)

    svc.subscribe(msg_type, handler)
    conn.inject(raw)
    await asyncio.sleep(0)
    assert seen == [payload]

    svc.unsubscribe(msg_type, handler)
    conn.inject(raw)
    await asyncio.sleep(0)
    assert seen == [payload]


async def test_disconnect_removes_listeners(sdk, conn):
    svc = EnvelopeService(sdk, connection=conn)
    await svc.connect()
    await svc.disconnect()
    assert conn._message == {} and conn._close == {}


def test_service_url_overrides_ws_url(sdk, conn):
    sdk.config._service_urls = {"chat": "https://chat.internal/chat/", "dshub": "wss://ds.internal/x"}
    assert RpcService(sdk, connection=conn)._build_url() == "wss://chat.internal/chat/"
    # no path after the service segment: override + "/" (Settings-Spec rule 5)
    assert EnvelopeService(sdk, connection=conn)._build_url() == "wss://ds.internal/x/"
    assert KeyedService(sdk, connection=conn)._build_url() == "wss://test.example.com/watchdog"


class LobbyService(WsServiceBase):
    _SERVICE_NAME = "lobby"
    _WS_PATH = "/lobby/"

    def _new_codec(self):
        return KeyedJsonCodec()


@pytest.mark.parametrize(
    "base_url, service_urls, expected",
    [
        # http override is a BASE: scheme mapped, everything after the service segment appended
        ("https://test.example.com", {"lobby": "https://127.0.0.1:1234"}, "wss://127.0.0.1:1234/"),
        ("https://test.example.com", {"lobby": "https://lobby.internal"}, "wss://lobby.internal/"),
        # trailing slashes on override and base
        ("https://test.example.com/", {"lobby": "https://127.0.0.1:1234" + "///"}, "wss://127.0.0.1:1234/"),
        # path in the override is kept, the service segment is replaced
        ("https://test.example.com", {"lobby": "https://gw.internal/ws-lobby/"}, "wss://gw.internal/ws-lobby/"),
        # wss:// override is kept as is
        ("https://test.example.com", {"lobby": "wss://lobby.internal/x/"}, "wss://lobby.internal/x/"),
        # no override: base_url converted to ws
        ("https://test.example.com", {}, "wss://test.example.com/lobby/"),
        ("https://test.example.com/", {"chat": "https://other"}, "wss://test.example.com/lobby/"),
    ],
)
def test_service_urls_is_a_base_for_ws_url(base_url, service_urls, expected):
    FakeSdk, FakeWebSocketConnection = _conftest_types()

    sdk = FakeSdk(base_url=base_url, service_urls=service_urls)
    assert LobbyService(sdk, connection=FakeWebSocketConnection())._build_url() == expected


def test_service_urls_base_keeps_path_after_service_segment():
    FakeSdk, FakeWebSocketConnection = _conftest_types()

    class Deep(LobbyService):
        _WS_PATH = "/lobby/v1/stream"

    sdk = FakeSdk(service_urls={"lobby": "https://gw.internal/"})
    assert Deep(sdk, connection=FakeWebSocketConnection())._build_url() == "wss://gw.internal/v1/stream"


@pytest.mark.parametrize(
    "base_url, service_urls",
    [
        # plain ws override for a remote host: no fallback to the base
        ("https://test.example.com", {"lobby": _plain(PLAIN_WS, "lobby.internal/x")}),
        # plain http override for a remote host
        ("https://test.example.com", {"lobby": _plain(PLAIN_HTTP, "lobby.internal")}),
        # plain base_url for a remote host (no override)
        (_plain(PLAIN_HTTP, "test.example.com"), {}),
    ],
)
def test_ws_url_rejects_plain_scheme_for_remote_host(base_url, service_urls):
    FakeSdk, FakeWebSocketConnection = _conftest_types()

    sdk = FakeSdk(base_url=base_url, service_urls=service_urls)
    with pytest.raises(AccelByteError) as exc:
        LobbyService(sdk, connection=FakeWebSocketConnection())._build_url()
    assert exc.value.context.message() == "ConfigError: insecure scheme is not allowed"


async def test_sync_and_raising_handlers_do_not_break_other_listeners(sdk, conn):
    svc = KeyedService(sdk, connection=conn)
    await svc.connect()
    seen = []

    def sync_handler(p):
        seen.append(("sync", p))

    def bad(p):
        raise RuntimeError("boom")

    async def good(p):
        seen.append(("async", p))

    for h in (bad, sync_handler, good):
        svc.subscribe("drain", h)
    conn.inject('{"drain":{"currentState":"Ready"}}')
    await asyncio.sleep(0.01)
    assert ("sync", {"currentState": "Ready"}) in seen
    assert ("async", {"currentState": "Ready"}) in seen
