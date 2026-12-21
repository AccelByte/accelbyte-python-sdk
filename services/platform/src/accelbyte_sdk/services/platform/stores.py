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
    CatalogConfigInfo,
    CatalogConfigUpdate,
    CatalogDefinitionInfo,
    ExportStoreRequest,
    ExportStoreToCSVRequest,
    ImportStoreHistoryPagingResult,
    ImportStoreResult,
    StoreBackupInfo,
    StoreCreate,
    StoreInfo,
    StoreUpdate,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class StoresResource:
    """Public stores endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[list[StoreInfo]]:
        """Lists all stores in a namespace

        Lists all stores in the namespace. Users with PREVIEW or SANDBOX permissions can view draft stores.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/stores"
            )
            .with_basic_auth()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [StoreInfo.from_dict(x) for x in d])


class AdminStoresResource:
    """Admin stores endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_catalog_config(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[CatalogConfigInfo]:
        """Retrieves the catalog configuration

        Get catalog config.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE[READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/catalog/configs"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, CatalogConfigInfo.from_dict)

    async def update_catalog_config(
        self,
        *,
        body: CatalogConfigUpdate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[CatalogConfigInfo]:
        """Updates the catalog configuration

        Update catalog config. Other detail info: Returns: updated catalog config

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE[UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/catalog/configs"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, CatalogConfigInfo.from_dict)

    async def list(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[list[StoreInfo]]:
        """Lists stores in a namespace

        Lists all stores available in the specified namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/stores"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [StoreInfo.from_dict(x) for x in d])

    async def create(
        self,
        *,
        body: StoreCreate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[StoreInfo]:
        """Creates a store

        Creates a new unpublished store in the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/stores"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StoreInfo.from_dict)

    async def get_catalog_definition(
        self,
        *,
        catalog_type: str,
        namespace: str | None = None,
    ) -> Result[list[CatalogDefinitionInfo]]:
        """Retrieves the catalog definition

        Retrieves the catalog definition used for importing and exporting store data by CSV.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE[READ]

        Args:
            namespace: Game namespace
            catalog_type: Catalog type to retrieve the definition for.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/stores/catalogDefinition"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("catalogType", catalog_type)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [CatalogDefinitionInfo.from_dict(x) for x in d]
        )

    async def download_template(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[bytes]:
        """Downloads CSV templates for store import

        Downloads CSV templates used for importing store data.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/stores/downloadCSVTemplates"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def export_csv(
        self,
        *,
        body: ExportStoreToCSVRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[bytes]:
        """Exports a store to CSV format

        Exports store catalog data to CSV format.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/stores/exportByCSV"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def get_published(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[StoreInfo]:
        """Retrieves the published store

        Retrieves basic information for the published store, excluding category and item details.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/stores/published"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StoreInfo.from_dict)

    async def delete_published(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[StoreInfo]:
        """Deletes the published store

        Deletes the published store, including all categories and items. Do not call this operation after the store launches publicly.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [DELETE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/stores/published"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StoreInfo.from_dict)

    async def get_backup(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[StoreBackupInfo]:
        """Retrieves the published store's backup

        Retrieves the backup snapshot for the published store.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/stores/published/backup"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StoreBackupInfo.from_dict)

    async def rollback(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[StoreInfo]:
        """Rolls back the published store

        Rolls back the published store to its previous backup state.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/stores/published/rollback"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StoreInfo.from_dict)

    async def get(
        self,
        *,
        store_id: str,
        namespace: str | None = None,
    ) -> Result[StoreInfo]:
        """Retrieves a store

        Retrieves data for the specified store.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [READ]

        Args:
            namespace: Game namespace
            store_id: Store identifier to retrieve.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/stores/{storeId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("storeId", store_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StoreInfo.from_dict)

    async def update(
        self,
        *,
        store_id: str,
        body: StoreUpdate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[StoreInfo]:
        """Updates a store

        Updates basic information for the specified store.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [UPDATE]

        Args:
            namespace: Game namespace
            store_id: Store identifier to update.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/stores/{storeId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("storeId", store_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StoreInfo.from_dict)

    async def delete(
        self,
        *,
        store_id: str,
        namespace: str | None = None,
    ) -> Result[StoreInfo]:
        """Deletes a store

        Deletes a store. Unpublish the store before deleting it.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [DELETE]

        Args:
            namespace: Game namespace
            store_id: Store identifier to delete.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/stores/{storeId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("storeId", store_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StoreInfo.from_dict)

    async def clone(
        self,
        *,
        store_id: str,
        target_store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[StoreInfo]:
        """Clones a store

        Clones a store, typically to copy draft changes into the published store.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [CREATE]

        Args:
            namespace: Game namespace
            store_id: Store identifier to clone from.
            target_store_id: Store identifier to clone into. Defaults to the published store.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/stores/{storeId}/clone"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("storeId", store_id)
        )
        if target_store_id is not None:
            builder = builder.with_query_param("targetStoreId", target_store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StoreInfo.from_dict)

    async def get_import_history(
        self,
        *,
        store_id: str,
        end: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        start: str | None = None,
        success: bool | None = None,
        namespace: str | None = None,
    ) -> Result[ImportStoreHistoryPagingResult]:
        """Queries store import history

        Queries the import history for the specified store. Returns paginated results using offset and limit.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [READ]

        Args:
            namespace: Game namespace
            store_id: Store identifier to query import history for.
            end: End of the date range filter (ISO 8601 timestamp).
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Default createdAt:desc. Allowed values: [createdAt:asc, createdAt:desc]
            start: Start of the date range filter (ISO 8601 timestamp).
            success: When true, returns only successful imports.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/stores/{storeId}/import/history"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("storeId", store_id)
        )
        if end is not None:
            builder = builder.with_query_param("end", end)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if start is not None:
            builder = builder.with_query_param("start", start)
        if success is not None:
            builder = builder.with_query_param("success", success)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ImportStoreHistoryPagingResult.from_dict)

    async def import_csv(
        self,
        *,
        store_id: str,
        category: FilePart | None = None,
        display: FilePart | None = None,
        item: FilePart | None = None,
        notes: str | None = None,
        section: FilePart | None = None,
        namespace: str | None = None,
    ) -> Result[ImportStoreResult]:
        """Imports a store from CSV format

        Imports store data from a CSV file. The import must include at least one of: item, section, display, or category.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [UPDATE]

        Args:
            namespace: Game namespace
            store_id: Store identifier to import into.
            category: Include category data from the CSV file.
            display: Include display data from the CSV file.
            item: Include item data from the CSV file.
            notes: Notes for this import operation.
            section: Include section data from the CSV file.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/stores/{storeId}/importByCSV"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("storeId", store_id)
        )
        form: dict[str, Any] = {}
        if notes is not None:
            form["notes"] = notes
        builder = builder.with_form_data(form)
        if category is not None:
            builder = builder.with_multipart_file("category", category)
        if display is not None:
            builder = builder.with_multipart_file("display", display)
        if item is not None:
            builder = builder.with_multipart_file("item", item)
        if section is not None:
            builder = builder.with_multipart_file("section", section)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ImportStoreResult.from_dict)

    async def import_(
        self,
        *,
        store_id: str | None = None,
        strict_mode: bool | None = None,
        file: FilePart | None = None,
        namespace: str | None = None,
    ) -> Result[ImportStoreResult]:
        """Imports a store from a file

        Imports a store from a file.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [UPDATE]

        Args:
            namespace: Game namespace
            store_id: Default we will use published store id,and will create published store if it dose not exist
            strict_mode: Default strict mode is true, if strict mode is false, will not do any validation.
            file: Store export file to import.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/v2/admin/namespaces/{namespace}/stores/import"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        if strict_mode is not None:
            builder = builder.with_query_param("strictMode", strict_mode)
        if file is not None:
            builder = builder.with_multipart_file("file", file)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ImportStoreResult.from_dict)

    async def export(
        self,
        *,
        store_id: str,
        body: ExportStoreRequest | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[bytes]:
        """Exports a store's items

        Exports all or a selected subset of items from a store.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [READ]

        Args:
            namespace: Game namespace
            store_id: Store ID.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/v2/admin/namespaces/{namespace}/stores/{storeId}/export"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("storeId", store_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)
