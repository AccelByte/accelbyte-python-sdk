# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""Managed (reconnect-aware) WebSocket services, Porting guide section 6a.

``Wrappers(sdk).get_lobby()`` (and ``get_chat`` / ``get_dshub`` / ``get_watchdog``)
return one cached ``Managed*Service`` per SDK instance. It owns a
``ResilientWebSocketConnection`` around the generated ``*Ws`` service and is a pure
pass-through for every request, ``on_*`` / ``off_*`` subscription and other member of
the generated service. Connecting is always explicit; ``disconnect()`` is final (no
reconnect after it).

Lobby and Chat use the ``client_default`` policy (10 attempts, 60 s in total, stops on close
codes 4001-4004); DSHub and Watchdog use ``server_default`` (the same attempts and total time,
retries on any close code). The ``ws_reconnect_*`` settings override both.
"""

from __future__ import annotations

import asyncio
import os
import sys
from collections.abc import Callable
from typing import TYPE_CHECKING, Any, ClassVar

from accelbyte_sdk.core.http.log_redaction import LogRedactor
from accelbyte_sdk.core.types.enums import WSState
from accelbyte_sdk.core.types.result import Result
from accelbyte_sdk.core.interfaces.scheduler import SchedulerHandle
from accelbyte_sdk.core.interfaces.websocket_connection import WebSocketConnection
from accelbyte_sdk.core.ws.default_websocket_connection import DefaultWebSocketConnection
from accelbyte_sdk.core.ws.reconnect_policy import ReconnectPolicy, client_default, server_default
from accelbyte_sdk.core.ws.resilient_websocket_connection import ResilientWebSocketConnection

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK

# The AMS watchdog's own connection target, the one plain-ws exception (Settings-Spec section 4 rule 6).
# Set via with_url, so it bypasses the base_url/service_urls check. Built from parts.
_LOCAL_WATCHDOG_SCHEME = "ws"
WATCHDOG_DEFAULT_URL = f"{_LOCAL_WATCHDOG_SCHEME}://localhost:5555/watchdog"
WATCHDOG_HEARTBEAT_SECONDS = 15.0


class ManagedWsService:
    """Pure pass-through to a generated WS service, plus connection management."""

    #: Generated ``*Ws`` class, resolved lazily so uninstalled services cost nothing.
    _loader: ClassVar[Callable[[], type]]
    #: Policy preset: ``client_default`` or ``server_default``.
    _policy_factory: ClassVar[Callable[..., ReconnectPolicy]] = staticmethod(client_default)

    def __init__(self, sdk: AccelByteSDK, connection: WebSocketConnection | None = None) -> None:
        self._sdk = sdk
        self._extra_headers: dict[str, str] | None = None
        raw = connection or DefaultWebSocketConnection(
            debugger=sdk.debugger, options=sdk.config.options().ws,
            redactor=LogRedactor(sdk.config.options().logging.redact_keys),
            log_bodies=sdk.config.options().logging.http_body,
        )
        policy = type(self)._policy_factory(sdk.config.options().ws)
        self._conn = ResilientWebSocketConnection(
            raw, policy, headers_factory=self._reconnect_headers, debugger=sdk.debugger
        )
        self._service = type(self)._loader()(sdk, connection=self._conn)

    # ── Contract ─────────────────────────────────────────────────────────────

    @property
    def inner(self) -> Any:
        """The generated service. Prefer the pass-through members on this object."""
        return self._service

    @property
    def connection(self) -> ResilientWebSocketConnection:
        """The ``ResilientWebSocketConnection`` this service owns around the generated service."""
        return self._conn

    @property
    def is_connected(self) -> bool:
        """``True`` when ``state()`` is ``WSState.CONNECTED``."""
        return self._conn.state() is WSState.CONNECTED

    @property
    def state(self) -> WSState:
        """Connection state; ``CONNECTING`` while a reconnect is pending."""
        return self._conn.state()

    async def connect(self, extra_headers: dict[str, str] | None = None) -> None:
        """Explicit connect; the SDK never connects on its own."""
        self._extra_headers = extra_headers
        await self._service.connect(extra_headers)

    async def disconnect(self) -> None:
        """Close the connection for good: no reconnect follows an explicit disconnect."""
        await self._service.disconnect()

    def on_reconnected(self, handler: Callable[[], None]) -> None:
        """``handler()`` after an automatic reconnect succeeded (not after the first connect or an explicit connect)."""
        self._conn.add_reconnected_listener(f"managed:{id(handler):x}", handler)

    def off_reconnected(self, handler: Callable[[], None]) -> None:
        """Remove a handler added with ``on_reconnected`` (matched by the handler object)."""
        self._conn.remove_reconnected_listener(f"managed:{id(handler):x}")

    def on_gave_up(self, handler: Callable[[], None]) -> None:
        """``handler()`` once per outage when the reconnect policy stops retrying; the connection stays closed."""
        self._conn.add_gave_up_listener(f"managed:{id(handler):x}", handler)

    def off_gave_up(self, handler: Callable[[], None]) -> None:
        """Remove a handler added with ``on_gave_up`` (matched by the handler object)."""
        self._conn.remove_gave_up_listener(f"managed:{id(handler):x}")

    def on_reconnect_attempt(self, handler: Callable[[int, float], None]) -> None:
        """``handler(attempt, delay_seconds)`` before every reconnect attempt."""
        self._conn.add_reconnect_attempt_listener(f"managed:{id(handler):x}", handler)

    def off_reconnect_attempt(self, handler: Callable[[int, float], None]) -> None:
        """Remove a handler added with ``on_reconnect_attempt`` (matched by the handler object)."""
        self._conn.remove_reconnect_attempt_listener(f"managed:{id(handler):x}")

    def on_massive_outage(self, handler: Callable[[float], None]) -> None:
        """``handler(seconds)`` once an outage outlasts ``ws_massive_outage_threshold_secs``."""
        self._conn.add_massive_outage_listener(f"managed:{id(handler):x}", handler)

    def off_massive_outage(self, handler: Callable[[float], None]) -> None:
        """Remove a handler added with ``on_massive_outage`` (matched by the handler object)."""
        self._conn.remove_massive_outage_listener(f"managed:{id(handler):x}")

    async def __aenter__(self):
        return self

    async def __aexit__(self, *_) -> None:
        await self.disconnect()

    def __getattr__(self, name: str) -> Any:
        # Only reached for names this class does not define: delegate to the generated service.
        if name.startswith("__") or name in ("_service", "_conn", "_sdk"):
            raise AttributeError(name)
        return getattr(self._service, name)

    async def _reconnect_headers(self) -> dict[str, str]:
        # Fresh bearer token and the captured session id on every reconnect attempt.
        return await self._service.connect_headers(self._extra_headers)


class ManagedLobbyService(ManagedWsService):
    """Managed Lobby WebSocket service around the generated ``LobbyWs``; reconnects with the ``client_default`` policy."""

    _policy_factory = staticmethod(client_default)

    @staticmethod
    def _loader() -> type:
        from accelbyte_sdk.services.lobby import LobbyWs

        return LobbyWs


class ManagedChatService(ManagedWsService):
    """Managed Chat WebSocket service around the generated ``ChatWs``; reconnects with the ``client_default`` policy."""

    _policy_factory = staticmethod(client_default)

    @staticmethod
    def _loader() -> type:
        from accelbyte_sdk.services.chat import ChatWs

        return ChatWs


class ManagedDsHubService(ManagedWsService):
    """Managed DSHub WebSocket service around the generated ``DshubWs``; reconnects with the ``server_default`` policy."""

    _policy_factory = staticmethod(server_default)

    @staticmethod
    def _loader() -> type:
        from accelbyte_sdk.services.dshub import DshubWs

        return DshubWs


class ManagedWatchdogService(ManagedWsService):
    """AMS watchdog (Porting guide section 15): ready, then a heartbeat every 15 s."""

    _policy_factory = staticmethod(server_default)

    def __init__(self, sdk: AccelByteSDK, connection: WebSocketConnection | None = None) -> None:
        super().__init__(sdk, connection)
        self._ds_id: str | None = None
        self._heartbeat: SchedulerHandle | None = None
        self._heartbeat_interval = WATCHDOG_HEARTBEAT_SECONDS
        # True once ready was acknowledged by a successful send; a reconnect repeats it.
        self._ready_once = False
        self._reconnect_tasks: set[asyncio.Task] = set()
        self._conn.add_connect_listener("managed-watchdog", self._on_connected)
        self._conn.add_close_listener("managed-watchdog", self._on_closed)

    @staticmethod
    def _loader() -> type:
        from accelbyte_sdk.services.watchdog import WatchdogWs

        return WatchdogWs

    async def connect_and_ready(
        self,
        ds_id: str | None = None,
        url: str | None = None,
        heartbeat_interval: float | None = None,
    ) -> Result[None]:
        """Connect, send ``ready`` and start the heartbeat ticker (only after ready).

        ``ds_id`` falls back to the ``ds_id`` setting, the ``DS_ID`` environment variable,
        then ``-dsid <id>``; ``heartbeat_interval`` to the ``ams_heartbeat_interval_secs``
        setting, then 15 s;
        ``url`` to ``AMS_WATCHDOG_URL``, then ``WATCHDOG_DEFAULT_URL`` (plain ws allowed here only). After a
        reconnect ``ready`` is sent again automatically.
        """
        options = self._sdk.config.options()
        resolved = ds_id or options.ds_id or os.environ.get("DS_ID") or _dsid_from_argv()
        if not resolved:
            raise ValueError("watchdog needs a DS id: pass ds_id, set the ds_id setting or DS_ID, or use -dsid")
        self._ds_id = resolved
        self._service.with_ds_id(resolved)
        self._service.with_url(url or os.environ.get("AMS_WATCHDOG_URL") or WATCHDOG_DEFAULT_URL)
        self._heartbeat_interval = float(
            heartbeat_interval
            or options.ams_heartbeat_interval_secs
            or WATCHDOG_HEARTBEAT_SECONDS
        )
        self._ready_once = False
        await self.connect()
        ready = await self._service.ready(resolved)
        if ready.is_ok():
            self._ready_once = True
            self._start_heartbeat()
        return ready

    async def disconnect(self) -> None:
        """Stop the heartbeat, forget the DS id (so no ``ready`` is re-sent), cancel pending re-ready tasks, then close for good."""
        self._stop_heartbeat()
        self._ds_id = None  # no re-ready after an explicit disconnect
        self._ready_once = False
        for task in list(self._reconnect_tasks):
            task.cancel()
        self._reconnect_tasks.clear()
        await super().disconnect()

    # ── internals ────────────────────────────────────────────────────────────

    def _start_heartbeat(self) -> None:
        self._stop_heartbeat()
        self._heartbeat = self._sdk.scheduler.schedule(self._heartbeat_interval, self._beat)

    def _stop_heartbeat(self) -> None:
        if self._heartbeat is not None:
            self._heartbeat.cancel()
            self._heartbeat = None

    async def _beat(self) -> None:
        if self.is_connected:
            await self._service.heartbeat()

    def _on_closed(self, code: int, reason: str) -> None:
        # The ticker only runs while connected and ready; a reconnect re-arms it.
        self._stop_heartbeat()

    def _on_connected(self) -> None:
        # Fires on every connect. The first one is handled by connect_and_ready; a
        # connect after ready was already sent is a reconnect and needs ready again.
        if self._ds_id is None or not self._ready_once:
            return
        task = asyncio.ensure_future(self._reready())
        self._reconnect_tasks.add(task)
        task.add_done_callback(self._reconnect_tasks.discard)

    async def _reready(self) -> None:
        if self._ds_id is not None and (await self._service.ready(self._ds_id)).is_ok():
            self._start_heartbeat()


def _dsid_from_argv() -> str | None:
    args = sys.argv[1:]
    for i, arg in enumerate(args):
        if arg == "-dsid" and i + 1 < len(args):
            return args[i + 1]
        if arg.startswith("-dsid="):
            return arg.split("=", 1)[1]
    return None
