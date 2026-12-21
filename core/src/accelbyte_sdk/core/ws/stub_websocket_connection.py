# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from __future__ import annotations
from collections.abc import Callable

from accelbyte_sdk.core.interfaces.websocket_connection import WebSocketConnection
from accelbyte_sdk.core.types.enums import WSState


class StubWebSocketConnection(WebSocketConnection):
    """In-memory WebSocketConnection for tests (Swappable-Interfaces section 7).

    Records everything sent, lets a test inject inbound frames and simulate a
    server close, and can be told to fail the next connect attempts.
    """

    def __init__(self) -> None:
        self.sent: list[str | bytes] = []
        self.connect_count = 0
        self.last_connect_url = ""
        self.last_connect_headers: dict[str, str] = {}
        #: Number of upcoming connect() calls that raise ``connect_error``.
        self.fail_connects = 0
        self.connect_error: Exception = ConnectionRefusedError("stub connect failure")
        self._state = WSState.DISCONNECTED
        self._connect: dict[str, Callable[[], None]] = {}
        self._message: dict[str, Callable[[str], None]] = {}
        self._error: dict[str, Callable[[Exception], None]] = {}
        self._close: dict[str, Callable[[int, str], None]] = {}

    async def connect(self, url: str, headers: dict[str, str]) -> None:
        self.connect_count += 1
        self.last_connect_url = url
        self.last_connect_headers = dict(headers)
        if self.fail_connects > 0:
            self.fail_connects -= 1
            self._state = WSState.DISCONNECTED
            raise self.connect_error
        self._state = WSState.CONNECTED
        for fn in list(self._connect.values()):
            fn()

    async def send(self, text: str) -> None:
        self._require_connected()
        self.sent.append(text)

    async def send_binary(self, data: bytes) -> None:
        self._require_connected()
        self.sent.append(data)

    async def close(self) -> None:
        was_open = self._state is WSState.CONNECTED
        self._state = WSState.DISCONNECTED
        if was_open:
            for fn in list(self._close.values()):
                fn(1000, "closed by client")

    def state(self) -> WSState:
        return self._state

    def _require_connected(self) -> None:
        if self._state is not WSState.CONNECTED:
            raise RuntimeError("StubWebSocketConnection: not connected")

    # ── Test controls ────────────────────────────────────────────────────────

    def inject(self, raw: str) -> None:
        """Deliver an inbound text frame to the message listeners."""
        for fn in list(self._message.values()):
            fn(raw)

    def server_close(self, code: int = 1006, reason: str = "") -> None:
        """Simulate the server dropping the connection."""
        self._state = WSState.DISCONNECTED
        for fn in list(self._close.values()):
            fn(code, reason)

    def raise_error(self, exc: Exception) -> None:
        for fn in list(self._error.values()):
            fn(exc)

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
