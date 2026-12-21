# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from __future__ import annotations

import asyncio
import json

import pytest

from accelbyte_sdk import AccelByteSDK
from accelbyte_sdk.core.clock import NoOpServerTimeClock
from accelbyte_sdk.core.types.enums import WSState
from accelbyte_sdk.core.types.token_data import TokenData
from accelbyte_sdk.core.ws.stub_websocket_connection import StubWebSocketConnection
from accelbyte_sdk.services.lobby import LobbyWs
from accelbyte_sdk.wrappers import (
    ManagedChatService,
    ManagedDsHubService,
    ManagedLobbyService,
    ManagedWatchdogService,
    Wrappers,
)

from datetime import datetime, timezone

BASE = "https://demo.accelbyte.io"


@pytest.fixture
async def sdk():
    async with AccelByteSDK(
        base_url=BASE, client_id="cid", client_secret="csec", namespace="ns",
        server_time=NoOpServerTimeClock(),
        ws_reconnect_base_delay_ms=1, ws_reconnect_max_delay_ms=2,
    ) as instance:
        await instance.credentials.store_token(
            TokenData(access_token="tok-1", expires_in=3600, issued_at=datetime.now(timezone.utc))
        )
        yield instance


async def settle(cond, timeout=2.0):
    end = asyncio.get_running_loop().time() + timeout
    while not cond():
        assert asyncio.get_running_loop().time() < end, "condition not reached"
        await asyncio.sleep(0.001)


async def test_get_is_idempotent_and_custom_connection_only_honoured_first(sdk):
    first_conn, second_conn = StubWebSocketConnection(), StubWebSocketConnection()
    w = Wrappers(sdk)

    a = await w.get_lobby(first_conn)
    b = await Wrappers(sdk).get_lobby(second_conn)

    assert a is b
    assert isinstance(a, ManagedLobbyService)
    await a.connect()
    assert first_conn.connect_count == 1 and second_conn.connect_count == 0


async def test_each_service_has_its_own_cached_instance(sdk):
    w = Wrappers(sdk)
    lobby, chat = await w.get_lobby(), await w.get_chat()
    assert lobby is not chat
    assert isinstance(chat, ManagedChatService)
    assert isinstance(await w.get_dshub(), ManagedDsHubService)
    assert isinstance(await w.get_watchdog(), ManagedWatchdogService)


async def test_policies_follow_section_6a(sdk):
    w = Wrappers(sdk)
    assert (await w.get_lobby()).connection.policy.max_attempts == 10
    assert (await w.get_chat()).connection.policy.stop_on_close_codes
    assert (await w.get_dshub()).connection.policy.max_attempts == 10
    assert (await w.get_watchdog()).connection.policy.max_attempts == 10
    assert (await w.get_dshub()).connection.policy.total_timeout == 60.0


async def test_connect_is_explicit(sdk):
    conn = StubWebSocketConnection()
    lobby = await Wrappers(sdk).get_lobby(conn)
    assert conn.connect_count == 0 and not lobby.is_connected

    await lobby.connect()

    assert lobby.is_connected
    assert conn.last_connect_headers["Authorization"] == "Bearer tok-1"
    assert conn.last_connect_url.startswith("wss://demo.accelbyte.io")


async def test_pass_through_to_generated_service(sdk):
    lobby = await Wrappers(sdk).get_lobby(StubWebSocketConnection())
    assert isinstance(lobby.inner, LobbyWs)
    assert lobby.accept_friends.__func__ is LobbyWs.accept_friends  # no re-implementation
    with pytest.raises(AttributeError):
        lobby.does_not_exist


async def test_reconnect_injects_fresh_token_and_session_header(sdk):
    conn = StubWebSocketConnection()
    lobby = await Wrappers(sdk).get_lobby(conn)
    attempts = []
    lobby.on_reconnect_attempt(lambda n, d: attempts.append(n))
    await lobby.connect()
    lobby.inner._session_id = "sess-9"  # captured from a server message in real use
    await sdk.credentials.store_token(
        TokenData(access_token="tok-2", expires_in=3600, issued_at=datetime.now(timezone.utc))
    )
    conn.fail_connects = 1

    conn.server_close(1006, "drop")
    await settle(lambda: conn.connect_count == 3 and lobby.is_connected)

    assert attempts == [1, 2]
    assert conn.last_connect_headers["Authorization"] == "Bearer tok-2"
    assert conn.last_connect_headers["X-Ab-LobbySessionId"] == "sess-9"


async def test_disconnect_is_final(sdk):
    conn = StubWebSocketConnection()
    lobby = await Wrappers(sdk).get_lobby(conn)
    await lobby.connect()
    await lobby.disconnect()
    await asyncio.sleep(0.02)
    assert conn.connect_count == 1 and conn.state() is WSState.DISCONNECTED


async def test_sdk_close_disconnects_managed_services(sdk):
    conn = StubWebSocketConnection()
    lobby = await Wrappers(sdk).get_lobby(conn)
    await lobby.connect()
    await sdk.service_registry().aclose()
    assert conn.state() is WSState.DISCONNECTED


async def test_massive_outage_event_exposed(sdk):
    from accelbyte_sdk.core.ws.reconnect_policy import ReconnectPolicy

    conn = StubWebSocketConnection()
    chat = await Wrappers(sdk).get_chat(conn)
    chat.connection._policy = ReconnectPolicy(jitter=0.0, base_delay=5.0,
                                              massive_outage_threshold=0.02)
    outages = []
    chat.on_massive_outage(outages.append)
    await chat.connect()
    conn.server_close(1006)
    await settle(lambda: outages)
    assert len(outages) == 1 and 0.01 < outages[0] < 1.0
    await chat.disconnect()


async def test_reconnected_event_fires_after_a_drop_only(sdk):
    conn = StubWebSocketConnection()
    lobby = await Wrappers(sdk).get_lobby(conn)
    reconnected = []
    lobby.on_reconnected(lambda: reconnected.append(1))
    assert lobby.state is WSState.DISCONNECTED

    await lobby.connect()
    assert reconnected == [] and lobby.state is WSState.CONNECTED

    conn.server_close(1006, "drop")
    await settle(lambda: reconnected)
    assert reconnected == [1]

    await lobby.disconnect()
    await lobby.connect()
    assert reconnected == [1], "an explicit connect after disconnect is not a reconnect"
    await lobby.disconnect()


async def test_gave_up_event_fires_when_the_policy_stops_retrying(sdk):
    from accelbyte_sdk.core.ws.reconnect_policy import ReconnectPolicy

    conn = StubWebSocketConnection()
    chat = await Wrappers(sdk).get_chat(conn)
    chat.connection._policy = ReconnectPolicy(max_attempts=1, jitter=0.0, base_delay=0.001)
    closes, gave_up = [], []
    chat.connection.add_close_listener("t", lambda code, reason: closes.append(code))
    chat.on_gave_up(lambda: gave_up.append(len(closes)))
    await chat.connect()
    conn.fail_connects = 10

    conn.server_close(1006)
    await settle(lambda: gave_up)

    assert gave_up == [len(closes)] and closes, "close listeners run before the give-up event"
    await chat.disconnect()
    assert len(gave_up) == 1, "an explicit disconnect is not a give-up"


# ── watchdog ─────────────────────────────────────────────────────────────────


WATCHDOG_PLAIN = "ws" + "://localhost:5555/watchdog"


def frames(conn: StubWebSocketConnection) -> list[dict]:
    return [json.loads(f) for f in conn.sent]


async def test_watchdog_ready_then_heartbeat_ticker(sdk):
    conn = StubWebSocketConnection()
    dog = await Wrappers(sdk).get_watchdog(conn)

    r = await dog.connect_and_ready("ds_abc", url=WATCHDOG_PLAIN, heartbeat_interval=0.01)

    assert r.is_ok()
    assert conn.last_connect_url == WATCHDOG_PLAIN
    assert conn.last_connect_headers["ams-dsid"] == "ds_abc"
    assert "Authorization" not in conn.last_connect_headers
    assert frames(conn)[0] == {"ready": {"dsid": "ds_abc"}}
    await settle(lambda: any("heartbeat" in f for f in frames(conn)))
    # no heartbeat may precede ready
    assert "ready" in frames(conn)[0]
    await dog.disconnect()
    count = len(conn.sent)
    await asyncio.sleep(0.05)
    assert len(conn.sent) == count  # ticker stopped


async def test_watchdog_defaults_url_and_reads_ds_id_from_env(sdk, monkeypatch):
    monkeypatch.setenv("DS_ID", "ds_env")
    monkeypatch.delenv("AMS_WATCHDOG_URL", raising=False)
    conn = StubWebSocketConnection()
    dog = await Wrappers(sdk).get_watchdog(conn)

    await dog.connect_and_ready(heartbeat_interval=60)

    assert conn.last_connect_url == WATCHDOG_PLAIN
    assert conn.last_connect_headers["ams-dsid"] == "ds_env"
    await dog.disconnect()


async def test_watchdog_url_env_override_and_missing_ds_id(sdk, monkeypatch):
    monkeypatch.delenv("DS_ID", raising=False)
    monkeypatch.setattr("sys.argv", ["prog"])
    dog = await Wrappers(sdk).get_watchdog(StubWebSocketConnection())
    with pytest.raises(ValueError):
        await dog.connect_and_ready()

    monkeypatch.setattr("sys.argv", ["prog", "-dsid", "ds_cli"])
    monkeypatch.setenv("AMS_WATCHDOG_URL", "ws://watchdog.local/wd")
    await dog.connect_and_ready(heartbeat_interval=60)
    assert dog.connection._url == "ws://watchdog.local/wd"
    assert dog.connection._headers["ams-dsid"] == "ds_cli"
    await dog.disconnect()


async def test_watchdog_sends_ready_again_after_reconnect(sdk):
    conn = StubWebSocketConnection()
    dog = await Wrappers(sdk).get_watchdog(conn)
    await dog.connect_and_ready("ds_abc", heartbeat_interval=60)
    assert sum("ready" in f for f in frames(conn)) == 1

    conn.server_close(1006, "drop")
    await settle(lambda: sum("ready" in f for f in frames(conn)) == 2)

    assert frames(conn)[-1] == {"ready": {"dsid": "ds_abc"}}
    await dog.disconnect()


async def test_watchdog_does_not_ready_after_explicit_disconnect(sdk):
    conn = StubWebSocketConnection()
    dog = await Wrappers(sdk).get_watchdog(conn)
    await dog.connect_and_ready("ds_abc", heartbeat_interval=60)
    await dog.disconnect()
    await asyncio.sleep(0.02)
    assert sum("ready" in f for f in frames(conn)) == 1


async def test_watchdog_reconnect_has_no_bearer_and_gates_heartbeat_until_ready(sdk):
    conn = StubWebSocketConnection()
    dog = await Wrappers(sdk).get_watchdog(conn)
    await dog.connect_and_ready("ds_abc", heartbeat_interval=60)
    assert dog._heartbeat is not None

    conn.server_close(1006, "drop")
    assert dog._heartbeat is None  # stopped on disconnect, not running while down
    await settle(lambda: sum("ready" in f for f in frames(conn)) == 2)

    assert conn.connect_count == 2
    assert conn.last_connect_headers["ams-dsid"] == "ds_abc"
    assert "Authorization" not in conn.last_connect_headers
    await settle(lambda: dog._heartbeat is not None)  # re-armed only after ready
    await dog.disconnect()
    assert dog._heartbeat is None


async def test_watchdog_reset_session_timeout_raw_int_and_default(sdk):
    conn = StubWebSocketConnection()
    dog = await Wrappers(sdk).get_watchdog(conn)
    await dog.connect_and_ready("ds_abc", heartbeat_interval=60)

    await dog.reset_session_timeout(300_000_000_000)
    await dog.reset_session_timeout()

    assert conn.sent[-2] == '{"reset_session_timeout":{"new_timeout":300000000000}}'
    assert conn.sent[-1] == '{"reset_session_timeout":{}}'
    await dog.disconnect()


async def test_watchdog_drain_handler_receives_current_state(sdk):
    conn = StubWebSocketConnection()
    dog = await Wrappers(sdk).get_watchdog(conn)
    got = []

    async def on_drain(n):
        got.append(n.current_state)

    dog.on_drain_notif(on_drain)
    await dog.connect_and_ready("ds_abc", heartbeat_interval=60)
    conn.inject('{"drain":{"currentState":"draining"}}')
    await settle(lambda: got)

    assert got == ["draining"]
    await dog.disconnect()


# ── watchdog: ds_id and heartbeat interval resolution order ──────────────────


async def _sdk_with(**settings):
    sdk = AccelByteSDK(
        base_url=BASE, client_id="cid", client_secret="csec", namespace="ns",
        server_time=NoOpServerTimeClock(), **settings,
    )
    await sdk.credentials.store_token(
        TokenData(access_token="tok-1", expires_in=3600, issued_at=datetime.now(timezone.utc))
    )
    return sdk


def _record_schedule(sdk, monkeypatch) -> list[float]:
    intervals: list[float] = []
    real = sdk.scheduler.schedule

    def schedule(interval, fn, *a, **kw):
        intervals.append(interval)
        return real(interval, fn, *a, **kw)

    monkeypatch.setattr(sdk.scheduler, "schedule", schedule)
    return intervals


@pytest.fixture
def clean_ds_env(monkeypatch):
    monkeypatch.delenv("DS_ID", raising=False)
    monkeypatch.delenv("AMS_WATCHDOG_URL", raising=False)
    monkeypatch.setattr("sys.argv", ["prog"])


async def _ds_id_used(sdk, *args) -> str:
    dog = await Wrappers(sdk).get_watchdog(StubWebSocketConnection())  # same instance per sdk
    await dog.connect_and_ready(*args, heartbeat_interval=60)
    await dog.disconnect()
    return dog.connection._headers["ams-dsid"]


async def test_watchdog_ds_id_order_argument_then_setting_then_env_then_arg(clean_ds_env, monkeypatch):
    async with await _sdk_with(ds_id="ds_setting") as sdk:
        monkeypatch.setenv("DS_ID", "ds_env")
        monkeypatch.setattr("sys.argv", ["prog", "-dsid", "ds_cli"])
        assert await _ds_id_used(sdk, "ds_arg") == "ds_arg"
        assert await _ds_id_used(sdk) == "ds_setting"
    async with await _sdk_with() as sdk:
        assert await _ds_id_used(sdk) == "ds_env"
        monkeypatch.delenv("DS_ID")
        assert await _ds_id_used(sdk) == "ds_cli"
        monkeypatch.setattr("sys.argv", ["prog"])
        dog = await Wrappers(sdk).get_watchdog(StubWebSocketConnection())
        with pytest.raises(ValueError):
            await dog.connect_and_ready()


async def test_watchdog_heartbeat_interval_order_argument_then_setting_then_15(clean_ds_env, monkeypatch):
    async with await _sdk_with(ams_heartbeat_interval_secs=7) as sdk:
        intervals = _record_schedule(sdk, monkeypatch)
        dog = await Wrappers(sdk).get_watchdog(StubWebSocketConnection())
        await dog.connect_and_ready("ds", heartbeat_interval=3)
        await dog.disconnect()
        await dog.connect_and_ready("ds")
        await dog.disconnect()
        assert intervals == [3, 7]
    async with await _sdk_with() as sdk:
        intervals = _record_schedule(sdk, monkeypatch)
        dog = await Wrappers(sdk).get_watchdog(StubWebSocketConnection())
        await dog.connect_and_ready("ds")
        await dog.disconnect()
        assert intervals == [15]
