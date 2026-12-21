# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    Tier,
    TierCreate,
    TierInput,
    TierPagingSlicedResult,
    TierReorder,
    UserSeasonSummary,
    UserTierGrant,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminTiersResource:
    """Admin tiers endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        season_id: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[TierPagingSlicedResult]:
        """Lists all tiers for a season

        Lists tiers for a season. Supports offset/limit pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:SEASONPASS [READ]

        Args:
            namespace: Game namespace
            season_id: Unique identifier of the season.
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/seasons/{seasonId}/tiers"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("seasonId", season_id)
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TierPagingSlicedResult.from_dict)

    async def create(
        self,
        *,
        season_id: str,
        body: TierCreate | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[list[Tier]]:
        """Creates tiers for a season

        Creates one or more tiers for a draft season.

        Required permission: ADMIN:NAMESPACE:{namespace}:SEASONPASS [CREATE]

        Args:
            namespace: Game namespace
            season_id: Unique identifier of the season.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/seasons/{seasonId}/tiers"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("seasonId", season_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [Tier.from_dict(x) for x in d])

    async def update(
        self,
        *,
        id_: str,
        season_id: str,
        body: TierInput | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[Tier]:
        """Updates a tier

        Updates a tier. Requires the season to be in DRAFT status.

        Required permission: ADMIN:NAMESPACE:{namespace}:SEASONPASS [UPDATE]

        Args:
            id_: Unique identifier of the tier to update.
            namespace: Game namespace
            season_id: Unique identifier of the season.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/seasons/{seasonId}/tiers/{id}"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("seasonId", season_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, Tier.from_dict)

    async def delete(
        self,
        *,
        id_: str,
        season_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a tier permanently

        Permanently deletes a tier. Requires the season to be in DRAFT status.

        Required permission: ADMIN:NAMESPACE:{namespace}:SEASONPASS [DELETE]

        Args:
            id_: Unique identifier of the tier to delete.
            namespace: Game namespace
            season_id: Unique identifier of the season.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/seasons/{seasonId}/tiers/{id}"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("seasonId", season_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def reorder(
        self,
        *,
        id_: str,
        season_id: str,
        body: TierReorder | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[Tier]:
        """Moves a tier to a new position

        Reorders a tier within a draft season.

        Required permission: ADMIN:NAMESPACE:{namespace}:SEASONPASS [UPDATE]

        Args:
            id_: Unique identifier of the tier to reorder.
            namespace: Game namespace
            season_id: Unique identifier of the season.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/seasons/{seasonId}/tiers/{id}/reorder"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("seasonId", season_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, Tier.from_dict)

    async def grant(
        self,
        *,
        user_id: str,
        body: UserTierGrant | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[UserSeasonSummary]:
        """Grants a tier to a user

        Grants a tier to a user in the current season. Auto-enrolls the user if no active user season exists but a published season is active.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:SEASONPASS [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/users/{userId}/seasons/current/tiers"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, UserSeasonSummary.from_dict)
