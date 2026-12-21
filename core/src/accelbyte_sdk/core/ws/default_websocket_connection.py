# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from __future__ import annotations
import asyncio
from collections.abc import Callable

import websockets
import websockets.exceptions

from accelbyte_sdk.core.http.log_redaction import LogRedactor
from accelbyte_sdk.core.interfaces.debugger import Debugger
from accelbyte_sdk.core.interfaces.websocket_connection import WebSocketConnection
from accelbyte_sdk.core.types.enums import LogLevel, WSState
from accelbyte_sdk.core.types.sdk_options import WebSocketOptions

_SENSITIVE_KEYS = {"token", "invitationtoken", "partycode"}


class DefaultWebSocketConnection(WebSocketConnection):
    """WebSocketConnection backed by the ``websockets`` library.

    Listeners are called synchronously from the receive loop. A listener that
    raises is reported to the error listeners and does not stop the loop.

    Payload logging follows the HTTP body switch (``log_bodies`` =
    ``logging.http_body`` / ``http_enable_body_logging``). Traffic is logged only at
    Trace. With the switch on, the payload is logged redacted; with it off, only the
    event and its size in bytes are logged.
    """

    def __init__(
        self,
        debugger: Debugger | None = None,
        options: WebSocketOptions | None = None,
        redactor: LogRedactor | None = None,
        log_bodies: bool = False,
    ) -> None:
        # ws_ping_interval_ms drives RFC 6455 ping frames (the transport heartbeat).
        # 0 disables them; without options the library default applies.
        self._ping_kwargs: dict[str, float | None] = {}
        if options is not None:
            interval = options.ping_interval / 1000 if options.ping_interval > 0 else None
            self._ping_kwargs = {
                "ping_interval": interval,
                # A missed pong must be noticed so the reconnect layer can react.
                "ping_timeout": max(10.0, interval * 2.5) if interval else None,
            }
        self._conn = None
        self._receive_task: asyncio.Task | None = None
        self._state = WSState.DISCONNECTED
        self._debugger = debugger
        self._redactor = redactor or LogRedactor()
        self._log_bodies = log_bodies
        self._connect_listeners: dict[str, Callable[[], None]] = {}
        self._message_listeners: dict[str, Callable[[str], None]] = {}
        self._error_listeners: dict[str, Callable[[Exception], None]] = {}
        self._close_listeners: dict[str, Callable[[int, str], None]] = {}

    def _trace(self, msg: str) -> None:
        if self._debugger is not None:
            self._debugger.trace(msg)

    def _tracing(self) -> bool:
        """True when traffic strings may be built (Trace level). Gate before redacting payloads."""
        if self._debugger is None:
            return False
        level = getattr(self._debugger, "level", None)
        return level is None or level() <= LogLevel.TRACE

    def _payload_text(self, payload: str | bytes) -> str:
        """Log text for a text payload. Redacted only when body logging is on; otherwise size only.

        The caller has already checked the Trace level.
        """
        if self._log_bodies:
            return self._redactor.payload(payload)
        size = len(payload.encode("utf-8", "surrogatepass")) if isinstance(payload, str) else len(payload)
        return f"<{size} bytes>"

    def _redact(self, raw: str) -> str:
        lines = []
        for line in raw.splitlines():
            key, sep, val = line.partition(":")
            if sep and key.strip().lower() in _SENSITIVE_KEYS:
                lines.append(f"{key}: ***")
            else:
                lines.append(line)
        return "\n".join(lines)

    def _notify(self, listeners: dict[str, Callable], *args) -> None:
        for fn in list(listeners.values()):
            try:
                fn(*args)
            except Exception as exc:
                self._notify_error(exc)

    def _notify_error(self, exc: Exception) -> None:
        for fn in list(self._error_listeners.values()):
            try:
                fn(exc)
            except Exception as inner:
                if self._debugger is not None:
                    self._debugger.error(f"websocket error listener raised: {inner!r}")

    async def connect(self, url: str, headers: dict[str, str]) -> None:
        if self._conn is not None:
            await self.close()
        if self._tracing():
            self._trace(f"[WS CONNECT] {self._redactor.url(url)}")
        self._state = WSState.CONNECTING
        try:
            self._conn = await websockets.connect(
                url, additional_headers=headers, **self._ping_kwargs
            )
        except Exception:
            self._state = WSState.DISCONNECTED
            raise
        self._state = WSState.CONNECTED
        self._receive_task = asyncio.create_task(self._receive_loop())
        self._notify(self._connect_listeners)

    async def close(self) -> None:
        if self._conn is None and self._receive_task is None:
            return
        # A server-initiated close has already notified the close listeners.
        was_open = self._state is WSState.CONNECTED
        self._trace("[WS CLOSE]")
        self._state = WSState.DISCONNECTING
        try:
            if self._receive_task:
                self._receive_task.cancel()
                try:
                    await self._receive_task
                except (asyncio.CancelledError, Exception):
                    pass
                self._receive_task = None
            conn, self._conn = self._conn, None
            if conn is not None:
                await conn.close()
        finally:
            self._state = WSState.DISCONNECTED
        if was_open:
            self._notify(self._close_listeners, 1000, "closed by client")

    async def send(self, text: str) -> None:
        await self._send(text, lambda: self._payload_text(text))

    async def send_binary(self, data: bytes) -> None:
        await self._send(data, lambda: f"<{len(data)} bytes>")

    async def _send(self, payload: str | bytes, traced: Callable[[], str]) -> None:
        if self._conn is None or self._state is not WSState.CONNECTED:
            raise RuntimeError("DefaultWebSocketConnection: not connected")
        if self._tracing():
            self._trace(f"[WS SEND]\n{traced()}")
        try:
            await self._conn.send(payload)
        except websockets.exceptions.ConnectionClosed:
            self._state = WSState.DISCONNECTED
            raise

    def state(self) -> WSState:
        return self._state

    def add_connect_listener(self, listener_id: str, fn: Callable[[], None]) -> None:
        self._connect_listeners[listener_id] = fn

    def remove_connect_listener(self, listener_id: str) -> None:
        self._connect_listeners.pop(listener_id, None)

    def add_message_listener(self, listener_id: str, fn: Callable[[str], None]) -> None:
        self._message_listeners[listener_id] = fn

    def remove_message_listener(self, listener_id: str) -> None:
        self._message_listeners.pop(listener_id, None)

    def add_error_listener(self, listener_id: str, fn: Callable[[Exception], None]) -> None:
        self._error_listeners[listener_id] = fn

    def remove_error_listener(self, listener_id: str) -> None:
        self._error_listeners.pop(listener_id, None)

    def add_close_listener(self, listener_id: str, fn: Callable[[int, str], None]) -> None:
        self._close_listeners[listener_id] = fn

    def remove_close_listener(self, listener_id: str) -> None:
        self._close_listeners.pop(listener_id, None)

    async def _receive_loop(self) -> None:
        try:
            async for raw in self._conn:
                if isinstance(raw, bytes):
                    raw = raw.decode("utf-8")
                if self._tracing():
                    self._trace(f"[WS RECV]\n{self._payload_text(raw)}")
                self._notify(self._message_listeners, raw)
        except asyncio.CancelledError:
            raise
        except websockets.exceptions.ConnectionClosed as exc:
            self._on_remote_close(exc.rcvd.code if exc.rcvd else 1006, exc.rcvd.reason if exc.rcvd else "")
            return
        except Exception as exc:
            self._notify_error(exc)
            try:
                if self._conn is not None:
                    await self._conn.close()
            except Exception:
                pass
            self._on_remote_close(1006, repr(exc))  # lets reconnect / gave_up run
            return
        # Iteration ends cleanly when the server closes with a normal code.
        rcvd = getattr(self._conn, "close_code", None)
        self._on_remote_close(rcvd or 1000, getattr(self._conn, "close_reason", "") or "")

    def _on_remote_close(self, code: int, reason: str) -> None:
        self._trace(f"[WS CLOSED] code={code} reason={reason}")
        self._state = WSState.DISCONNECTED
        self._notify(self._close_listeners, code, reason)
