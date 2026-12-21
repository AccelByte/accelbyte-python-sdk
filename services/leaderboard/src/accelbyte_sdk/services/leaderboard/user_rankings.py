# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsBulkUserIDsRequest,
    ModelsBulkUserRankingResponse,
    ModelsGetAllUserLeaderboardsResp,
    ModelsGetAllUserLeaderboardsRespV1,
    ModelsUpdateUserPointAdminV1Request,
    ModelsUpdateUserPointAdminV1Response,
    ModelsUserRankingResponse,
    ModelsUserRankingResponseV1,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class UserRankingsResource:
    """Public user-rankings endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_v1(
        self,
        *,
        leaderboard_code: str,
        user_id: str,
        previous_version: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsUserRankingResponseV1]:
        """Retrieves a user's ranking in a leaderboard

        Returns the user's current rank, score, and position within the specified leaderboard.

        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
            user_id: AccelByte user ID
            previous_version: Version of leaderboard data to retrieve. When greater than 0, returns historical data that many versions back (for example, `1` returns the previous version). Currently supports up to 1 previous version. Defaults to `0` for the active leaderboard.
        """
        warnings.warn(
            "list_v1 is deprecated: use list() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v1/public/namespaces/{namespace}/leaderboards/{leaderboardCode}/users/{userId}"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if previous_version is not None:
            builder = builder.with_query_param("previousVersion", previous_version)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUserRankingResponseV1.from_dict)

    async def reset(
        self,
        *,
        leaderboard_code: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a user's ranking from a leaderboard

        Removes a user's ranking entry from the specified leaderboard. Returns 204 regardless of whether the user had an existing entry.

        Required permission: NAMESPACE:{namespace}:LEADERBOARD:USER:{userId} [DELETE]
        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/leaderboard/v1/public/namespaces/{namespace}/leaderboards/{leaderboardCode}/users/{userId}"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def bulk_get(
        self,
        *,
        leaderboard_code: str,
        body: ModelsBulkUserIDsRequest | dict[str, Any],
        previous_version: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsBulkUserRankingResponse]:
        """Retrieves rankings for a set of users in a leaderboard

        Bulk get users ranking in leaderboard, max allowed 20 userIDs at a time.

        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
            previous_version: Version of leaderboard data to retrieve. When greater than 0, returns historical data that many versions back (for example, `1` returns the previous version). Currently supports up to 1 previous version. Defaults to `0` for the active leaderboard.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/leaderboard/v3/public/namespaces/{namespace}/leaderboards/{leaderboardCode}/users/bulk"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        if previous_version is not None:
            builder = builder.with_query_param("previousVersion", previous_version)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsBulkUserRankingResponse.from_dict)

    async def list(
        self,
        *,
        leaderboard_code: str,
        user_id: str,
        previous_version: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsUserRankingResponse]:
        """Retrieves a user's ranking in a leaderboard

        Returns the user's current rank, score, and position within the specified leaderboard.

        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
            user_id: AccelByte user ID
            previous_version: Version of leaderboard data to retrieve. When greater than 0, returns historical data that many versions back (for example, `1` returns the previous version). Currently supports up to 1 previous version. Defaults to `0` for the active leaderboard.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v3/public/namespaces/{namespace}/leaderboards/{leaderboardCode}/users/{userId}"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if previous_version is not None:
            builder = builder.with_query_param("previousVersion", previous_version)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUserRankingResponse.from_dict)


class AdminUserRankingsResource:
    """Admin user-rankings endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_v1(
        self,
        *,
        leaderboard_code: str,
        user_id: str,
        previous_version: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsUserRankingResponseV1]:
        """Retrieves a user's ranking in a leaderboard

        Returns the user's current rank, score, and position within the specified leaderboard.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:LEADERBOARD [READ]
        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
            user_id: AccelByte user ID
            previous_version: Version of leaderboard data to retrieve. When greater than 0, returns historical data that many versions back (for example, `1` returns the previous version). Currently supports up to 1 previous version. Defaults to `0` for the active leaderboard.
        """
        warnings.warn(
            "list_v1 is deprecated: use list() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v1/admin/namespaces/{namespace}/leaderboards/{leaderboardCode}/users/{userId}"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if previous_version is not None:
            builder = builder.with_query_param("previousVersion", previous_version)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUserRankingResponseV1.from_dict)

    async def update_points(
        self,
        *,
        leaderboard_code: str,
        user_id: str,
        body: ModelsUpdateUserPointAdminV1Request | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsUpdateUserPointAdminV1Response]:
        """Updates a user's point total in a leaderboard

        Updates a user's point total in a leaderboard. Intended for test utility use only.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEADERBOARD [UPDATE]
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
                + "/leaderboard/v1/admin/namespaces/{namespace}/leaderboards/{leaderboardCode}/users/{userId}"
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
        return parse(response.ok, ModelsUpdateUserPointAdminV1Response.from_dict)

    async def reset_v1(
        self,
        *,
        leaderboard_code: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a user's ranking from a leaderboard

        Removes a user's ranking entry from the specified leaderboard. Returns 204 regardless of whether the user had an existing entry.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEADERBOARD:USER [DELETE]
        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        warnings.warn(
            "reset_v1 is deprecated: use reset() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/leaderboard/v1/admin/namespaces/{namespace}/leaderboards/{leaderboardCode}/users/{userId}"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def reset_all_v1(
        self,
        *,
        user_id: str,
        leaderboard_code: list[str],
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a user's rankings across all leaderboards

        Removes the specified user's ranking entries from all leaderboards in the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEADERBOARD:USER [DELETE]
        Required client scope: social

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
        """
        warnings.warn(
            "reset_all_v1 is deprecated: use reset_all() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/leaderboard/v1/admin/namespaces/{namespace}/users/{userId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        for item in leaderboard_code:
            builder = builder.with_query_param("leaderboardCode", item)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_all_v1(
        self,
        *,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        previous_version: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetAllUserLeaderboardsRespV1]:
        """Retrieves a user's rankings across leaderboards

        Retrieves a user's rankings across all leaderboards in the namespace. Use `limit` and `offset` to paginate results.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:LEADERBOARD [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            limit: Number of results to return
            offset: Number of results to skip for pagination
            previous_version: Version of leaderboard data to retrieve. When greater than 0, returns historical data that many versions back. Currently supports up to 1 previous version. Defaults to `0` for the active leaderboard.
        """
        warnings.warn(
            "list_all_v1 is deprecated: use list_all() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v1/admin/namespaces/{namespace}/users/{userId}/leaderboards"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if previous_version is not None:
            builder = builder.with_query_param("previousVersion", previous_version)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetAllUserLeaderboardsRespV1.from_dict)

    async def reset_cycle(
        self,
        *,
        cycle_id: str,
        leaderboard_code: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a user's ranking for a leaderboard cycle

        Removes a user's ranking entry from the specified leaderboard cycle. Returns 204 regardless of whether the user had an existing entry.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEADERBOARD:USER [DELETE]
        Required client scope: social

        Args:
            cycle_id: human readable unique code to identify cycles.
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/leaderboard/v3/admin/namespaces/{namespace}/leaderboards/{leaderboardCode}/cycles/{cycleId}/users/{userId}"
            )
            .with_bearer_token()
            .with_path_param("cycleId", cycle_id)
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list(
        self,
        *,
        leaderboard_code: str,
        user_id: str,
        previous_version: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsUserRankingResponse]:
        """Retrieves a user's ranking in a leaderboard

        Returns the user's current rank, score, and position within the specified leaderboard.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:LEADERBOARD [READ]
        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
            user_id: AccelByte user ID
            previous_version: Version of leaderboard data to retrieve. When greater than 0, returns historical data that many versions back (for example, `1` returns the previous version). Currently supports up to 1 previous version. Defaults to `0` for the active leaderboard.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v3/admin/namespaces/{namespace}/leaderboards/{leaderboardCode}/users/{userId}"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if previous_version is not None:
            builder = builder.with_query_param("previousVersion", previous_version)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUserRankingResponse.from_dict)

    async def reset(
        self,
        *,
        leaderboard_code: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a user's ranking from a leaderboard

        Removes a user's ranking entry from the specified leaderboard. Returns 204 regardless of whether the user had an existing entry.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEADERBOARD:USER [DELETE]
        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/leaderboard/v3/admin/namespaces/{namespace}/leaderboards/{leaderboardCode}/users/{userId}"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def reset_all(
        self,
        *,
        user_id: str,
        leaderboard_code: list[str],
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a user's rankings across all leaderboards

        Removes the specified user's ranking entries from all leaderboards in the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEADERBOARD:USER [DELETE]
        Required client scope: social

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/leaderboard/v3/admin/namespaces/{namespace}/users/{userId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        for item in leaderboard_code:
            builder = builder.with_query_param("leaderboardCode", item)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_all(
        self,
        *,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        previous_version: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetAllUserLeaderboardsResp]:
        """Retrieves a user's rankings across leaderboards

        Retrieves a user's rankings across all leaderboards in the namespace. Use `limit` and `offset` to paginate results.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:LEADERBOARD [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            limit: Number of results to return
            offset: Number of results to skip for pagination
            previous_version: Version of leaderboard data to retrieve. When greater than 0, returns historical data that many versions back (for example, `1` returns the previous version). Currently supports up to 1 previous version. Defaults to `0` for the active leaderboard.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v3/admin/namespaces/{namespace}/users/{userId}/leaderboards"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if previous_version is not None:
            builder = builder.with_query_param("previousVersion", previous_version)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetAllUserLeaderboardsResp.from_dict)
