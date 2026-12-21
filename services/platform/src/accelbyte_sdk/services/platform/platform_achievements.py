# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    SteamAchievementUpdateRequest,
    XblAchievementUpdateRequest,
    XblUserAchievements,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminPlatformAchievementsResource:
    """Admin platform-achievements endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_steam(
        self,
        *,
        user_id: str,
        body: SteamAchievementUpdateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Unlocks a Steam achievement for a user

        Unlocks a Steam achievement for the specified user.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ACHIEVEMENT[UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/achievement/steam"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_xbox(
        self,
        *,
        user_id: str,
        xbox_user_id: str,
        namespace: str | None = None,
    ) -> Result[XblUserAchievements]:
        """Retrieves Xbox Live achievements for a user

        Retrieves Xbox Live achievements for the specified user. For test use only.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ACHIEVEMENT[READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            xbox_user_id: Xbox Live user identifier.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/achievement/xbl"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        builder = builder.with_query_param("xboxUserId", xbox_user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, XblUserAchievements.from_dict)

    async def update_xbox(
        self,
        *,
        user_id: str,
        body: XblAchievementUpdateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates Xbox Live achievements for a user

        Updates Xbox Live achievements for the specified user.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ACHIEVEMENT[UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/achievement/xbl"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
