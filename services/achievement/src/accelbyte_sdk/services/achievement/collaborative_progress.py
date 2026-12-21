# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsPaginatedContributorResponse,
    ModelsPaginatedGlobalAchievementResponse,
    ModelsPaginatedUserContributionResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class CollaborativeProgressResource:
    """Public collaborative-progress endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        achievement_codes: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        status: str | None = None,
        tags: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedGlobalAchievementResponse]:
        """Lists global achievements

        Lists global achievements in the namespace, including achievements that are in progress or unlocked. Supports offset-based pagination with the `limit` and `offset` query parameters.

        Required permission: NAMESPACE:{namespace}:ACHIEVEMENT [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
            achievement_codes: Comma-separated achievement codes to filter by.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Sort field and direction. Valid values: `achievedAt`, `achievedAt:asc`, `achievedAt:desc`, `createdAt`, `createdAt:asc`, `createdAt:desc`.
            status: Filter by achievement status. Valid values: `in_progress`, `unlocked`.
            tags: Tags used to filter global achievements.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/achievement/v1/public/namespaces/{namespace}/global/achievements"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if achievement_codes is not None:
            builder = builder.with_query_param("achievementCodes", achievement_codes)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if status is not None:
            builder = builder.with_query_param("status", status)
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedGlobalAchievementResponse.from_dict)

    async def list_contributors(
        self,
        *,
        achievement_code: str,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedContributorResponse]:
        """Lists global achievement contributors

        Lists contributors for a global achievement in the namespace. Supports offset-based pagination with the `limit` and `offset` query parameters.

        Required permission: NAMESPACE:{namespace}:ACHIEVEMENT [READ]
        Required client scope: social

        Args:
            achievement_code: Achievement code to list contributors for.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Sort field and direction. Default: `contributedValue:desc`. Valid values: `contributedValue`, `contributedValue:asc`, `contributedValue:desc`.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/achievement/v1/public/namespaces/{namespace}/global/achievements/{achievementCode}/contributors"
            )
            .with_bearer_token()
            .with_path_param("achievementCode", achievement_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedContributorResponse.from_dict)

    async def list_contributions(
        self,
        *,
        user_id: str,
        achievement_codes: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        tags: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedUserContributionResponse]:
        """Lists user global achievement contributions

        Lists global achievements that the user has contributed to in the namespace. Supports offset-based pagination with the `limit` and `offset` query parameters.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:ACHIEVEMENT [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            achievement_codes: Comma-separated achievement codes to filter by.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Sort field and direction. Default: `contributedValue:desc`. Valid values: `contributedValue`, `contributedValue:asc`, `contributedValue:desc`.
            tags: Tags used to filter contributed global achievements.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/achievement/v1/public/namespaces/{namespace}/users/{userId}/global/achievements"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if achievement_codes is not None:
            builder = builder.with_query_param("achievementCodes", achievement_codes)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedUserContributionResponse.from_dict)

    async def claim_reward(
        self,
        *,
        achievement_code: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Claims a global achievement reward

        Claims the reward for a global achievement. The user must unlock the achievement first and must be one of its contributors.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:ACHIEVEMENT [UPDATE]
        Required client scope: social

        Args:
            achievement_code: Achievement code to claim the reward for.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/achievement/v1/public/namespaces/{namespace}/users/{userId}/global/achievements/{achievementCode}/claim"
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


class AdminCollaborativeProgressResource:
    """Admin collaborative-progress endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        achievement_codes: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        status: str | None = None,
        tags: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedGlobalAchievementResponse]:
        """Lists global achievements

        Lists global achievements in the namespace, including achievements that are in progress or unlocked. Supports offset-based pagination with the `limit` and `offset` query parameters.

        Required permission: ADMIN:NAMESPACE:{namespace}:ACHIEVEMENT [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
            achievement_codes: Comma-separated achievement codes to filter by.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Sort field and direction. Valid values: `achievedAt`, `achievedAt:asc`, `achievedAt:desc`, `createdAt`, `createdAt:asc`, `createdAt:desc`.
            status: Filter by achievement status. Valid values: `in_progress`, `unlocked`.
            tags: Tags used to filter global achievements.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/achievement/v1/admin/namespaces/{namespace}/global/achievements"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if achievement_codes is not None:
            builder = builder.with_query_param("achievementCodes", achievement_codes)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if status is not None:
            builder = builder.with_query_param("status", status)
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedGlobalAchievementResponse.from_dict)

    async def list_contributors(
        self,
        *,
        achievement_code: str,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedContributorResponse]:
        """Lists global achievement contributors

        Lists contributors for a global achievement in the namespace. Supports offset-based pagination with the `limit` and `offset` query parameters.

        Required permission: ADMIN:NAMESPACE:{namespace}:ACHIEVEMENT [READ]
        Required client scope: social

        Args:
            achievement_code: Achievement code to list contributors for.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Sort field and direction. Default: `contributedValue:desc`. Valid values: `contributedValue`, `contributedValue:asc`, `contributedValue:desc`.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/achievement/v1/admin/namespaces/{namespace}/global/achievements/{achievementCode}/contributors"
            )
            .with_bearer_token()
            .with_path_param("achievementCode", achievement_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedContributorResponse.from_dict)

    async def reset(
        self,
        *,
        achievement_code: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Resets a global achievement

        [TEST FACILITY ONLY] Resets progress for the global achievement in the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:ACHIEVEMENT [DELETE]
        Required client scope: social

        Args:
            achievement_code: Achievement code to reset.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/achievement/v1/admin/namespaces/{namespace}/global/achievements/{achievementCode}/reset"
            )
            .with_bearer_token()
            .with_path_param("achievementCode", achievement_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_contributions(
        self,
        *,
        user_id: str,
        achievement_codes: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        tags: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedUserContributionResponse]:
        """Lists user global achievement contributions

        Lists global achievements that the user has contributed to in the namespace. Supports offset-based pagination with the `limit` and `offset` query parameters.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ACHIEVEMENT [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            achievement_codes: Comma-separated achievement codes to filter by.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Sort field and direction. Default: `contributedValue:desc`. Valid values: `contributedValue`, `contributedValue:asc`, `contributedValue:desc`.
            tags: Tags used to filter contributed global achievements.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/achievement/v1/admin/namespaces/{namespace}/users/{userId}/global/achievements"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if achievement_codes is not None:
            builder = builder.with_query_param("achievementCodes", achievement_codes)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedUserContributionResponse.from_dict)
