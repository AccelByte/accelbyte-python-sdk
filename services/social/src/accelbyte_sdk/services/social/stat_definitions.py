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
    StatCreate,
    StatImportInfo,
    StatInfo,
    StatPagingSlicedResult,
    StatUpdate,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class StatDefinitionsResource:
    """Public stat-definitions endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def create(
        self,
        *,
        body: StatCreate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[StatInfo]:
        """Creates a stat

        Creates a stat template in the specified namespace. The lower bound defaults to 0 and the upper bound to the float ceiling. The `globalAggregationMethod` field has no effect when `setAsGlobal` is false.

        Required permission: NAMESPACE:{namespace}:STAT [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/social/v1/public/namespaces/{namespace}/stats"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StatInfo.from_dict)


class AdminStatDefinitionsResource:
    """Admin stat-definitions endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        cycle_ids: str | None = None,
        is_global: bool | None = None,
        is_public: bool | None = None,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[StatPagingSlicedResult]:
        """Lists stats

        Lists stats by pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:STAT [READ]

        Args:
            namespace: Game namespace
            cycle_ids: Comma separated cycleId
            is_global: Flag to filter global statcode
            is_public: Flag to filter public/private statcode
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/stats"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if cycle_ids is not None:
            builder = builder.with_query_param("cycleIds", cycle_ids)
        if is_global is not None:
            builder = builder.with_query_param("isGlobal", is_global)
        if is_public is not None:
            builder = builder.with_query_param("isPublic", is_public)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StatPagingSlicedResult.from_dict)

    async def create(
        self,
        *,
        body: StatCreate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[StatInfo]:
        """Creates a stat

        Creates a stat configuration. The lower bound defaults to 0 and the upper bound to the float64 ceiling. The `globalAggregationMethod` field has no effect when `setAsGlobal` is false.

        Required permission: ADMIN:NAMESPACE:{namespace}:STAT [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/stats"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StatInfo.from_dict)

    async def export(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[bytes]:
        """Exports all stat configurations

        Exports all stat configurations for the namespace to a file. The operation supports only JSON format.

        Required permission: ADMIN:NAMESPACE:{namespace}:STAT [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/stats/export"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def import_(
        self,
        *,
        replace_existing: bool | None = None,
        file: FilePart | None = None,
        namespace: str | None = None,
    ) -> Result[StatImportInfo]:
        """Imports stat configurations

        Imports stat configurations for the namespace from a file. The operation supports only JSON format.

        Required permission: ADMIN:NAMESPACE:{namespace}:STAT [CREATE]

        Args:
            namespace: Game namespace
            replace_existing: Whether to replace existing stats with the same code. Defaults to false.
            file: JSON file containing stat configurations to import.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/stats/import"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if replace_existing is not None:
            builder = builder.with_query_param("replaceExisting", replace_existing)
        if file is not None:
            builder = builder.with_multipart_file("file", file)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StatImportInfo.from_dict)

    async def search(
        self,
        *,
        keyword: str,
        is_global: bool | None = None,
        is_public: bool | None = None,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[StatPagingSlicedResult]:
        """Searches stats by keyword

        Searches stats by keyword, returning paginated results. Use `limit` and `offset` to navigate pages.

        Required permission: ADMIN:NAMESPACE:{namespace}:STAT [READ]

        Args:
            namespace: Game namespace
            is_global: Flag to filter global statcode
            is_public: Flag to filter public/private statecode
            limit: Number of results to return
            offset: Number of results to skip for pagination
            keyword: The keyword to search for in stat codes and names.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/stats/search"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if is_global is not None:
            builder = builder.with_query_param("isGlobal", is_global)
        if is_public is not None:
            builder = builder.with_query_param("isPublic", is_public)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        builder = builder.with_query_param("keyword", keyword)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StatPagingSlicedResult.from_dict)

    async def get(
        self,
        *,
        stat_code: str,
        namespace: str | None = None,
    ) -> Result[StatInfo]:
        """Retrieves a stat by stat code

        Retrieves a stat configuration by its stat code.

        Required permission: ADMIN:NAMESPACE:{namespace}:STAT [READ]

        Args:
            namespace: Game namespace
            stat_code: The unique code identifying the stat.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/stats/{statCode}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("statCode", stat_code)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StatInfo.from_dict)

    async def delete(
        self,
        *,
        stat_code: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes stat

        Deletes the stat configuration.

        Required permission: ADMIN:NAMESPACE:{namespace}:STAT [DELETE]

        Args:
            namespace: Game namespace
            stat_code: The stat code of the stat to delete.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/stats/{statCode}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("statCode", stat_code)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update(
        self,
        *,
        stat_code: str,
        body: StatUpdate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[StatInfo]:
        """Updates a stat

        Updates a stat configuration. Updating a TIED stat affects existing user data; changes take effect in the next evaluation. The `globalAggregationMethod` field has no effect when the stat is not set as global.

        Required permission: ADMIN:NAMESPACE:{namespace}:STAT [UPDATE]

        Args:
            namespace: Game namespace
            stat_code: The stat code of the stat to update.
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/stats/{statCode}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("statCode", stat_code)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StatInfo.from_dict)

    async def delete_tied(
        self,
        *,
        stat_code: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes tied stat

        Deletes stat template.

        Required permission: ADMIN:NAMESPACE:{namespace}:STAT [DELETE]

        Args:
            namespace: Game namespace
            stat_code: The stat code of the tied stat to delete.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/stats/{statCode}/tied"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("statCode", stat_code)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
