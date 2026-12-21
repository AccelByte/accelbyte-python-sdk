# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from __future__ import annotations
import asyncio
from unittest.mock import AsyncMock, patch

import pytest
import websockets.exceptions
from websockets.frames import Close

from accelbyte_sdk.core.interfaces import WebSocketConnection
from accelbyte_sdk.core.types.enums import WSState
from accelbyte_sdk.core.ws.default_websocket_connection import DefaultWebSocketConnection

_CONNECT = "accelbyte_sdk.core.ws.default_websocket_connection.websockets.connect"


def _make_conn(messages=(), close_exc=None, hold_open=False):
    """Mock websockets connection that yields `messages`, then raises `close_exc` or blocks."""
    mock = AsyncMock()
    mock.send = AsyncMock()
    mock.close = AsyncMock()
    mock.close_code = 1000
    mock.close_reason = ""

    async def _aiter():
        for m in messages:
            yield m
        if close_exc is not None:
            raise close_exc
        if hold_open:
            await asyncio.Event().wait()

    mock.__aiter__ = lambda self: _aiter()
    return mock


def _connected(mock_conn, debugger=None) -> DefaultWebSocketConnection:
    wsc = DefaultWebSocketConnection(debugger=debugger)
    wsc._conn = mock_conn
    wsc._state = WSState.CONNECTED
    return wsc


class _CapturingDebugger:
    def __init__(self):
        self.traces: list[str] = []
        self.errors: list[str] = []

    def trace(self, msg: str, *fields) -> None:
        self.traces.append(msg)

    def error(self, msg: str, *fields) -> None:
        self.errors.append(msg)


def test_is_a_websocket_connection():
    assert WebSocketConnection in DefaultWebSocketConnection.__mro__
    assert DefaultWebSocketConnection().state() is WSState.DISCONNECTED


# ── _redact ───────────────────────────────────────────────────────────────────

@pytest.mark.parametrize(
    "raw,secret,masked",
    [
        ("type: refreshTokenRequest\nid: 1\ntoken: super-secret", "super-secret", "token: ***"),
        ("type: partyInfoResponse\nid: 1\ninvitationToken: nonce", "nonce", "invitationToken: ***"),
        ("type: partyGetCodeResponse\nid: 1\npartyCode: ABC123", "ABC123", "partyCode: ***"),
    ],
)
def test_redact_sensitive_fields(raw, secret, masked):
    result = DefaultWebSocketConnection()._redact(raw)
    assert secret not in result
    assert masked in result


def test_redact_preserves_non_sensitive():
    raw = "type: partyCreateRequest\nid: 42"
    assert DefaultWebSocketConnection()._redact(raw) == raw


def test_redact_case_insensitive():
    result = DefaultWebSocketConnection()._redact("Token: secret\nInvitationToken: also-secret")
    assert "secret" not in result


# ── send ──────────────────────────────────────────────────────────────────────

async def test_send_without_body_logging_traces_size_only_not_payload():
    dbg = _CapturingDebugger()
    mock_conn = _make_conn()
    wsc = _connected(mock_conn, dbg)
    raw = "type: refreshTokenRequest\nid: 1\ntoken: my-plaintext-token"

    await wsc.send(raw)

    mock_conn.send.assert_awaited_once_with(raw)
    assert dbg.traces == [f"[WS SEND]\n<{len(raw)} bytes>"]
    assert all("my-plaintext-token" not in t for t in dbg.traces)


async def test_send_binary_sends_bytes():
    mock_conn = _make_conn()
    wsc = _connected(mock_conn)

    await wsc.send_binary(b"\x01\x02")

    mock_conn.send.assert_awaited_once_with(b"\x01\x02")


async def test_send_when_not_connected_raises():
    with pytest.raises(RuntimeError):
        await DefaultWebSocketConnection().send("type: ping")


async def test_send_connection_closed_sets_disconnected():
    mock_conn = _make_conn()
    mock_conn.send = AsyncMock(side_effect=websockets.exceptions.ConnectionClosed(None, None))
    wsc = _connected(mock_conn)

    with pytest.raises(websockets.exceptions.ConnectionClosed):
        await wsc.send("type: ping\nid: 1")

    assert wsc.state() is WSState.DISCONNECTED


# ── connect / close ───────────────────────────────────────────────────────────

async def test_connect_sets_state_and_fires_connect_listener():
    mock_conn = _make_conn(hold_open=True)
    wsc = DefaultWebSocketConnection()
    fired = []
    wsc.add_connect_listener("t", lambda: fired.append(True))

    with patch(_CONNECT, AsyncMock(return_value=mock_conn)) as connect:
        await wsc.connect("wss://host/", {"Authorization": "Bearer x"})

    connect.assert_awaited_once_with("wss://host/", additional_headers={"Authorization": "Bearer x"})
    assert wsc.state() is WSState.CONNECTED
    assert fired == [True]
    await wsc.close()


async def test_connect_failure_leaves_disconnected():
    wsc = DefaultWebSocketConnection()
    with patch(_CONNECT, AsyncMock(side_effect=OSError("refused"))):
        with pytest.raises(OSError):
            await wsc.connect("wss://host/", {})
    assert wsc.state() is WSState.DISCONNECTED


async def test_connect_twice_closes_previous_connection():
    first, second = _make_conn(hold_open=True), _make_conn(hold_open=True)
    wsc = DefaultWebSocketConnection()

    with patch(_CONNECT, AsyncMock(side_effect=[first, second])):
        await wsc.connect("wss://host/first", {})
        first_task = wsc._receive_task
        await wsc.connect("wss://host/second", {})

    first.close.assert_awaited_once()
    assert wsc._conn is second
    assert wsc._receive_task is not first_task
    await wsc.close()


async def test_close_fires_close_listener_once():
    mock_conn = _make_conn(hold_open=True)
    wsc = DefaultWebSocketConnection()
    closes = []
    wsc.add_close_listener("t", lambda code, reason: closes.append(code))

    with patch(_CONNECT, AsyncMock(return_value=mock_conn)):
        await wsc.connect("wss://host/", {})
    await wsc.close()
    await wsc.close()

    assert closes == [1000]
    assert wsc.state() is WSState.DISCONNECTED
    assert wsc._conn is None and wsc._receive_task is None
    mock_conn.close.assert_awaited_once()


async def test_close_cleans_up_when_receive_task_raised():
    mock_conn = _make_conn()
    wsc = DefaultWebSocketConnection()

    async def _raising():
        raise RuntimeError("unexpected")

    with patch(_CONNECT, AsyncMock(return_value=mock_conn)):
        with patch.object(wsc, "_receive_loop", side_effect=_raising):
            await wsc.connect("wss://host/", {})
            await asyncio.sleep(0)

    await wsc.close()

    assert wsc.state() is WSState.DISCONNECTED
    assert wsc._receive_task is None and wsc._conn is None
    mock_conn.close.assert_awaited()


# ── receive loop ──────────────────────────────────────────────────────────────

async def test_receive_loop_delivers_payload_and_traces_size_only():
    dbg = _CapturingDebugger()
    raw_msg = "type: refreshTokenResponse\nid: 1\ntoken: recv-secret"
    wsc = _connected(_make_conn(messages=[raw_msg, raw_msg.encode()]), dbg)
    received: list[str] = []
    wsc.add_message_listener("t", received.append)

    await wsc._receive_loop()

    assert received == [raw_msg, raw_msg]
    recv = [t for t in dbg.traces if t.startswith("[WS RECV]")]
    assert recv == [f"[WS RECV]\n<{len(raw_msg)} bytes>"] * 2
    assert all("recv-secret" not in t for t in dbg.traces)


async def test_removed_message_listener_not_called():
    wsc = _connected(_make_conn(messages=["type: x"]))
    received: list[str] = []
    wsc.add_message_listener("t", received.append)
    wsc.remove_message_listener("t")

    await wsc._receive_loop()

    assert received == []


async def test_receive_loop_server_close_fires_close_listener():
    exc = websockets.exceptions.ConnectionClosed(Close(4000, "bye"), None)
    wsc = _connected(_make_conn(close_exc=exc))
    closes = []
    wsc.add_close_listener("t", lambda code, reason: closes.append((code, reason)))

    await wsc._receive_loop()

    assert closes == [(4000, "bye")]
    assert wsc.state() is WSState.DISCONNECTED


async def test_listener_exception_goes_to_error_listeners():
    wsc = _connected(_make_conn(messages=["type: a", "type: b"]))
    errors: list[Exception] = []
    seen: list[str] = []

    def bad(raw: str) -> None:
        seen.append(raw)
        raise ValueError("boom")

    wsc.add_message_listener("bad", bad)
    wsc.add_error_listener("t", errors.append)

    await wsc._receive_loop()

    assert seen == ["type: a", "type: b"]
    assert [str(e) for e in errors] == ["boom", "boom"]
