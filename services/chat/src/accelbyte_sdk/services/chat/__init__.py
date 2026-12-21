# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

from functools import cached_property
from typing import TYPE_CHECKING

from .config import (
    AdminConfigResource,
    ConfigResource,
)
from .inbox import (
    AdminInboxResource,
)
from .moderation import (
    AdminModerationResource,
    ModerationResource,
)
from .profanity import (
    AdminProfanityResource,
)
from .service_messages import (
    ServiceMessagesResource,
)
from .topics import (
    AdminTopicsResource,
    TopicsResource,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class ChatAdmin:
    """Admin CHAT endpoints, reached through ``chat.admin``."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def config(self) -> AdminConfigResource:
        return AdminConfigResource(self._sdk)

    @cached_property
    def inbox(self) -> AdminInboxResource:
        return AdminInboxResource(self._sdk)

    @cached_property
    def moderation(self) -> AdminModerationResource:
        return AdminModerationResource(self._sdk)

    @cached_property
    def profanity(self) -> AdminProfanityResource:
        return AdminProfanityResource(self._sdk)

    @cached_property
    def topics(self) -> AdminTopicsResource:
        return AdminTopicsResource(self._sdk)


class Chat:
    """CHAT service. Create one with ``Chat(sdk)``.

    Public resources are attributes of this object; admin resources live
    under ``admin``.
    """

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def admin(self) -> ChatAdmin:
        return ChatAdmin(self._sdk)

    @cached_property
    def config(self) -> ConfigResource:
        return ConfigResource(self._sdk)

    @cached_property
    def moderation(self) -> ModerationResource:
        return ModerationResource(self._sdk)

    @cached_property
    def service_messages(self) -> ServiceMessagesResource:
        return ServiceMessagesResource(self._sdk)

    @cached_property
    def topics(self) -> TopicsResource:
        return TopicsResource(self._sdk)


__all__ = ["Chat", "ChatAdmin"]


# ── WebSocket ─────────────────────────────────────────────────────────────────

from .chat_ws_message_types import ChatMsgTypes  # noqa: E402
from .chat_ws_models import *  # noqa: E402, F401, F403
from .chat_ws_models import __all__ as _ws_model_names  # noqa: E402
from .chat_ws_service import IChatWsService, ChatWsService  # noqa: E402


class ChatWs(ChatWsService):
    """Chat WebSocket service. Create one with ``ChatWs(sdk)``.

    REST endpoints stay on ``Chat(sdk)``. Pass ``connection=`` to use a
    custom WebSocketConnection; the default is DefaultWebSocketConnection,
    which traces frames through ``sdk.debugger``. Call ``connect()`` before
    sending requests.
    """


__all__ += [
    "ChatWs",
    "IChatWsService",
    "ChatWsService",
    "ChatMsgTypes",
    *_ws_model_names,
]
