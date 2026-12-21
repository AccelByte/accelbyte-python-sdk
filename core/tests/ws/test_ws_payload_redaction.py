# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""WebSocket payload logging follows the HTTP body switch (Settings-Spec section 5).

- Payloads are logged only when body logging is on (``http_enable_body_logging`` / ``log_http_body``)
  AND the level is Trace, redacted with the HTTP rules.
- Otherwise a Trace entry carries only the event and its size in bytes.
- Above Trace nothing is logged.
"""

from __future__ import annotations

import json
from unittest.mock import AsyncMock, patch

import pytest

from accelbyte_sdk import AccelByteSDK
from accelbyte_sdk.core.http.log_redaction import LogRedactor
from accelbyte_sdk.core.types.enums import LogLevel, WSState
from accelbyte_sdk.core.ws.default_websocket_connection import DefaultWebSocketConnection
from accelbyte_sdk.core.ws.jsonrpc import JsonRpcCodec
from accelbyte_sdk.core.ws.ws_service_base import WsServiceBase

_CONNECT = "accelbyte_sdk.core.ws.default_websocket_connection.websockets.connect"
_REQ = dict(base_url="https://demo.accelbyte.io", client_id="c", client_secret="s")


class _Debugger:
    def __init__(self, level: LogLevel = LogLevel.TRACE) -> None:
        self._level = level
        self.traces: list[str] = []

    def level(self) -> LogLevel:
        return self._level

    def trace(self, msg: str, *fields) -> None:
        self.traces.append(msg)

    def error(self, msg: str, *fields) -> None:
        self.traces.append(msg)

    def text(self) -> str:
        return "\n".join(self.traces)


def _mock_conn(messages=()):
    mock = AsyncMock()
    mock.send = AsyncMock()
    mock.close = AsyncMock()
    mock.close_code = 1000
    mock.close_reason = ""

    async def _aiter():
        for m in messages:
            yield m

    mock.__aiter__ = lambda self: _aiter()
    return mock


def _connected(
    debugger: _Debugger,
    *,
    log_bodies: bool = False,
    redactor: LogRedactor | None = None,
    messages=(),
) -> DefaultWebSocketConnection:
    wsc = DefaultWebSocketConnection(debugger=debugger, redactor=redactor, log_bodies=log_bodies)
    wsc._conn = _mock_conn(messages)
    wsc._state = WSState.CONNECTED
    return wsc


# ── Flag off: size-only entries, never the payload ───────────────────────────

async def test_send_flag_off_logs_size_only_never_payload():
    dbg = _Debugger()
    wsc = _connected(dbg)
    payload = json.dumps({"type": "refreshTokenRequest", "id": "1", "token": "MARKTOK", "nested": {"email": "MARKMAIL"}})

    await wsc.send(payload)

    assert dbg.traces == [f"[WS SEND]\n<{len(payload)} bytes>"]
    assert "MARKTOK" not in dbg.text() and "MARKMAIL" not in dbg.text()
    assert "refreshTokenRequest" not in dbg.text()
    wsc._conn.send.assert_awaited_once_with(payload)  # the wire is untouched


async def test_send_non_json_flag_off_logs_size_only():
    dbg = _Debugger()
    wsc = _connected(dbg)
    raw = "type: partyInfoResponse\nid: 1\ninvitationToken: MARKINV"

    await wsc.send(raw)

    assert dbg.traces == [f"[WS SEND]\n<{len(raw)} bytes>"]
    assert "MARKINV" not in dbg.text()


async def test_receive_flag_off_logs_size_only_and_delivers_payload():
    dbg = _Debugger()
    big = json.dumps({"type": "x", "token": "MARKRECV", "blob": "b" * 9000})
    wsc = _connected(dbg, messages=[big])
    received: list[str] = []
    wsc.add_message_listener("t", received.append)

    await wsc._receive_loop()

    assert received == [big]  # listeners still get the real payload
    recv = [t for t in dbg.traces if t.startswith("[WS RECV]")]
    assert recv == [f"[WS RECV]\n<{len(big)} bytes>"]
    assert "MARKRECV" not in dbg.text()


async def test_send_binary_logged_as_size_regardless_of_flag():
    for flag in (False, True):
        dbg = _Debugger()
        wsc = _connected(dbg, log_bodies=flag)
        await wsc.send_binary(b"\x01\x02\x03")
        assert "[WS SEND]\n<3 bytes>" in dbg.traces


# ── Flag on + Trace: redacted payload ────────────────────────────────────────

async def test_send_json_payload_masks_sensitive_keys_when_flag_on():
    dbg = _Debugger()
    wsc = _connected(dbg, log_bodies=True)
    payload = json.dumps({"type": "refreshTokenRequest", "id": "1", "token": "MARKTOK", "nested": {"email": "MARKMAIL"}})

    await wsc.send(payload)

    sent_logged = [t for t in dbg.traces if t.startswith("[WS SEND]")]
    assert len(sent_logged) == 1
    logged = json.loads(sent_logged[0].split("\n", 1)[1])
    assert logged == {"type": "refreshTokenRequest", "id": "1", "token": "***", "nested": {"email": "***"}}
    assert "MARKTOK" not in dbg.text() and "MARKMAIL" not in dbg.text()
    wsc._conn.send.assert_awaited_once_with(payload)  # the wire is untouched


async def test_send_non_json_flag_on_logged_unparsed():
    dbg = _Debugger()
    wsc = _connected(dbg, log_bodies=True)
    raw = "type: partyInfoResponse\nid: 1\ninvitationToken: MARKINV"

    await wsc.send(raw)

    assert f"[WS SEND]\n<{len(raw)} bytes, unparsed>" in dbg.traces
    assert "MARKINV" not in dbg.text()


async def test_receive_json_payload_masked_and_capped_when_flag_on():
    dbg = _Debugger()
    big = json.dumps({"type": "x", "token": "MARKRECV", "blob": "b" * 9000})
    wsc = _connected(dbg, log_bodies=True, messages=[big])
    received: list[str] = []
    wsc.add_message_listener("t", received.append)

    await wsc._receive_loop()

    assert received == [big]  # listeners still get the real payload
    recv = [t for t in dbg.traces if t.startswith("[WS RECV]")]
    assert len(recv) == 1
    assert recv[0].endswith(f"...(truncated, {len(big)} bytes)")
    assert "MARKRECV" not in dbg.text()


async def test_receive_extra_redact_key_masked_when_flag_on():
    dbg = _Debugger()
    msg = json.dumps({"type": "x", "xMarkerKey": "MARKEXTRA"})
    wsc = _connected(dbg, log_bodies=True, redactor=LogRedactor(["xMarkerKey"]), messages=[msg])

    await wsc._receive_loop()

    assert "MARKEXTRA" not in dbg.text()
    assert '"xMarkerKey": "***"' in dbg.text()


# ── Above Trace: nothing, whatever the flag ──────────────────────────────────

@pytest.mark.parametrize("flag", [False, True])
async def test_nothing_logged_above_trace_level(flag):
    dbg = _Debugger(LogLevel.DEBUG)
    wsc = _connected(dbg, log_bodies=flag, messages=['{"token": "MARKLVL"}'])

    await wsc.send('{"token": "MARKLVL"}')
    await wsc.send_binary(b"\x01")
    await wsc._receive_loop()

    assert [t for t in dbg.traces if t.startswith(("[WS SEND]", "[WS RECV]"))] == []
    assert "MARKLVL" not in dbg.text()


# ── Wiring: the SDK option reaches the connection that services create ───────

class _EchoService(WsServiceBase):
    _SERVICE_NAME = "echo"
    _WS_PATH = "/echo/"

    def _new_codec(self):
        return JsonRpcCodec()


@pytest.mark.parametrize("flag", [False, True])
async def test_sdk_body_logging_option_reaches_service_connection(flag):
    dbg = _Debugger()
    sdk = AccelByteSDK(**_REQ, debugger=dbg, http_enable_body_logging=flag)
    assert sdk.config.options().logging.http_body is flag

    svc = _EchoService(sdk)
    svc._conn._conn = _mock_conn()
    svc._conn._state = WSState.CONNECTED
    payload = '{"type": "x", "token": "MARKWIRE"}'

    await svc._conn.send(payload)

    assert svc._conn._log_bodies is flag
    if flag:
        assert dbg.traces == ['[WS SEND]\n{"type": "x", "token": "***"}']
    else:
        assert dbg.traces == [f"[WS SEND]\n<{len(payload)} bytes>"]
    assert "MARKWIRE" not in dbg.text()


async def test_connect_url_redacted():
    dbg = _Debugger()
    wsc = DefaultWebSocketConnection(debugger=dbg)
    scheme = "wss"
    url = f"{scheme}://lobby.example.test/ws?access_token=MARKURL&room=1#MARKFRAG"

    with patch(_CONNECT, AsyncMock(return_value=_mock_conn())):
        await wsc.connect(url, {})
    await wsc.close()

    connect = [t for t in dbg.traces if t.startswith("[WS CONNECT]")]
    assert connect == [f"[WS CONNECT] {scheme}://lobby.example.test/ws?access_token=***&room=1"]
    assert "MARKURL" not in dbg.text() and "MARKFRAG" not in dbg.text()
