# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

from functools import cached_property
from typing import TYPE_CHECKING

from .blocks import (
    BlocksResource,
)
from .config import (
    AdminConfigResource,
)
from .friends import (
    AdminFriendsResource,
    FriendsResource,
)
from .notifications import (
    AdminNotificationsResource,
    NotificationsResource,
)
from .presence import (
    PresenceResource,
)
from .service_messages import (
    ServiceMessagesResource,
)
from .users import (
    AdminUsersResource,
    UsersResource,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class LobbyAdmin:
    """Admin LOBBY endpoints, reached through ``lobby.admin``."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def config(self) -> AdminConfigResource:
        return AdminConfigResource(self._sdk)

    @cached_property
    def friends(self) -> AdminFriendsResource:
        return AdminFriendsResource(self._sdk)

    @cached_property
    def notifications(self) -> AdminNotificationsResource:
        return AdminNotificationsResource(self._sdk)

    @cached_property
    def users(self) -> AdminUsersResource:
        return AdminUsersResource(self._sdk)


class Lobby:
    """LOBBY service. Create one with ``Lobby(sdk)``.

    Public resources are attributes of this object; admin resources live
    under ``admin``.
    """

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def admin(self) -> LobbyAdmin:
        return LobbyAdmin(self._sdk)

    @cached_property
    def blocks(self) -> BlocksResource:
        return BlocksResource(self._sdk)

    @cached_property
    def friends(self) -> FriendsResource:
        return FriendsResource(self._sdk)

    @cached_property
    def notifications(self) -> NotificationsResource:
        return NotificationsResource(self._sdk)

    @cached_property
    def presence(self) -> PresenceResource:
        return PresenceResource(self._sdk)

    @cached_property
    def service_messages(self) -> ServiceMessagesResource:
        return ServiceMessagesResource(self._sdk)

    @cached_property
    def users(self) -> UsersResource:
        return UsersResource(self._sdk)


__all__ = ["Lobby", "LobbyAdmin"]


# ── WebSocket ─────────────────────────────────────────────────────────────────

from .lobby_ws_message_types import LobbyMsgTypes  # noqa: E402
from .lobby_ws_models import *  # noqa: E402, F401, F403
from .lobby_ws_models import __all__ as _ws_model_names  # noqa: E402
from .lobby_ws_service import ILobbyWsService, LobbyWsService  # noqa: E402


class LobbyWs(LobbyWsService):
    """Lobby WebSocket service. Create one with ``LobbyWs(sdk)``.

    REST endpoints stay on ``Lobby(sdk)``. Pass ``connection=`` to use a
    custom WebSocketConnection; the default is DefaultWebSocketConnection,
    which traces frames through ``sdk.debugger``. Call ``connect()`` before
    sending requests.
    """


__all__ += [
    "LobbyWs",
    "ILobbyWsService",
    "LobbyWsService",
    "LobbyMsgTypes",
    *_ws_model_names,
]
