# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from __future__ import annotations

import asyncio
import random
import time
from collections.abc import Awaitable, Callable

from accelbyte_sdk.core.interfaces.debugger import Debugger
from accelbyte_sdk.core.interfaces.websocket_connection import WebSocketConnection
from accelbyte_sdk.core.types.enums import WSState
from accelbyte_sdk.core.ws.reconnect_policy import ReconnectPolicy, client_default

HeadersFactory = Callable[[], Awaitable[dict[str, str]]]


class ResilientWebSocketConnection(WebSocketConnection):
    """Wraps any WebSocketConnection with reconnect (Porting guide sections 6, 6a).

    After an unexpected close it reconnects with exponential backoff and jitter
    under a :class:`ReconnectPolicy`, until the attempt limit, the total timeout, a
    stop close code, or an explicit :meth:`close`. ``headers_factory`` runs before
    every reconnect and its entries overwrite the headers of the last connect, so a
    fresh bearer token is injected each time.

    Events beyond the plain listeners: reconnect attempts (attempt number and the
    delay before it) and a massive outage (disconnected longer than the policy's
    threshold, fired once per outage). Close listeners receive every close the inner
    connection reports, including those that are followed by a reconnect.
    The heartbeat is the inner transport's ping (``ws_ping_interval_ms``).
    """

    def __init__(
        self,
        inner: WebSocketConnection,
        policy: ReconnectPolicy | None = None,
        *,
        headers_factory: HeadersFactory | None = None,
        debugger: Debugger | None = None,
        sleep: Callable[[float], Awaitable[None]] = asyncio.sleep,
        monotonic: Callable[[], float] = time.monotonic,
        outage_sleep: Callable[[float], Awaitable[None]] = asyncio.sleep,
        rng: Callable[[], float] = random.random,
    ) -> None:
        self._inner = inner
        self._policy = policy or client_default()
        self._headers_factory = headers_factory
        self._debugger = debugger
        self._sleep = sleep
        self._monotonic = monotonic
        self._outage_sleep = outage_sleep
        self._rng = rng
        self._url = ""
        self._headers: dict[str, str] = {}
        self._manual_close = False
        self._last_close_code: int | None = None
        self._reconnect_task: asyncio.Task | None = None
        self._outage_task: asyncio.Task | None = None
        self._connect: dict[str, Callable[[], None]] = {}
        self._message: dict[str, Callable[[str], None]] = {}
        self._error: dict[str, Callable[[Exception], None]] = {}
        self._close: dict[str, Callable[[int, str], None]] = {}
        self._attempt_listeners: dict[str, Callable[[int, float], None]] = {}
        self._outage_listeners: dict[str, Callable[[float], None]] = {}
        self._reconnected_listeners: dict[str, Callable[[], None]] = {}
        self._gave_up_listeners: dict[str, Callable[[], None]] = {}
        lid = f"__resilient_{id(self):x}"
        inner.add_connect_listener(lid, lambda: self._notify(self._connect))
        inner.add_message_listener(lid, lambda m: self._notify(self._message, m))
        inner.add_error_listener(lid, lambda e: self._notify(self._error, e))
        inner.add_close_listener(lid, self._on_inner_close)
        self._lid = lid

    @property
    def policy(self) -> ReconnectPolicy:
        return self._policy

    @property
    def reconnecting(self) -> bool:
        return self._reconnect_task is not None and not self._reconnect_task.done()

    # ── WebSocketConnection ──────────────────────────────────────────────────

    async def connect(self, url: str, headers: dict[str, str]) -> None:
        self._url = url
        self._headers = dict(headers)
        self._manual_close = False
        self._cancel_background()
        await self._inner.connect(url, headers)

    async def send(self, text: str) -> None:
        await self._inner.send(text)

    async def send_binary(self, data: bytes) -> None:
        await self._inner.send_binary(data)

    async def close(self) -> None:
        self._manual_close = True
        was_reconnecting = self.reconnecting
        await self._cancel_background_and_wait()
        await self._inner.close()
        if was_reconnecting:
            # The inner connection was already down, so it reported no close of its own.
            self._notify(self._close, 1000, "closed by client")

    def state(self) -> WSState:
        state = self._inner.state()
        if state is WSState.DISCONNECTED and self.reconnecting:
            return WSState.CONNECTING
        return state

    # ── Listener registration ────────────────────────────────────────────────

    def add_connect_listener(self, listener_id: str, fn: Callable[[], None]) -> None:
        self._connect[listener_id] = fn

    def remove_connect_listener(self, listener_id: str) -> None:
        self._connect.pop(listener_id, None)

    def add_message_listener(self, listener_id: str, fn: Callable[[str], None]) -> None:
        self._message[listener_id] = fn

    def remove_message_listener(self, listener_id: str) -> None:
        self._message.pop(listener_id, None)

    def add_error_listener(self, listener_id: str, fn: Callable[[Exception], None]) -> None:
        self._error[listener_id] = fn

    def remove_error_listener(self, listener_id: str) -> None:
        self._error.pop(listener_id, None)

    def add_close_listener(self, listener_id: str, fn: Callable[[int, str], None]) -> None:
        self._close[listener_id] = fn

    def remove_close_listener(self, listener_id: str) -> None:
        self._close.pop(listener_id, None)

    def add_reconnect_attempt_listener(self, listener_id: str, fn: Callable[[int, float], None]) -> None:
        """``fn(attempt, delay_seconds)`` before each reconnect attempt (1-based)."""
        self._attempt_listeners[listener_id] = fn

    def remove_reconnect_attempt_listener(self, listener_id: str) -> None:
        self._attempt_listeners.pop(listener_id, None)

    def add_massive_outage_listener(self, listener_id: str, fn: Callable[[float], None]) -> None:
        """``fn(seconds_disconnected)`` once an outage outlasts the policy threshold."""
        self._outage_listeners[listener_id] = fn

    def remove_massive_outage_listener(self, listener_id: str) -> None:
        self._outage_listeners.pop(listener_id, None)

    def add_reconnected_listener(self, listener_id: str, fn: Callable[[], None]) -> None:
        """``fn()`` after an automatic reconnect succeeded and the connect listeners ran.

        Not called for the first connect, nor for a ``connect()`` that follows an explicit ``close()``.
        """
        self._reconnected_listeners[listener_id] = fn

    def remove_reconnected_listener(self, listener_id: str) -> None:
        self._reconnected_listeners.pop(listener_id, None)

    def add_gave_up_listener(self, listener_id: str, fn: Callable[[], None]) -> None:
        """``fn()`` once per outage when the policy stops retrying, after the close listeners.

        Policy stops: max attempts, total timeout, or a close code the policy does not retry.
        Never called for an explicit ``close()``.
        """
        self._gave_up_listeners[listener_id] = fn

    def remove_gave_up_listener(self, listener_id: str) -> None:
        self._gave_up_listeners.pop(listener_id, None)

    # ── Internals ────────────────────────────────────────────────────────────

    def _notify(self, listeners: dict[str, Callable], *args) -> None:
        for fn in list(listeners.values()):
            try:
                fn(*args)
            except Exception as exc:
                if self._debugger is not None:
                    self._debugger.error(f"websocket listener raised: {exc!r}")

    def _on_inner_close(self, code: int, reason: str) -> None:
        self._last_close_code = code
        self._notify(self._close, code, reason)
        if not self._manual_close and self._policy.should_stop(code):
            if self._debugger is not None:
                self._debugger.warn(f"[WS] giving up reconnecting: close code {code} is not retried")
            self._notify(self._gave_up_listeners)
        if self._manual_close or self._policy.should_stop(code) or self.reconnecting:
            return
        self._reconnect_task = asyncio.ensure_future(self._reconnect_loop())
        self._start_outage_watch()

    def _start_outage_watch(self) -> None:
        if self._outage_task is not None and not self._outage_task.done():
            return

        down_since = self._monotonic()

        async def watch() -> None:
            await self._outage_sleep(self._policy.massive_outage_threshold)
            if not self._manual_close and self._inner.state() is not WSState.CONNECTED:
                down = float(self._monotonic() - down_since)
                if self._debugger is not None:
                    self._debugger.warn(f"[WS] massive outage: still disconnected after {down:.1f}s")
                self._notify(self._outage_listeners, down)

        self._outage_task = asyncio.ensure_future(watch())

    async def _reconnect_loop(self) -> None:
        policy = self._policy
        started = self._monotonic()
        attempt = 0
        while not self._manual_close:
            if attempt >= policy.max_attempts:
                return self._give_up("max reconnect attempts reached")
            if self._monotonic() - started >= policy.total_timeout:
                return self._give_up("reconnect timeout reached")
            delay = policy.backoff(attempt, self._rng)
            self._notify(self._attempt_listeners, attempt + 1, delay)
            if self._debugger is not None:
                # Never the URL or headers: they carry the bearer token.
                self._debugger.warn(
                    f"[WS] reconnect attempt {attempt + 1} of {policy.max_attempts} "
                    f"in {delay:.2f}s (last close code {self._last_close_code})"
                )
            await self._sleep(delay)
            if self._manual_close:
                return
            try:
                headers = dict(self._headers)
                if self._headers_factory is not None:
                    headers.update(await self._headers_factory())
                    self._headers = dict(headers)
                await self._inner.connect(self._url, headers)
            except asyncio.CancelledError:
                raise
            except Exception as exc:
                attempt += 1
                self._notify(self._error, exc)
                continue
            self._cancel_outage_watch()
            self._notify(self._reconnected_listeners)
            return

    def _give_up(self, reason: str) -> None:
        if self._debugger is not None:
            self._debugger.warn(f"[WS] giving up reconnecting: {reason}")
        self._cancel_outage_watch()
        self._notify(self._close, 1006, reason)
        self._notify(self._gave_up_listeners)

    def _cancel_outage_watch(self) -> None:
        if self._outage_task is not None and not self._outage_task.done():
            self._outage_task.cancel()
        self._outage_task = None

    def _cancel_background(self) -> None:
        current = asyncio.current_task()
        if self._reconnect_task is not None and self._reconnect_task is not current:
            self._reconnect_task.cancel()
        self._reconnect_task = None
        self._cancel_outage_watch()

    async def _cancel_background_and_wait(self) -> None:
        task = self._reconnect_task
        self._cancel_background()
        if task is not None and not task.done():
            try:
                await task
            except (asyncio.CancelledError, Exception):
                pass
