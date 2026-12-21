# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

from functools import cached_property
from typing import TYPE_CHECKING

from .alerts import (
    AdminAlertsResource,
)
from .config import (
    AdminConfigResource,
)
from .game_sessions import (
    AdminGameSessionsResource,
    GameSessionsResource,
)
from .parties import (
    AdminPartiesResource,
    PartiesResource,
)
from .platform_credentials import (
    AdminPlatformCredentialsResource,
)
from .recent_users import (
    AdminRecentUsersResource,
    RecentUsersResource,
)
from .storage import (
    AdminStorageResource,
    StorageResource,
)
from .templates import (
    AdminTemplatesResource,
)
from .users import (
    AdminUsersResource,
    UsersResource,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class SessionAdmin:
    """Admin SESSION endpoints, reached through ``session.admin``."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def alerts(self) -> AdminAlertsResource:
        return AdminAlertsResource(self._sdk)

    @cached_property
    def config(self) -> AdminConfigResource:
        return AdminConfigResource(self._sdk)

    @cached_property
    def game_sessions(self) -> AdminGameSessionsResource:
        return AdminGameSessionsResource(self._sdk)

    @cached_property
    def parties(self) -> AdminPartiesResource:
        return AdminPartiesResource(self._sdk)

    @cached_property
    def platform_credentials(self) -> AdminPlatformCredentialsResource:
        return AdminPlatformCredentialsResource(self._sdk)

    @cached_property
    def recent_users(self) -> AdminRecentUsersResource:
        return AdminRecentUsersResource(self._sdk)

    @cached_property
    def storage(self) -> AdminStorageResource:
        return AdminStorageResource(self._sdk)

    @cached_property
    def templates(self) -> AdminTemplatesResource:
        return AdminTemplatesResource(self._sdk)

    @cached_property
    def users(self) -> AdminUsersResource:
        return AdminUsersResource(self._sdk)


class Session:
    """SESSION service. Create one with ``Session(sdk)``.

    Public resources are attributes of this object; admin resources live
    under ``admin``.
    """

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def admin(self) -> SessionAdmin:
        return SessionAdmin(self._sdk)

    @cached_property
    def game_sessions(self) -> GameSessionsResource:
        return GameSessionsResource(self._sdk)

    @cached_property
    def parties(self) -> PartiesResource:
        return PartiesResource(self._sdk)

    @cached_property
    def recent_users(self) -> RecentUsersResource:
        return RecentUsersResource(self._sdk)

    @cached_property
    def storage(self) -> StorageResource:
        return StorageResource(self._sdk)

    @cached_property
    def users(self) -> UsersResource:
        return UsersResource(self._sdk)


__all__ = ["Session", "SessionAdmin"]
