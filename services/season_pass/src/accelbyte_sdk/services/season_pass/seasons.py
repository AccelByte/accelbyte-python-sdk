# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    FullSeasonInfo,
    ListSeasonInfoPagingSlicedResult,
    LocalizedSeasonInfo,
    SeasonCloneRequest,
    SeasonCreate,
    SeasonInfo,
    SeasonSummary,
    SeasonUpdate,
    UserPurchasable,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class SeasonsResource:
    """Public seasons endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_current(
        self,
        *,
        language: str | None = None,
        namespace: str | None = None,
    ) -> Result[LocalizedSeasonInfo]:
        """Retrieves the current published season

        Retrieves the current published season for the namespace, with fields localized to the requested language.

        Args:
            namespace: Game namespace
            language: BCP 47 language tag for localizing season content. Defaults to the season's default language.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/seasonpass/public/namespaces/{namespace}/seasons/current"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if language is not None:
            builder = builder.with_query_param("language", language)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, LocalizedSeasonInfo.from_dict)


class AdminSeasonsResource:
    """Admin seasons endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def export(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[bytes]:
        """Exports season service data

        Exports all season service data files in CSV format.

        Required permission: ADMIN:NAMESPACE:{namespace}:SEASONPASS [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespace/{namespace}/export"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def list(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        status: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ListSeasonInfoPagingSlicedResult]:
        """Lists seasons in the namespace

        Lists seasons in the namespace. Excludes publisher namespaces. Supports offset/limit pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:SEASONPASS [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            status: Filters seasons by status. Valid values: DRAFT, PUBLISHED, RETIRED.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/seasons"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if status is not None:
            for item in status:
                builder = builder.with_query_param("status", item)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ListSeasonInfoPagingSlicedResult.from_dict)

    async def create(
        self,
        *,
        body: SeasonCreate | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[SeasonInfo]:
        """Creates a season in the namespace

        Creates a season. Requires a non-publisher namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:SEASONPASS [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/seasons"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, SeasonInfo.from_dict)

    async def get_current(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[SeasonSummary]:
        """Retrieves the current published season summary

        Retrieves the current published season summary, including the previous season summary if one exists. Excludes publisher namespaces. Intended for internal service communication only.

        Required permission: ADMIN:NAMESPACE:{namespace}:SEASONPASS [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/seasons/current"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, SeasonSummary.from_dict)

    async def get(
        self,
        *,
        season_id: str,
        namespace: str | None = None,
    ) -> Result[SeasonInfo]:
        """Retrieves a season by ID

        Retrieves a season by ID. Excludes publisher namespaces.

        Required permission: ADMIN:NAMESPACE:{namespace}:SEASONPASS [READ]

        Args:
            namespace: Game namespace
            season_id: Unique identifier of the season to retrieve.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/seasons/{seasonId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("seasonId", season_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, SeasonInfo.from_dict)

    async def delete(
        self,
        *,
        season_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a season permanently

        Permanently deletes a season. Requires the season to be in DRAFT status.

        Required permission: ADMIN:NAMESPACE:{namespace}:SEASONPASS [DELETE]

        Args:
            namespace: Game namespace
            season_id: Unique identifier of the season to delete.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/seasons/{seasonId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("seasonId", season_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update(
        self,
        *,
        season_id: str,
        body: SeasonUpdate | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[SeasonInfo]:
        """Updates a season

        Updates a season. Requires the season to be in DRAFT status.

        Required permission: ADMIN:NAMESPACE:{namespace}:SEASONPASS [UPDATE]

        Args:
            namespace: Game namespace
            season_id: Unique identifier of the season to update.
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/seasons/{seasonId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("seasonId", season_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, SeasonInfo.from_dict)

    async def clone(
        self,
        *,
        season_id: str,
        body: SeasonCloneRequest | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[SeasonInfo]:
        """Clones a season

        Creates a copy of an existing season with a new time range.

        Required permission: ADMIN:NAMESPACE:{namespace}:SEASONPASS [CREATE]

        Args:
            namespace: Game namespace
            season_id: Unique identifier of the season to clone.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/seasons/{seasonId}/clone"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("seasonId", season_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, SeasonInfo.from_dict)

    async def get_full(
        self,
        *,
        season_id: str,
        namespace: str | None = None,
    ) -> Result[FullSeasonInfo]:
        """Retrieves the full content of a season

        Retrieves the full content of a season including passes, rewards, and tiers. Excludes publisher namespaces.

        Required permission: ADMIN:NAMESPACE:{namespace}:SEASONPASS [READ]

        Args:
            namespace: Game namespace
            season_id: Unique identifier of the season to retrieve.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/seasons/{seasonId}/full"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("seasonId", season_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FullSeasonInfo.from_dict)

    async def publish(
        self,
        *,
        season_id: str,
        namespace: str | None = None,
    ) -> Result[SeasonInfo]:
        """Publishes a season

        Publishes a draft season. Each namespace may have at most one published season at a time.

        Required permission: ADMIN:NAMESPACE:{namespace}:SEASONPASS [UPDATE]

        Args:
            namespace: Game namespace
            season_id: Unique identifier of the season to publish.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/seasons/{seasonId}/publish"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("seasonId", season_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, SeasonInfo.from_dict)

    async def retire(
        self,
        *,
        season_id: str,
        force: bool | None = None,
        namespace: str | None = None,
    ) -> Result[SeasonInfo]:
        """Retires a published season

        Retires a published season. Fails if the season end date has not passed, unless force is true.

        Required permission: ADMIN:NAMESPACE:{namespace}:SEASONPASS [UPDATE]

        Args:
            namespace: Game namespace
            season_id: Unique identifier of the season to retire.
            force: When true, retires the season even if it has not ended. Defaults to false.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/seasons/{seasonId}/retire"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("seasonId", season_id)
        )
        if force is not None:
            builder = builder.with_query_param("force", force)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, SeasonInfo.from_dict)

    async def unpublish(
        self,
        *,
        season_id: str,
        force: bool | None = None,
        namespace: str | None = None,
    ) -> Result[SeasonInfo]:
        """Unpublishes a season

        Unpublishes a published season. Fails if the season has already started, unless force is true.

        Required permission: ADMIN:NAMESPACE:{namespace}:SEASONPASS [UPDATE]

        Args:
            namespace: Game namespace
            season_id: Unique identifier of the season to unpublish.
            force: When true, unpublishes the season even if it has already started. Defaults to false.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/seasons/{seasonId}/unpublish"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("seasonId", season_id)
        )
        if force is not None:
            builder = builder.with_query_param("force", force)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, SeasonInfo.from_dict)

    async def check_purchaseable(
        self,
        *,
        user_id: str,
        body: UserPurchasable | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Checks if a pass or tier is purchasable

        Checks whether the specified pass or tier is purchasable for the user in the current season.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:SEASONPASS [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/users/{userId}/seasons/current/purchasable"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
