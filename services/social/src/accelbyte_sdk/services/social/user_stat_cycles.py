# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    UserStatCycleItemPagingSlicedResult,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class UserStatCyclesResource:
    """Public user-stat-cycles endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_my(
        self,
        *,
        cycle_id: str,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        stat_codes: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[UserStatCycleItemPagingSlicedResult]:
        """Lists the current user's stat cycle items for a cycle

        Lists stat cycle items for the current user in the specified cycle. Supports pagination, filtering by stat code, and sorting.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:STATITEM [READ]

        Args:
            cycle_id: The unique identifier of the stat cycle.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Sort order for results. Allowed values: `statCode`, `statCode:asc`, `statCode:desc`, `createdAt`, `createdAt:asc`, `createdAt:desc`, `updatedAt`, `updatedAt:asc`, `updatedAt:desc`. Sort fields combine with commas. Defaults to unsorted.
            stat_codes: Filters results to the specified stat codes.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/social/v1/public/namespaces/{namespace}/users/me/statCycles/{cycleId}/statCycleitems"
            )
            .with_bearer_token()
            .with_path_param("cycleId", cycle_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if stat_codes is not None:
            for item in stat_codes:
                builder = builder.with_query_param("statCodes", item)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, UserStatCycleItemPagingSlicedResult.from_dict)

    async def list(
        self,
        *,
        cycle_id: str,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        stat_codes: str | None = None,
        namespace: str | None = None,
    ) -> Result[UserStatCycleItemPagingSlicedResult]:
        """Lists a user's stat cycle items for a cycle

        Lists stat cycle items for the specified user in the specified cycle. Supports pagination, filtering by stat code, and sorting.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:STATITEM [READ]

        Args:
            cycle_id: The unique identifier of the stat cycle.
            namespace: Game namespace
            user_id: AccelByte user ID
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Sort order for results. Allowed values: `statCode`, `statCode:asc`, `statCode:desc`, `createdAt`, `createdAt:asc`, `createdAt:desc`, `updatedAt`, `updatedAt:asc`, `updatedAt:desc`. Sort fields combine with commas. Defaults to unsorted.
            stat_codes: Comma separated stat codes
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/social/v1/public/namespaces/{namespace}/users/{userId}/statCycles/{cycleId}/statCycleitems"
            )
            .with_bearer_token()
            .with_path_param("cycleId", cycle_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if stat_codes is not None:
            builder = builder.with_query_param("statCodes", stat_codes)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, UserStatCycleItemPagingSlicedResult.from_dict)


class AdminUserStatCyclesResource:
    """Admin user-stat-cycles endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        cycle_id: str,
        user_id: str,
        is_public: bool | None = None,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        stat_codes: str | None = None,
        namespace: str | None = None,
    ) -> Result[UserStatCycleItemPagingSlicedResult]:
        """Lists a user's stat cycle items for a stat cycle

        Lists a user's stat cycle items for the specified stat cycle, returning paginated results. Use `limit` and `offset` to navigate pages.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:STATITEM [READ]

        Args:
            cycle_id: The unique identifier of the stat cycle.
            namespace: Game namespace
            user_id: AccelByte user ID
            is_public: Filters results by visibility. When omitted, returns all stat items. Set to `false` to return only private stat items; set to `true` to return only public stat items.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Sort order for results. Allowed values: `statCode`, `statCode:asc`, `statCode:desc`, `createdAt`, `createdAt:asc`, `createdAt:desc`, `updatedAt`, `updatedAt:asc`, `updatedAt:desc`. Sort fields combine with commas. Defaults to unsorted.
            stat_codes: Comma separated stat codes
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/users/{userId}/statCycles/{cycleId}/statCycleitems"
            )
            .with_bearer_token()
            .with_path_param("cycleId", cycle_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if is_public is not None:
            builder = builder.with_query_param("isPublic", is_public)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if stat_codes is not None:
            builder = builder.with_query_param("statCodes", stat_codes)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, UserStatCycleItemPagingSlicedResult.from_dict)
