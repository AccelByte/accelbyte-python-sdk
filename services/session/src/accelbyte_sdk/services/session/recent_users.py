# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsRecentPlayerQueryResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class RecentUsersResource:
    """Public recent-users endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get(
        self,
        *,
        limit: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsRecentPlayerQueryResponse]:
        """Retrieves a list of the user's recent players

        Query user's recent player.

        Please set the environment variable 'RECENT_PLAYER_ENABLED' to 'TRUE' to enable this feature.

        Required permission: NAMESPACE:{namespace}:SESSION:PLAYER [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/recent-player"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsRecentPlayerQueryResponse.from_dict)

    async def get_team(
        self,
        *,
        limit: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsRecentPlayerQueryResponse]:
        """Retrieves a list of the user's recent players from the same team

        Query user's recent player who were on the same team.

        Please set the environment variable 'RECENT_TEAM_PLAYER_ENABLED' to 'TRUE' to enable this feature.

        Required permission: NAMESPACE:{namespace}:SESSION:PLAYER [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/recent-team-player"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsRecentPlayerQueryResponse.from_dict)


class AdminRecentUsersResource:
    """Admin recent-users endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get(
        self,
        *,
        limit: int | None = None,
        user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsRecentPlayerQueryResponse]:
        """Queries recent players for a given user

        Query recent player with given user id.

        If user id parameter is empty:
        1. Using User Token : The service reads the user ID from the token
        2. Using client token : the service returns an error

        Please set the environment variable RECENT_PLAYER_ENABLED to TRUE to use this feature.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:PLAYER:{userId} [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/recent-player"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if user_id is not None:
            builder = builder.with_query_param("userId", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsRecentPlayerQueryResponse.from_dict)

    async def get_team(
        self,
        *,
        limit: int | None = None,
        user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsRecentPlayerQueryResponse]:
        """Queries recent team players for a given user

        Query recent player who were on the same team with given user id.

        If user id parameter is empty:
        1. Using User Token : The service reads the user ID from the token
        2. Using client token : the service returns an error

        Please set the environment variable RECENT_TEAM_PLAYER_ENABLED to TRUE to use this feature.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:PLAYER:{userId} [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/recent-team-player"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if user_id is not None:
            builder = builder.with_query_param("userId", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsRecentPlayerQueryResponse.from_dict)
