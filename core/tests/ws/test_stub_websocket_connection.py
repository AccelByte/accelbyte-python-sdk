# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import pytest
from accelbyte_sdk.core.types.enums import WSState
from accelbyte_sdk.core.ws.stub_websocket_connection import StubWebSocketConnection


async def test_connect_send_inject_close():
    ws = StubWebSocketConnection()
    events = []
    ws.add_connect_listener("a", lambda: events.append("connect"))
    ws.add_message_listener("a", lambda m: events.append(m))
    ws.add_close_listener("a", lambda c, r: events.append((c, r)))
    await ws.connect("wss://x", {"h": "1"})
    assert ws.state() is WSState.CONNECTED
    assert ws.last_connect_headers == {"h": "1"}
    await ws.send("hi")
    await ws.send_binary(b"\x01")
    assert ws.sent == ["hi", b"\x01"]
    ws.inject("frame")
    await ws.close()
    assert events == ["connect", "frame", (1000, "closed by client")]
    assert ws.state() is WSState.DISCONNECTED


async def test_send_requires_connection():
    with pytest.raises(RuntimeError):
        await StubWebSocketConnection().send("x")


async def test_fail_connects_then_succeeds():
    ws = StubWebSocketConnection()
    ws.fail_connects = 2
    for _ in range(2):
        with pytest.raises(ConnectionRefusedError):
            await ws.connect("wss://x", {})
    await ws.connect("wss://x", {})
    assert ws.connect_count == 3 and ws.state() is WSState.CONNECTED


async def test_server_close_and_remove_listener():
    ws = StubWebSocketConnection()
    seen = []
    ws.add_close_listener("a", lambda c, r: seen.append(c))
    ws.add_close_listener("b", lambda c, r: seen.append(-c))
    ws.remove_close_listener("b")
    await ws.connect("wss://x", {})
    ws.server_close(1011, "boom")
    assert seen == [1011] and ws.state() is WSState.DISCONNECTED
