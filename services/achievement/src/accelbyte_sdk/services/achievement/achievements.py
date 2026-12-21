# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.file_part import FilePart
from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsAchievementOrderUpdateRequest,
    ModelsAchievementRequest,
    ModelsAchievementResponse,
    ModelsAchievementUpdateRequest,
    ModelsPaginatedAchievementResponse,
    ModelsPublicAchievementResponse,
    ModelsPublicAchievementsResponse,
    ServiceImportConfigResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AchievementsResource:
    """Public achievements endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        language: str,
        global_: bool | None = None,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        tags: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPublicAchievementsResponse]:
        """Lists achievements

        Lists achievements in the namespace. Supports offset-based pagination with the `limit` and `offset` query parameters.

        Required permission: NAMESPACE:{namespace}:ACHIEVEMENT [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
            global_: Filter by global achievement flag
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Sort field and direction. Default: `listOrder:asc`. Valid values: `listOrder`, `listOrder:asc`, `listOrder:desc`, `createdAt`, `createdAt:asc`, `createdAt:desc`, `updatedAt`, `updatedAt:asc`, `updatedAt:desc`.
            tags: Tags used to filter achievements.
            language: Language to use for localized achievement fields. Falls back to the default language when unavailable.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/achievement/v1/public/namespaces/{namespace}/achievements"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if global_ is not None:
            builder = builder.with_query_param("global", global_)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        builder = builder.with_query_param("language", language)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPublicAchievementsResponse.from_dict)

    async def get(
        self,
        *,
        achievement_code: str,
        language: str,
        namespace: str | None = None,
    ) -> Result[ModelsPublicAchievementResponse]:
        """Retrieves an achievement

        Retrieves an achievement from the namespace.

        Required permission: NAMESPACE:{namespace}:ACHIEVEMENT [READ]
        Required client scope: social

        Args:
            achievement_code: Achievement code to retrieve.
            namespace: Game namespace
            language: Language to use for localized achievement fields. Falls back to the default language when unavailable.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/achievement/v1/public/namespaces/{namespace}/achievements/{achievementCode}"
            )
            .with_bearer_token()
            .with_path_param("achievementCode", achievement_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("language", language)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPublicAchievementResponse.from_dict)


class AdminAchievementsResource:
    """Admin achievements endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        global_: bool | None = None,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        tags: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedAchievementResponse]:
        """Lists achievements

        Lists achievements in the namespace. Supports offset-based pagination with the `limit` and `offset` query parameters.

        Required permission: ADMIN:NAMESPACE:{namespace}:ACHIEVEMENT [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
            global_: Filter by global achievement flag
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Sort field and direction. Default: `listOrder:asc`. Valid values: `listOrder`, `listOrder:asc`, `listOrder:desc`, `createdAt`, `createdAt:asc`, `createdAt:desc`, `updatedAt`, `updatedAt:asc`, `updatedAt:desc`.
            tags: Tags used to filter achievements.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/achievement/v1/admin/namespaces/{namespace}/achievements"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if global_ is not None:
            builder = builder.with_query_param("global", global_)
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
        return parse(response.ok, ModelsPaginatedAchievementResponse.from_dict)

    async def create(
        self,
        *,
        body: ModelsAchievementRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsAchievementResponse]:
        """Creates a new achievement

        Creates an achievement in the namespace. The request defines the achievement code, localized name and description, progression settings, icons, and related metadata.

        Required permission: ADMIN:NAMESPACE:{namespace}:ACHIEVEMENT [CREATE]
        Required client scope: social

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/achievement/v1/admin/namespaces/{namespace}/achievements"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsAchievementResponse.from_dict)

    async def export(
        self,
        *,
        tags: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[bytes]:
        """Exports achievement configuration

        Exports achievement configuration for the namespace as a JSON file. The response includes a `content-disposition` header with the filename `achievement_<namespace>_config.json`.

        Required permission: ADMIN:NAMESPACE:{namespace}:ACHIEVEMENT [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
            tags: Tags used to filter exported achievements.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/achievement/v1/admin/namespaces/{namespace}/achievements/export"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def import_(
        self,
        *,
        file: FilePart | None = None,
        strategy: str | None = None,
        namespace: str | None = None,
    ) -> Result[ServiceImportConfigResponse]:
        """Imports achievement configuration

        Imports achievement configuration from a file and merges it with existing achievements in the namespace. Use `leaveOut` to keep existing achievements with matching keys, or `replace` to overwrite them with the imported configuration.

        Required permission: ADMIN:NAMESPACE:{namespace}:ACHIEVEMENT [UPDATE]
        Required client scope: social

        Args:
            namespace: Game namespace
            file: Achievement configuration file to import.
            strategy: Strategy for import
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/achievement/v1/admin/namespaces/{namespace}/achievements/import"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        form: dict[str, Any] = {}
        if strategy is not None:
            form["strategy"] = strategy
        builder = builder.with_form_data(form)
        if file is not None:
            builder = builder.with_multipart_file("file", file)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ServiceImportConfigResponse.from_dict)

    async def get(
        self,
        *,
        achievement_code: str,
        namespace: str | None = None,
    ) -> Result[ModelsAchievementResponse]:
        """Retrieves an achievement

        Retrieves an achievement from the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:ACHIEVEMENT [READ]
        Required client scope: social

        Args:
            achievement_code: Achievement code to retrieve.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/achievement/v1/admin/namespaces/{namespace}/achievements/{achievementCode}"
            )
            .with_bearer_token()
            .with_path_param("achievementCode", achievement_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsAchievementResponse.from_dict)

    async def update(
        self,
        *,
        achievement_code: str,
        body: ModelsAchievementUpdateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsAchievementResponse]:
        """Updates an achievement

        Updates an existing achievement in the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:ACHIEVEMENT [UPDATE]
        Required client scope: social

        Args:
            achievement_code: Achievement code to update.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/achievement/v1/admin/namespaces/{namespace}/achievements/{achievementCode}"
            )
            .with_bearer_token()
            .with_path_param("achievementCode", achievement_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsAchievementResponse.from_dict)

    async def delete(
        self,
        *,
        achievement_code: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes an achievement

        Deletes an achievement from the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:ACHIEVEMENT [DELETE]
        Required client scope: social

        Args:
            achievement_code: Achievement code to delete.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/achievement/v1/admin/namespaces/{namespace}/achievements/{achievementCode}"
            )
            .with_bearer_token()
            .with_path_param("achievementCode", achievement_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def reorder(
        self,
        *,
        achievement_code: str,
        body: ModelsAchievementOrderUpdateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates achievement list order

        Updates the list order for an achievement in the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:ACHIEVEMENT [UPDATE]
        Required client scope: social

        Args:
            achievement_code: Achievement code to update.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/achievement/v1/admin/namespaces/{namespace}/achievements/{achievementCode}"
            )
            .with_bearer_token()
            .with_path_param("achievementCode", achievement_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
