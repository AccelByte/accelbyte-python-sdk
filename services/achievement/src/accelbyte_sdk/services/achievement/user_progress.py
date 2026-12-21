# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsBatchQueryUserAchievementRequest,
    ModelsBulkUnlockAchievementRequest,
    ModelsBulkUnlockAchievementResponse,
    ModelsPaginatedUserAchievementResponse,
    ModelsUserAchievementResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class UserProgressResource:
    """Public user-progress endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        prefer_unlocked: bool | None = None,
        sort_by: str | None = None,
        tags: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedUserAchievementResponse]:
        """Lists user achievements

        Lists achievements for the user in the namespace, including achievements that are in progress or unlocked. Supports offset-based pagination with the `limit` and `offset` query parameters.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:ACHIEVEMENT [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            limit: Number of results to return
            offset: Number of results to skip for pagination
            prefer_unlocked: Prefer to query achieved
            sort_by: Sort field and direction. Valid values: `achievedAt`, `achievedAt:asc`, `achievedAt:desc`, `createdAt`, `createdAt:asc`, `createdAt:desc`.
            tags: Tags used to filter user achievements.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/achievement/v1/public/namespaces/{namespace}/users/{userId}/achievements"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if prefer_unlocked is not None:
            builder = builder.with_query_param("preferUnlocked", prefer_unlocked)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedUserAchievementResponse.from_dict)

    async def bulk_unlock(
        self,
        *,
        user_id: str,
        body: ModelsBulkUnlockAchievementRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[list[ModelsBulkUnlockAchievementResponse]]:
        """Unlocks achievements in bulk

        Unlocks achievements for the user in the namespace in a single request.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:ACHIEVEMENT [UPDATE]
        Required client scope: social

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/achievement/v1/public/namespaces/{namespace}/users/{userId}/achievements/bulkUnlock"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ModelsBulkUnlockAchievementResponse.from_dict(x) for x in d],
        )

    async def unlock(
        self,
        *,
        achievement_code: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Unlocks an achievement

        Unlocks the achievement for the user in the namespace.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:ACHIEVEMENT [UPDATE]
        Required client scope: social

        Args:
            achievement_code: Achievement code to unlock.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/achievement/v1/public/namespaces/{namespace}/users/{userId}/achievements/{achievementCode}/unlock"
            )
            .with_bearer_token()
            .with_path_param("achievementCode", achievement_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)


class AdminUserProgressResource:
    """Admin user-progress endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        prefer_unlocked: bool | None = None,
        sort_by: str | None = None,
        tags: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedUserAchievementResponse]:
        """Lists user achievements

        Lists achievements for the user in the namespace, including achievements that are in progress or unlocked. Supports offset-based pagination with the `limit` and `offset` query parameters.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ACHIEVEMENT [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            limit: Number of results to return
            offset: Number of results to skip for pagination
            prefer_unlocked: Prefer to query achieved
            sort_by: Sort field and direction. Valid values: `achievedAt`, `achievedAt:asc`, `achievedAt:desc`, `createdAt`, `createdAt:asc`, `createdAt:desc`.
            tags: Tags used to filter user achievements.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/achievement/v1/admin/namespaces/{namespace}/users/{userId}/achievements"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if prefer_unlocked is not None:
            builder = builder.with_query_param("preferUnlocked", prefer_unlocked)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedUserAchievementResponse.from_dict)

    async def batch_query(
        self,
        *,
        user_id: str,
        body: ModelsBatchQueryUserAchievementRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[list[ModelsUserAchievementResponse]]:
        """Batch Query user achievements

        &lt;p&gt;Required permission
                                &lt;code&gt;ADMIN:NAMESPACE:{namespace}:USER:{userId}:ACHIEVEMENT [READ]&lt;/code&gt; and scope &lt;code&gt;social&lt;/code&gt;&lt;/p&gt;
                                &lt;p&gt;Note:&lt;/p&gt;
                                &lt;p&gt; User Achievement status value mean: &lt;code&gt;status = 1 (in progress)&lt;/code&gt; and &lt;code&gt;status = 2 (unlocked)&lt;/code&gt;&lt;/p&gt;
                                &lt;p&gt; &lt;code&gt;achievedAt&lt;/code&gt; value will return default value: &lt;code&gt;0001-01-01T00:00:00Z&lt;/code&gt; for user achievement that locked or in progress&lt;/p&gt;

        Required client scope: social

        Args:
            namespace: Game namespace
            user_id: user id
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/achievement/v1/admin/namespaces/{namespace}/users/{userId}/achievements/batchQuery"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ModelsUserAchievementResponse.from_dict(x) for x in d],
        )

    async def bulk_unlock(
        self,
        *,
        user_id: str,
        body: ModelsBulkUnlockAchievementRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[list[ModelsBulkUnlockAchievementResponse]]:
        """Unlocks achievements in bulk

        Unlocks achievements for the user in the namespace in a single request.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ACHIEVEMENT [UPDATE]
        Required client scope: social

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/achievement/v1/admin/namespaces/{namespace}/users/{userId}/achievements/bulkUnlock"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ModelsBulkUnlockAchievementResponse.from_dict(x) for x in d],
        )

    async def reset(
        self,
        *,
        achievement_code: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Resets an achievement

        [TEST FACILITY ONLY] Resets the user's progress for the achievement in the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ACHIEVEMENT [DELETE]
        Required client scope: social

        Args:
            achievement_code: Achievement code to reset.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/achievement/v1/admin/namespaces/{namespace}/users/{userId}/achievements/{achievementCode}/reset"
            )
            .with_bearer_token()
            .with_path_param("achievementCode", achievement_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def unlock(
        self,
        *,
        achievement_code: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Unlocks an achievement

        Unlocks the achievement for the user in the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ACHIEVEMENT [UPDATE]
        Required client scope: social

        Args:
            achievement_code: Achievement code to unlock.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/achievement/v1/admin/namespaces/{namespace}/users/{userId}/achievements/{achievementCode}/unlock"
            )
            .with_bearer_token()
            .with_path_param("achievementCode", achievement_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
