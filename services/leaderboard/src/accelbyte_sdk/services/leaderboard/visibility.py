# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsGetHiddenUserResponse,
    ModelsGetUserVisibilityResponse,
    ModelsSetUserVisibilityRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminVisibilityResource:
    """Admin visibility endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_hidden_v2(
        self,
        *,
        leaderboard_code: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetHiddenUserResponse]:
        """Retrieves hidden users on a leaderboard

        Retrieves users with hidden entries on the specified leaderboard. Use `limit` and `offset` to paginate results.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:LEADERBOARD [READ]
        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        warnings.warn(
            "list_hidden_v2 is deprecated: use list_hidden() instead. This is API v2, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v2/admin/namespaces/{namespace}/leaderboards/{leaderboardCode}/users/hidden"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetHiddenUserResponse.from_dict)

    async def get_user_status_v2(
        self,
        *,
        leaderboard_code: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsGetUserVisibilityResponse]:
        """Retrieves a user's visibility status on a leaderboard

        Returns the user's current visibility status on the leaderboard. When visibility is false, the user's entry has the hidden attribute set to true.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:LEADERBOARD [READ]
        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        warnings.warn(
            "get_user_status_v2 is deprecated: use get_user_status() instead. This is API v2, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v2/admin/namespaces/{namespace}/leaderboards/{leaderboardCode}/users/{userId}/visibility"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetUserVisibilityResponse.from_dict)

    async def set_user_status_v2(
        self,
        *,
        leaderboard_code: str,
        user_id: str,
        body: ModelsSetUserVisibilityRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGetUserVisibilityResponse]:
        """Sets a user's visibility status on a specific leaderboard

        Sets the user's visibility status on the specified leaderboard. When set to false, the user's entry has the hidden attribute set to true.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:LEADERBOARD [UPDATE]
        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        warnings.warn(
            "set_user_status_v2 is deprecated: use set_user_status() instead. This is API v2, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/leaderboard/v2/admin/namespaces/{namespace}/leaderboards/{leaderboardCode}/users/{userId}/visibility"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetUserVisibilityResponse.from_dict)

    async def set_user_status_all_v2(
        self,
        *,
        user_id: str,
        body: ModelsSetUserVisibilityRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGetUserVisibilityResponse]:
        """Sets a user's visibility status across all leaderboards

        Sets the user's visibility status across all leaderboards. When set to false, the user's entries have the hidden attribute set to true.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:LEADERBOARD [UPDATE]
        Required client scope: social

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        warnings.warn(
            "set_user_status_all_v2 is deprecated: use set_user_status_all() instead. This is API v2, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/leaderboard/v2/admin/namespaces/{namespace}/users/{userId}/visibility"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetUserVisibilityResponse.from_dict)

    async def list_hidden(
        self,
        *,
        leaderboard_code: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetHiddenUserResponse]:
        """Retrieves hidden users on a leaderboard

        Retrieves users with hidden entries on the specified leaderboard. Use `limit` and `offset` to paginate results.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:LEADERBOARD [READ]
        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v3/admin/namespaces/{namespace}/leaderboards/{leaderboardCode}/users/hidden"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetHiddenUserResponse.from_dict)

    async def get_user_status(
        self,
        *,
        leaderboard_code: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsGetUserVisibilityResponse]:
        """Retrieves a user's visibility status on a leaderboard

        Returns the user's current visibility status on the leaderboard. When visibility is false, the user's entry has the hidden attribute set to true.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:LEADERBOARD [READ]
        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v3/admin/namespaces/{namespace}/leaderboards/{leaderboardCode}/users/{userId}/visibility"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetUserVisibilityResponse.from_dict)

    async def set_user_status(
        self,
        *,
        leaderboard_code: str,
        user_id: str,
        body: ModelsSetUserVisibilityRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGetUserVisibilityResponse]:
        """Sets a user's visibility status on a specific leaderboard

        Sets the user's visibility status on the specified leaderboard. When set to false, the user's entry has the hidden attribute set to true.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:LEADERBOARD [UPDATE]
        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/leaderboard/v3/admin/namespaces/{namespace}/leaderboards/{leaderboardCode}/users/{userId}/visibility"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetUserVisibilityResponse.from_dict)

    async def set_user_status_all(
        self,
        *,
        user_id: str,
        body: ModelsSetUserVisibilityRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGetUserVisibilityResponse]:
        """Sets a user's visibility status across all leaderboards

        Sets the user's visibility status across all leaderboards. When set to false, the user's entries have the hidden attribute set to true.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:LEADERBOARD [UPDATE]
        Required client scope: social

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/leaderboard/v3/admin/namespaces/{namespace}/users/{userId}/visibility"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetUserVisibilityResponse.from_dict)
