# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import asyncio
import pytest
from unittest.mock import AsyncMock, MagicMock, patch

from accelbyte_sdk.core.logging.noop_debugger import NoOpDebugger
from accelbyte_sdk.core.types.enums import WSState
from accelbyte_sdk.core.types.sdk_options import WebSocketOptions
from accelbyte_sdk.core.ws.default_websocket_connection import DefaultWebSocketConnection
from accelbyte_sdk.core.ws.reconnect_policy import ReconnectPolicy, client_default, server_default
from accelbyte_sdk.core.ws.resilient_websocket_connection import ResilientWebSocketConnection
from accelbyte_sdk.core.ws.stub_websocket_connection import StubWebSocketConnection


class Clock:
    """Fake sleep + monotonic: sleeping advances time instantly and records the delay."""

    def __init__(self) -> None:
        self.now = 0.0
        self.delays: list[float] = []

    async def sleep(self, delay: float) -> None:
        self.delays.append(delay)
        self.now += delay
        await asyncio.sleep(0)

    def monotonic(self) -> float:
        return self.now


def make(policy=None, headers_factory=None, clock=None, **kw):
    clock = clock or Clock()
    stub = StubWebSocketConnection()
    conn = ResilientWebSocketConnection(
        stub,
        policy or ReconnectPolicy(jitter=0.0),
        headers_factory=headers_factory,
        sleep=clock.sleep,
        monotonic=clock.monotonic,
        **kw,
    )
    return conn, stub, clock


async def settle(cond, timeout=2.0):
    end = asyncio.get_running_loop().time() + timeout
    while not cond():
        assert asyncio.get_running_loop().time() < end, "condition not reached"
        await asyncio.sleep(0.001)


# ── policy ────────────────────────────────────────────────────────────────────


def test_backoff_is_exponential_capped_and_jittered():
    p = ReconnectPolicy(base_delay=1.0, max_delay=30.0, jitter=0.0)
    assert [p.backoff(a) for a in range(7)] == [1, 2, 4, 8, 16, 30, 30]
    j = ReconnectPolicy(base_delay=10.0, max_delay=100.0, jitter=0.25)
    assert j.backoff(0, rng=lambda: 0.0) == pytest.approx(7.5)
    assert j.backoff(0, rng=lambda: 1.0) == pytest.approx(12.5)
    assert j.backoff(0, rng=lambda: 0.5) == pytest.approx(10.0)


def test_reconnect_policy_default_client():
    c = client_default()
    assert (c.max_attempts, c.total_timeout, c.base_delay, c.max_delay, c.jitter) == (10, 60.0, 1.0, 30.0, 0.25)
    assert c.stop_on_close_codes == frozenset({4001, 4002, 4003, 4004})


def test_reconnect_policy_default_server():
    s = server_default()
    assert (s.max_attempts, s.total_timeout, s.base_delay, s.max_delay, s.jitter) == (10, 60.0, 1.0, 30.0, 0.25)
    assert s.stop_on_close_codes == frozenset()


@pytest.mark.parametrize("code", [4001, 4002, 4003, 4004])
async def test_reconnect_policy_client_gives_up_on_stop_code(code):
    conn, stub, _ = make(client_default())
    gave_up = []
    conn.add_gave_up_listener("t", lambda: gave_up.append(1))
    await conn.connect("wss://x", {})
    stub.server_close(code, "stop")
    await asyncio.sleep(0.05)
    assert gave_up == [1]
    assert stub.connect_count == 1  # never reconnected


@pytest.mark.parametrize("code", [1006, 4000, 4005])
async def test_reconnect_policy_client_reconnects_on_other_code(code):
    conn, stub, _ = make(client_default())
    gave_up = []
    conn.add_gave_up_listener("t", lambda: gave_up.append(1))
    await conn.connect("wss://x", {})
    stub.server_close(code, "drop")
    await settle(lambda: stub.connect_count == 2 and not conn.reconnecting)
    assert not gave_up


@pytest.mark.parametrize("code", [1006, 4000, 4001, 4002, 4003, 4004, 4005])
async def test_reconnect_policy_server_reconnects_on_every_code(code):
    conn, stub, _ = make(server_default())
    gave_up = []
    conn.add_gave_up_listener("t", lambda: gave_up.append(1))
    await conn.connect("wss://x", {})
    stub.server_close(code, "drop")
    await settle(lambda: stub.connect_count == 2 and not conn.reconnecting)
    assert not gave_up


def _loaded_ws(**kw):
    from accelbyte_sdk.core.config import InMemorySettings

    return InMemorySettings(base_url="https://b.io", client_id="c", client_secret="s", **kw).options().ws


def test_reconnect_policy_from_default_settings_equals_default():
    ws = _loaded_ws()
    assert client_default(ws) == client_default()
    assert server_default(ws) == server_default()
    assert client_default(ws).max_attempts == 10


def test_reconnect_policy_explicit_settings_override():
    assert client_default(_loaded_ws(ws_reconnect_max_attempts=3)).max_attempts == 3
    assert client_default(_loaded_ws(ws_reconnect_total_timeout_secs=90)).total_timeout == 90.0
    p = client_default(_loaded_ws(ws_reconnect_base_delay_ms=500, ws_reconnect_max_delay_ms=8000))
    assert (p.base_delay, p.max_delay) == (0.5, 8.0)
    # a value equal to the default is the same as no value
    assert client_default(_loaded_ws(ws_reconnect_max_delay_ms=30000)).max_delay == 30.0


def test_explicit_ws_reconnect_settings_apply_to_the_server_policy_too():
    assert server_default(_loaded_ws(ws_reconnect_max_attempts=3)).max_attempts == 3
    assert server_default(_loaded_ws(ws_reconnect_total_timeout_secs=30)).total_timeout == 30.0
    assert server_default(_loaded_ws()).max_attempts == 10  # unset: 10 attemptsed mode
    assert server_default(WebSocketOptions()).max_attempts == 10
    p = server_default(_loaded_ws(ws_reconnect_base_delay_ms=500, ws_reconnect_max_delay_ms=8000))
    assert (p.base_delay, p.max_delay, p.max_attempts) == (0.5, 8.0, 10)
    assert server_default(_loaded_ws(ws_reconnect_max_delay_ms=30000)).max_delay == 30.0


async def test_server_policy_with_explicit_max_attempts_gives_up_after_three():
    from accelbyte_sdk.core.ws.reconnect_policy import ReconnectPolicy as _RP

    policy = server_default(_loaded_ws(ws_reconnect_max_attempts=3, ws_reconnect_base_delay_ms=1))
    assert isinstance(policy, _RP)
    conn, stub, clock = make(policy)
    gave_up = []
    conn.add_gave_up_listener("t", lambda: gave_up.append(1))
    await conn.connect("wss://x", {})
    stub.fail_connects = 99
    stub.server_close(1006, "drop")
    await settle(lambda: gave_up)
    assert stub.connect_count == 1 + 3
    assert len(clock.delays) == 3


def test_settings_overlay_changes_only_non_default_values():
    opts = WebSocketOptions(reconnect_max=3, backoff_base=500, reconnect_total_timeout=60,
                            massive_outage_threshold=10)
    p = client_default(opts)
    assert (p.max_attempts, p.base_delay, p.max_delay) == (3, 0.5, 30.0)
    assert (p.total_timeout, p.massive_outage_threshold) == (60.0, 10.0)
    assert client_default(WebSocketOptions()).max_attempts == 10
    assert server_default(WebSocketOptions(backoff_cap=5000)).max_delay == 5.0


# ── reconnect ─────────────────────────────────────────────────────────────────


async def test_reconnects_after_unexpected_close_with_backoff():
    conn, stub, clock = make()
    attempts = []
    conn.add_reconnect_attempt_listener("t", lambda n, d: attempts.append((n, d)))
    reconnected = []
    await conn.connect("wss://x", {"Authorization": "old"})
    conn.add_connect_listener("t", lambda: reconnected.append(1))
    stub.fail_connects = 2

    stub.server_close(1006, "drop")
    await settle(lambda: reconnected)

    assert attempts == [(1, 1.0), (2, 2.0), (3, 4.0)]
    assert clock.delays == [1.0, 2.0, 4.0]
    assert stub.connect_count == 4
    assert conn.state() is WSState.CONNECTED
    assert not conn.reconnecting


async def test_messages_flow_after_reconnect():
    conn, stub, _ = make()
    got = []
    conn.add_message_listener("t", got.append)
    await conn.connect("wss://x", {})
    stub.server_close(1006)
    await settle(lambda: stub.state() is WSState.CONNECTED and not conn.reconnecting)
    stub.inject("hello")
    assert got == ["hello"]


async def test_headers_factory_refreshes_token_and_keeps_other_headers():
    calls = []

    async def factory():
        calls.append(1)
        return {"Authorization": f"Bearer fresh{len(calls)}"}

    conn, stub, _ = make(headers_factory=factory)
    await conn.connect("wss://x", {"Authorization": "Bearer old", "X-Ab-ServerID": "ds1"})
    stub.server_close(1006)
    await settle(lambda: stub.connect_count == 2 and not conn.reconnecting)

    assert stub.last_connect_headers == {"Authorization": "Bearer fresh1", "X-Ab-ServerID": "ds1"}


async def test_failing_headers_factory_counts_as_failed_attempt():
    n = 0

    async def factory():
        nonlocal n
        n += 1
        if n == 1:
            raise RuntimeError("token refresh failed")
        return {"Authorization": "Bearer ok"}

    conn, stub, _ = make(headers_factory=factory)
    errors = []
    await conn.connect("wss://x", {})
    conn.add_error_listener("t", errors.append)
    stub.server_close(1006)
    await settle(lambda: stub.connect_count == 2 and not conn.reconnecting)
    assert len(errors) == 1


async def test_stop_close_code_does_not_reconnect():
    conn, stub, clock = make(ReconnectPolicy(jitter=0.0))
    closes = []
    await conn.connect("wss://x", {})
    conn.add_close_listener("t", lambda c, r: closes.append(c))
    stub.server_close(4003, "auth")
    await asyncio.sleep(0.01)

    assert closes == [4003]
    assert stub.connect_count == 1
    assert clock.delays == []


async def test_gives_up_after_max_attempts_and_reports_close():
    conn, stub, clock = make(ReconnectPolicy(max_attempts=2, jitter=0.0))
    closes = []
    await conn.connect("wss://x", {})
    conn.add_close_listener("t", lambda c, r: closes.append((c, r)))
    stub.fail_connects = 99
    stub.server_close(1006, "drop")
    await settle(lambda: len(closes) == 2)

    assert closes == [(1006, "drop"), (1006, "max reconnect attempts reached")]
    assert stub.connect_count == 3  # initial + 2 attempts
    assert not conn.reconnecting


async def test_default_policy_gives_up_after_ten_attempts():
    conn, stub, _ = make(ReconnectPolicy(max_delay=2.0, jitter=0.0))
    closes = []
    await conn.connect("wss://x", {})
    conn.add_close_listener("t", lambda c, r: closes.append(r))
    stub.fail_connects = 99
    stub.server_close(1006)
    await settle(lambda: "max reconnect attempts reached" in closes)
    assert stub.connect_count == 1 + 10  # initial + the 10 attempts
    assert not conn.reconnecting


async def test_reconnect_attempt_logs_warn_with_attempt_limit_and_close_code():
    class Spy(NoOpDebugger):
        def __init__(self):
            self.warnings = []

        def warn(self, msg, *fields):
            self.warnings.append(msg)

    spy = Spy()
    conn, stub, _ = make(ReconnectPolicy(jitter=0.0), debugger=spy)
    await conn.connect("wss://x?token=secret", {"Authorization": "Bearer secret"})
    stub.fail_connects = 1
    stub.server_close(1006)
    await settle(lambda: stub.connect_count == 3 and not conn.reconnecting)

    attempts = [w for w in spy.warnings if "reconnect attempt" in w]
    assert attempts == [
        "[WS] reconnect attempt 1 of 10 in 1.00s (last close code 1006)",
        "[WS] reconnect attempt 2 of 10 in 2.00s (last close code 1006)",
    ]
    assert not any("secret" in w for w in spy.warnings)


async def test_total_timeout_gives_up():
    conn, stub, clock = make(ReconnectPolicy(total_timeout=5.0, base_delay=1.0, jitter=0.0))
    closes = []
    await conn.connect("wss://x", {})
    conn.add_close_listener("t", lambda c, r: closes.append(r))
    stub.fail_connects = 99
    stub.server_close(1006, "drop")
    await settle(lambda: "reconnect timeout reached" in closes)
    assert clock.now >= 5.0


async def test_explicit_close_stops_reconnect_and_reports_once():
    gate = asyncio.Event()

    async def blocked_sleep(delay):
        await gate.wait()

    stub = StubWebSocketConnection()
    conn = ResilientWebSocketConnection(stub, ReconnectPolicy(jitter=0.0), sleep=blocked_sleep)
    closes = []
    await conn.connect("wss://x", {})
    conn.add_close_listener("t", lambda c, r: closes.append((c, r)))
    stub.server_close(1006, "drop")
    await settle(lambda: conn.reconnecting)
    assert conn.state() is WSState.CONNECTING

    await conn.close()

    assert not conn.reconnecting
    assert closes == [(1006, "drop"), (1000, "closed by client")]
    assert stub.connect_count == 1
    gate.set()
    await asyncio.sleep(0.01)
    assert stub.connect_count == 1  # no reconnect after explicit close


async def test_close_while_connected_does_not_reconnect():
    conn, stub, clock = make()
    await conn.connect("wss://x", {})
    await conn.close()
    await asyncio.sleep(0.01)
    assert stub.connect_count == 1 and clock.delays == []
    await conn.close()  # idempotent


async def test_massive_outage_fires_once_per_outage():
    policy = ReconnectPolicy(jitter=0.0, massive_outage_threshold=0.03)
    gate = asyncio.Event()

    async def blocked_sleep(delay):
        await gate.wait()

    stub = StubWebSocketConnection()
    conn = ResilientWebSocketConnection(stub, policy, sleep=blocked_sleep)
    outages = []
    conn.add_massive_outage_listener("t", outages.append)
    await conn.connect("wss://x", {})
    stub.server_close(1006)
    await settle(lambda: outages)
    await asyncio.sleep(0.08)
    assert len(outages) == 1 and 0.01 < outages[0] < 1.0
    gate.set()
    await conn.close()


async def test_massive_outage_handler_gets_measured_seconds_down_not_the_threshold():
    policy = ReconnectPolicy(jitter=0.0, massive_outage_threshold=10.0)
    clock = Clock()
    gate = asyncio.Event()

    async def outage_sleep(delay):
        assert delay == 10.0
        clock.now += 12.5  # the outage watch wakes up late: 2.5 s past the threshold

    async def sleep(delay):
        await gate.wait()  # reconnect backoff stays blocked: the connection stays down

    stub = StubWebSocketConnection()
    conn = ResilientWebSocketConnection(
        stub, policy, sleep=sleep, monotonic=clock.monotonic, outage_sleep=outage_sleep
    )
    outages = []
    conn.add_massive_outage_listener("t", outages.append)
    await conn.connect("wss://x", {})
    stub.server_close(1006)
    await settle(lambda: outages)
    assert outages == [12.5]
    assert isinstance(outages[0], float)
    gate.set()
    await conn.close()


async def test_no_massive_outage_when_reconnected_in_time():
    policy = ReconnectPolicy(jitter=0.0, massive_outage_threshold=0.05)
    conn, stub, _ = make(policy)
    outages = []
    conn.add_massive_outage_listener("t", outages.append)
    await conn.connect("wss://x", {})
    stub.server_close(1006)
    await settle(lambda: stub.connect_count == 2 and not conn.reconnecting)
    await asyncio.sleep(0.1)
    assert outages == []


async def test_listener_exception_does_not_break_events():
    conn, stub, _ = make()
    got = []

    def bad(_):
        raise RuntimeError("boom")

    conn.add_message_listener("a", bad)
    conn.add_message_listener("b", got.append)
    await conn.connect("wss://x", {})
    stub.inject("m")
    assert got == ["m"]


# ── ping (heartbeat) ──────────────────────────────────────────────────────────


async def test_default_connection_pings_at_configured_interval():
    mock_conn = MagicMock()
    mock_conn.close = AsyncMock()
    mock_conn.__aiter__ = lambda self: self
    mock_conn.__anext__ = AsyncMock(side_effect=asyncio.CancelledError)
    with patch(
        "accelbyte_sdk.core.ws.default_websocket_connection.websockets.connect",
        AsyncMock(return_value=mock_conn),
    ) as connect:
        ws = DefaultWebSocketConnection(options=WebSocketOptions(ping_interval=4000))
        await ws.connect("wss://h/", {})
        await ws.close()
    assert connect.await_args.kwargs["ping_interval"] == 4.0
    assert connect.await_args.kwargs["ping_timeout"] == 10.0


async def test_ping_interval_zero_disables_ping():
    mock_conn = MagicMock()
    mock_conn.close = AsyncMock()
    mock_conn.__aiter__ = lambda self: self
    mock_conn.__anext__ = AsyncMock(side_effect=asyncio.CancelledError)
    with patch(
        "accelbyte_sdk.core.ws.default_websocket_connection.websockets.connect",
        AsyncMock(return_value=mock_conn),
    ) as connect:
        ws = DefaultWebSocketConnection(options=WebSocketOptions(ping_interval=0))
        await ws.connect("wss://h/", {})
        await ws.close()
    assert connect.await_args.kwargs["ping_interval"] is None
