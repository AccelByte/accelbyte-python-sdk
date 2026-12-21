# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    CatalogChangePagingResult,
    CatalogChangeStatistics,
    StoreInfo,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminCatalogChangesResource:
    """Admin catalog-changes endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        store_id: str,
        action: str | None = None,
        item_sku: str | None = None,
        item_type: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        selected: bool | None = None,
        sort_by: list[str] | None = None,
        status: str | None = None,
        type_: str | None = None,
        updated_at_end: str | None = None,
        updated_at_start: str | None = None,
        with_total: bool | None = None,
        namespace: str | None = None,
    ) -> Result[CatalogChangePagingResult]:
        """Queries catalog changes

        Queries catalog changes by criteria with pagination support.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [READ]

        Args:
            namespace: Game namespace
            store_id: Store identifier to query.
            action: Action type filter.
            item_sku: Item SKU filter.
            item_type: Item type filter.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            selected: When true, returns only selected changes.
            sort_by: Default is updatedAt:desc, allow values: [createdAt, createdAt:asc, createdAt:desc, updatedAt, updatedAt:asc, updatedAt:desc],and support sort group, eg: sortBy=title:asc,createdAt:desc. Make sure to always use more than one sort if the first sort is not an unique valuefor example, if you wish to sort by title, make sure to include other sort such as sku or createdAt after the first sort, eg: title:asc,updatedAt:desc
            status: Change status filter. Defaults to UNPUBLISHED.
            type_: Change type filter.
            updated_at_end: Updated at end , using ISO 8601 format e.g. yyyy-MM-dd'T'HH:mm:ssZZ
            updated_at_start: Updated at start , using ISO 8601 format e.g. yyyy-MM-dd'T'HH:mm:ssZZ
            with_total: When true, includes the total count of catalog changes in the response.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/stores/{storeId}/catalogChanges/byCriteria"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("storeId", store_id)
        )
        if action is not None:
            builder = builder.with_query_param("action", action)
        if item_sku is not None:
            builder = builder.with_query_param("itemSku", item_sku)
        if item_type is not None:
            builder = builder.with_query_param("itemType", item_type)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if selected is not None:
            builder = builder.with_query_param("selected", selected)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if status is not None:
            builder = builder.with_query_param("status", status)
        if type_ is not None:
            builder = builder.with_query_param("type", type_)
        if updated_at_end is not None:
            builder = builder.with_query_param("updatedAtEnd", updated_at_end)
        if updated_at_start is not None:
            builder = builder.with_query_param("updatedAtStart", updated_at_start)
        if with_total is not None:
            builder = builder.with_query_param("withTotal", with_total)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, CatalogChangePagingResult.from_dict)

    async def publish_all(
        self,
        *,
        store_id: str,
        namespace: str | None = None,
    ) -> Result[StoreInfo]:
        """Publishes all unpublished changes

        Publishes all unpublished catalog changes for the specified store.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [CREATE]

        Args:
            namespace: Game namespace
            store_id: Store identifier whose changes to publish.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/stores/{storeId}/catalogChanges/publishAll"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("storeId", store_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StoreInfo.from_dict)

    async def publish_selected(
        self,
        *,
        store_id: str,
        namespace: str | None = None,
    ) -> Result[StoreInfo]:
        """Publishes selected unpublished changes

        Publishes only the selected unpublished catalog changes.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [CREATE]

        Args:
            namespace: Game namespace
            store_id: Store identifier whose selected changes to publish.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/stores/{storeId}/catalogChanges/publishSelected"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("storeId", store_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StoreInfo.from_dict)

    async def select_all(
        self,
        *,
        store_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Selects all catalog changes

        Select all changes.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [UPDATE]

        Args:
            namespace: Game namespace
            store_id: Store identifier whose changes to select.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/stores/{storeId}/catalogChanges/selectAll"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("storeId", store_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def select_all_by_criteria(
        self,
        *,
        store_id: str,
        action: str | None = None,
        item_sku: str | None = None,
        item_type: str | None = None,
        selected: bool | None = None,
        type_: str | None = None,
        updated_at_end: str | None = None,
        updated_at_start: str | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Selects all catalog changes matching criteria

        Select all changes by criteria

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [UPDATE]

        Args:
            namespace: Game namespace
            store_id: Store identifier whose changes to select.
            action: Action type filter.
            item_sku: Item SKU filter.
            item_type: Item type filter.
            selected: When true, returns only selected changes.
            type_: Change type filter.
            updated_at_end: Updated at end , using ISO 8601 format e.g. yyyy-MM-dd'T'HH:mm:ssZZ
            updated_at_start: Updated at start , using ISO 8601 format e.g. yyyy-MM-dd'T'HH:mm:ssZZ
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/stores/{storeId}/catalogChanges/selectAllByCriteria"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("storeId", store_id)
        )
        if action is not None:
            builder = builder.with_query_param("action", action)
        if item_sku is not None:
            builder = builder.with_query_param("itemSku", item_sku)
        if item_type is not None:
            builder = builder.with_query_param("itemType", item_type)
        if selected is not None:
            builder = builder.with_query_param("selected", selected)
        if type_ is not None:
            builder = builder.with_query_param("type", type_)
        if updated_at_end is not None:
            builder = builder.with_query_param("updatedAtEnd", updated_at_end)
        if updated_at_start is not None:
            builder = builder.with_query_param("updatedAtStart", updated_at_start)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_statistics(
        self,
        *,
        store_id: str,
        action: str | None = None,
        item_sku: str | None = None,
        item_type: str | None = None,
        type_: str | None = None,
        updated_at_end: str | None = None,
        updated_at_start: str | None = None,
        namespace: str | None = None,
    ) -> Result[CatalogChangeStatistics]:
        """Retrieves catalog changes statistics

        Retrieves statistics for catalog changes matching the specified criteria.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [READ]

        Args:
            namespace: Game namespace
            store_id: Store identifier to query statistics for.
            action: Action type filter.
            item_sku: Item SKU filter.
            item_type: Item type filter.
            type_: Change type filter.
            updated_at_end: Updated at end , using ISO 8601 format e.g. yyyy-MM-dd'T'HH:mm:ssZZ
            updated_at_start: Updated at start , using ISO 8601 format e.g. yyyy-MM-dd'T'HH:mm:ssZZ
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/stores/{storeId}/catalogChanges/statistics"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("storeId", store_id)
        )
        if action is not None:
            builder = builder.with_query_param("action", action)
        if item_sku is not None:
            builder = builder.with_query_param("itemSku", item_sku)
        if item_type is not None:
            builder = builder.with_query_param("itemType", item_type)
        if type_ is not None:
            builder = builder.with_query_param("type", type_)
        if updated_at_end is not None:
            builder = builder.with_query_param("updatedAtEnd", updated_at_end)
        if updated_at_start is not None:
            builder = builder.with_query_param("updatedAtStart", updated_at_start)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, CatalogChangeStatistics.from_dict)

    async def unselect_all(
        self,
        *,
        store_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Unselects all catalog changes

        Unselect all change.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [UPDATE]

        Args:
            namespace: Game namespace
            store_id: Store identifier whose changes to unselect.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/stores/{storeId}/catalogChanges/unselectAll"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("storeId", store_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def select(
        self,
        *,
        change_id: str,
        store_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Selects a catalog change for partial publish

        Selects a catalog change to include it in the next partial publish.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [UPDATE]

        Args:
            change_id: Change identifier to select.
            namespace: Game namespace
            store_id: Store identifier containing the change.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/stores/{storeId}/catalogChanges/{changeId}/select"
            )
            .with_bearer_token()
            .with_path_param("changeId", change_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("storeId", store_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def unselect(
        self,
        *,
        change_id: str,
        store_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Unselects a catalog change

        Unselects a catalog change, excluding it from the next partial publish.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [UPDATE]

        Args:
            change_id: Change identifier to unselect.
            namespace: Game namespace
            store_id: Store identifier containing the change.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/stores/{storeId}/catalogChanges/{changeId}/unselect"
            )
            .with_bearer_token()
            .with_path_param("changeId", change_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("storeId", store_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
