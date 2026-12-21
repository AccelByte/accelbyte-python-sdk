# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""Chat WebSocket service: events and message names follow the corrected chat schema."""

from __future__ import annotations
from collections.abc import Callable

import pytest

from accelbyte_sdk.core.interfaces.websocket_connection import WebSocketConnection
from accelbyte_sdk.core.logging.noop_debugger import NoOpDebugger
from accelbyte_sdk.core.types.enums import WSState
from accelbyte_sdk.core.types.result import Result
from accelbyte_sdk.core.types.sdk_options import SdkOptions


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
    def __init__(self, base_url: str) -> None:
        self._base_url = base_url

    def base_url(self) -> str:
        return self._base_url

    def service_url(self, name: str) -> str | None:
        return None

    def options(self) -> SdkOptions:
        return SdkOptions()


class FakeSdk:
    """The slice of AccelByteSDK the lobby service touches."""

    def __init__(self, token: str = "fake-token", base_url: str = "https://test.example.com") -> None:
        self.credentials = _FakeCredentials(token)
        self.config = _FakeConfig(base_url)
        self.debugger = NoOpDebugger()


import asyncio
import json

from accelbyte_sdk.services.chat import ChatWs, ChatWsService
from accelbyte_sdk.services.chat.chat_ws_message_types import ChatMsgTypes


@pytest.fixture
def conn() -> FakeWebSocketConnection:
    return FakeWebSocketConnection()


@pytest.fixture
def svc(conn) -> ChatWs:
    return ChatWs(FakeSdk(), connection=conn)


def _event(method: str, params: dict) -> str:
    return json.dumps({"jsonrpc": "2.0", "method": method, "params": params})


@pytest.mark.parametrize(
    "method,register,fields",
    [
        ("eventBanChat", "on_ban_chat_notif", {"userId": "u1", "ban": "CHAT_SERVICE_BAN", "enable": True}),
        ("eventUnbanChat", "on_unban_chat_notif", {"userId": "u1", "enable": False}),
        ("eventTopicBanChat", "on_topic_ban_chat_notif", {"userId": "u1", "topicId": "g.t1", "enable": True}),
        ("eventTopicUnbanChat", "on_topic_unban_chat_notif", {"userId": "u1", "topicId": "g.t1", "enable": False}),
        ("eventTopicUpdated", "on_topic_updated_notif", {"topicId": "g.t1", "name": "renamed"}),
    ],
)
async def test_new_chat_events_are_delivered(method, register, fields, conn, svc):
    await svc.connect()
    received = []

    async def handler(notif):
        received.append(notif)

    getattr(svc, register)(handler)
    conn.inject(_event(method, fields))
    await asyncio.sleep(0)
    assert len(received) == 1
    for key, value in fields.items():
        attr = "".join("_" + c.lower() if c.isupper() else c for c in key)
        assert getattr(received[0], attr) == value


def test_responses_echo_the_request_method():
    assert ChatMsgTypes.JOIN_TOPIC_RESPONSE == "actionJoinTopic"
    assert ChatMsgTypes.SEND_CHAT_RESPONSE == "sendChat"
    assert ChatMsgTypes.REFRESH_TOKEN_RESPONSE == "actionRefreshToken"


def test_the_disconnect_message_does_not_replace_the_transport_disconnect(svc):
    # disconnect() closes the socket (WsServiceBase); the chat "actionDisconnect" message is disconnect_request().
    assert ChatWsService.disconnect is not ChatWsService.disconnect_request
    assert "WsServiceBase" in ChatWsService.disconnect.__qualname__
    assert callable(svc.disconnect_request)
