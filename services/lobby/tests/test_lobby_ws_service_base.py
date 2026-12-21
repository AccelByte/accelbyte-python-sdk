# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import asyncio

import pytest

from accelbyte_sdk.core.types.enums import ErrorKind, WSState
from accelbyte_sdk.core.ws import awesome_format
from accelbyte_sdk.core.ws.default_websocket_connection import DefaultWebSocketConnection
from accelbyte_sdk.services.lobby.lobby_ws_service import LobbyWsService as _LobbyWsServiceBase


@pytest.fixture
def svc(sdk, conn):
    return _LobbyWsServiceBase(sdk, connection=conn)


def _reply_to_last(conn, wire: str) -> None:
    async def reply():
        await asyncio.sleep(0)
        sent_id = awesome_format.parse(conn.sent[-1])["id"]
        conn.inject(f"{wire}\nid: {sent_id}")

    asyncio.create_task(reply())


def test_default_connection_uses_sdk_debugger(sdk):
    svc = _LobbyWsServiceBase(sdk)
    assert isinstance(svc.connection, DefaultWebSocketConnection)
    assert svc.connection._debugger is sdk.debugger


async def test_connect_sends_auth_header(conn, svc):
    await svc.connect()
    assert conn.last_connect_headers.get("Authorization") == "Bearer fake-token"


@pytest.mark.parametrize(
    "base_url, expected",
    [
        ("https://test.example.com", "wss://test.example.com/lobby/"),
        ("https://localhost:8080/", "wss://localhost:8080/lobby/"),
    ],
)
async def test_connect_url_scheme_follows_base_url(sdk, conn, base_url, expected):
    sdk.config._base_url = base_url
    await _LobbyWsServiceBase(sdk, connection=conn).connect()
    assert conn.last_connect_url == expected


async def test_connect_rejects_unknown_scheme(sdk, conn):
    sdk.config._base_url = "ftp://test.example.com"
    with pytest.raises(ValueError):
        await _LobbyWsServiceBase(sdk, connection=conn).connect()


async def test_connect_includes_session_id_on_reconnect(conn, svc):
    await svc.connect()
    assert "X-Ab-LobbySessionId" not in conn.last_connect_headers
    svc._session_id = "sess-abc"
    await svc.connect()
    assert conn.last_connect_headers.get("X-Ab-LobbySessionId") == "sess-abc"


async def test_send_request_resolves_on_response(conn, svc):
    await svc.connect()
    _reply_to_last(conn, "type: partyCreateResponse\ncode: 0\npartyID: p1")
    result = await svc._send_request("partyCreateRequest", {})
    assert result.is_ok()
    assert result.ok["partyID"] == "p1"


async def test_send_request_timeout_returns_failure(conn, svc):
    await svc.connect()
    svc._REQUEST_TIMEOUT_S = 0.05
    result = await svc._send_request("partyCreateRequest", {})
    assert result.is_err()
    assert result.err.kind() is ErrorKind.TIMEOUT
    assert svc._pending == {}


async def test_send_failure_returns_network_error(conn, svc):
    async def boom(text):
        raise RuntimeError("socket gone")

    conn.send = boom
    await svc.connect()
    result = await svc._send_request("partyCreateRequest", {})
    assert result.is_err()
    assert result.err.kind() is ErrorKind.NETWORK_UNREACHABLE


async def test_notification_dispatched_to_every_subscriber(conn, svc):
    await svc.connect()
    log = []

    async def h1(fields):
        log.append(("h1", fields["matchId"]))

    async def h2(fields):
        log.append(("h2", fields["matchId"]))

    svc.subscribe("matchmakingNotif", h1)
    svc.subscribe("matchmakingNotif", h2)
    conn.inject("type: matchmakingNotif\nmatchId: m1\nstatus: done")
    await asyncio.sleep(0)
    assert sorted(log) == [("h1", "m1"), ("h2", "m1")]


async def test_response_does_not_fire_notif_handler(conn, svc):
    await svc.connect()
    notif_received = []

    async def handler(f):
        notif_received.append(f)

    svc.subscribe("partyCreateResponse", handler)
    _reply_to_last(conn, "type: partyCreateResponse\ncode: 0")
    await svc._send_request("partyCreateRequest", {})
    await asyncio.sleep(0)
    assert notif_received == []


@pytest.mark.parametrize("key", ["lobbySessionID", "lobbySessionId"])
async def test_session_id_captured_from_connect_notif(conn, svc, key):
    await svc.connect()
    conn.inject(f"type: connectNotif\n{key}: sess-xyz")
    assert svc._session_id == "sess-xyz"


async def test_disconnect_fails_pending_requests(conn, svc):
    await svc.connect()
    task = asyncio.create_task(svc._send_request("partyCreateRequest", {}))
    await asyncio.sleep(0)
    await svc.disconnect()
    result = await task
    assert result.is_err()
    assert result.err.kind() is ErrorKind.NETWORK_UNREACHABLE
    assert conn.state() is WSState.DISCONNECTED


async def test_server_close_fails_pending_requests_without_waiting_for_timeout(conn, svc):
    await svc.connect()
    task = asyncio.create_task(svc._send_request("partyCreateRequest", {}))
    await asyncio.sleep(0)
    conn.server_close(1006, "gone")
    result = await asyncio.wait_for(task, timeout=1)
    assert result.is_err()
    assert "1006" in result.err.message()


async def test_disconnect_removes_listeners(conn, svc):
    await svc.connect()
    await svc.disconnect()
    assert conn._message == {} and conn._close == {}


async def test_unsubscribe_stops_delivery(conn, svc):
    await svc.connect()
    received = []

    async def handler(f):
        received.append(f)

    svc.subscribe("matchmakingNotif", handler)
    svc.unsubscribe("matchmakingNotif", handler)
    conn.inject("type: matchmakingNotif\nstatus: x")
    await asyncio.sleep(0)
    assert received == []


async def test_async_with_disconnects(conn, svc):
    async with svc:
        await svc.connect()
        assert conn.state() is WSState.CONNECTED
    assert conn.state() is WSState.DISCONNECTED
