# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from __future__ import annotations
from collections.abc import Callable

import pytest

from accelbyte_sdk.core.interfaces.websocket_connection import WebSocketConnection
from accelbyte_sdk.core.logging.noop_debugger import NoOpDebugger
from accelbyte_sdk.core.types.enums import WSState
from accelbyte_sdk.core.types.result import Result


class FakeWebSocketConnection(WebSocketConnection):
    """In-memory WebSocketConnection: records sends, lets tests inject frames."""

    def __init__(self) -> None:
        self.sent: list[str] = []
        self.last_connect_url = ""
        self.last_connect_headers: dict[str, str] = {}
        self._state = WSState.DISCONNECTED
        self._connect: dict[str, Callable[[], None]] = {}
        self._message: dict[str, Callable[[str], None]] = {}
        self._error: dict[str, Callable[[Exception], None]] = {}
        self._close: dict[str, Callable[[int, str], None]] = {}

    async def connect(self, url: str, headers: dict[str, str]) -> None:
        self.last_connect_url = url
        self.last_connect_headers = dict(headers)
        self._state = WSState.CONNECTED
        for fn in list(self._connect.values()):
            fn()

    async def send(self, text: str) -> None:
        self.sent.append(text)

    async def send_binary(self, data: bytes) -> None:
        self.sent.append(data.decode())

    async def close(self) -> None:
        self._state = WSState.DISCONNECTED

    def state(self) -> WSState:
        return self._state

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

    def inject(self, raw: str) -> None:
        for fn in list(self._message.values()):
            fn(raw)

    def server_close(self, code: int = 1006, reason: str = "") -> None:
        self._state = WSState.DISCONNECTED
        for fn in list(self._close.values()):
            fn(code, reason)


class _FakeCredentials:
    def __init__(self, token: str) -> None:
        self._token = token

    async def get_valid_token(self) -> Result[str]:
        return Result.success(self._token)


class _FakeConfig:
    def __init__(self, base_url: str, service_urls: dict[str, str] | None = None) -> None:
        self._base_url = base_url
        self._service_urls = service_urls or {}

    def base_url(self) -> str:
        return self._base_url

    def service_url(self, name: str) -> str | None:
        return self._service_urls.get(name)


class FakeSdk:
    """The slice of AccelByteSDK a WS service touches."""

    def __init__(
        self, token: str = "fake-token", base_url: str = "https://test.example.com",
        service_urls: dict[str, str] | None = None,
    ) -> None:
        self.credentials = _FakeCredentials(token)
        self.config = _FakeConfig(base_url, service_urls)
        self.debugger = NoOpDebugger()


@pytest.fixture
def conn() -> FakeWebSocketConnection:
    return FakeWebSocketConnection()


@pytest.fixture
def sdk() -> FakeSdk:
    return FakeSdk()
