# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    BasicCategoryInfo,
    CategoryCreate,
    CategoryInfo,
    CategoryUpdate,
    FullCategoryInfo,
    HierarchicalCategoryInfo,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class CategoriesResource:
    """Public categories endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        language: str | None = None,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[CategoryInfo]]:
        """Retrieves root categories

        Retrieves root categories from a store. Users with PREVIEW or SANDBOX permissions can view draft store categories.

        Args:
            namespace: Game namespace
            language: Language code for localizing category display names.
            store_id: Store to query. Defaults to the published store.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/categories"
            )
            .with_basic_auth()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if language is not None:
            builder = builder.with_query_param("language", language)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [CategoryInfo.from_dict(x) for x in d])

    async def download(
        self,
        *,
        language: str | None = None,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[HierarchicalCategoryInfo]]:
        """Downloads the store's full category structure

        Downloads the store's full category hierarchy. Users with PREVIEW or SANDBOX permissions can view draft store content.

        Args:
            namespace: Game namespace
            language: Language code for localizing category display names.
            store_id: Store to query. Defaults to the published store.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/categories/download"
            )
            .with_basic_auth()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if language is not None:
            builder = builder.with_query_param("language", language)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [HierarchicalCategoryInfo.from_dict(x) for x in d]
        )

    async def get(
        self,
        *,
        category_path: str,
        language: str | None = None,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[CategoryInfo]:
        """Retrieves a category by path

        Retrieves a category by its path. Users with PREVIEW or SANDBOX permissions can view draft store categories.

        Args:
            category_path: URL-encoded category path (e.g., '/electronics/phones').
            namespace: Game namespace
            language: Language code for localizing category display names.
            store_id: Store to query. Defaults to the published store.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/categories/{categoryPath}"
            )
            .with_basic_auth()
            .with_path_param("categoryPath", category_path)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if language is not None:
            builder = builder.with_query_param("language", language)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, CategoryInfo.from_dict)

    async def list_children(
        self,
        *,
        category_path: str,
        language: str | None = None,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[CategoryInfo]]:
        """Retrieves child categories for a given category path

        Retrieves the direct child categories of a given category path. Users with PREVIEW or SANDBOX permissions can view draft store categories.

        Args:
            category_path: URL-encoded category path.
            namespace: Game namespace
            language: Language code for localizing category display names.
            store_id: Store to query. Defaults to the published store.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/categories/{categoryPath}/children"
            )
            .with_basic_auth()
            .with_path_param("categoryPath", category_path)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if language is not None:
            builder = builder.with_query_param("language", language)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [CategoryInfo.from_dict(x) for x in d])

    async def list_descendants(
        self,
        *,
        category_path: str,
        language: str | None = None,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[CategoryInfo]]:
        """Retrieves all descendant categories for a given category path

        Retrieves all descendant categories (at any depth) of a given category path. Users with PREVIEW or SANDBOX permissions can view draft store categories.

        Args:
            category_path: URL-encoded category path.
            namespace: Game namespace
            language: Language code for localizing category display names.
            store_id: Store to query. Defaults to the published store.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/categories/{categoryPath}/descendants"
            )
            .with_basic_auth()
            .with_path_param("categoryPath", category_path)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if language is not None:
            builder = builder.with_query_param("language", language)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [CategoryInfo.from_dict(x) for x in d])


class AdminCategoriesResource:
    """Admin categories endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[FullCategoryInfo]]:
        """Retrieves root categories

        Retrieves root categories for the specified store.

        Required permission: ADMIN:NAMESPACE:{namespace}:CATEGORY [READ]

        Args:
            namespace: Game namespace
            store_id: Store ID to query. Defaults to the published store ID when not specified.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/categories"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [FullCategoryInfo.from_dict(x) for x in d])

    async def create(
        self,
        *,
        body: CategoryCreate | dict[str, Any],
        store_id: str,
        namespace: str | None = None,
    ) -> Result[FullCategoryInfo]:
        """Creates a category

        Creates a category identified by a slash-delimited path. Categories support localized display names.

        Required permission: ADMIN:NAMESPACE:{namespace}:CATEGORY [CREATE]

        Args:
            namespace: Game namespace
            store_id: Store ID to add the category to. Defaults to the published store ID when not specified.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/categories"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FullCategoryInfo.from_dict)

    async def list_basic(
        self,
        *,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[BasicCategoryInfo]]:
        """Lists all categories with basic information

        Lists all categories in the store ordered by category path.

        Required permission: ADMIN:NAMESPACE:{namespace}:CATEGORY [READ]

        Args:
            namespace: Game namespace
            store_id: Store ID to query. Defaults to the published store ID when not specified.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/categories/basic"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [BasicCategoryInfo.from_dict(x) for x in d])

    async def get(
        self,
        *,
        category_path: str,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[FullCategoryInfo]:
        """Retrieves a category by path

        Retrieves a category by its path.

        Required permission: ADMIN:NAMESPACE:{namespace}:CATEGORY [READ]

        Args:
            category_path: URL-encoded category path.
            namespace: Game namespace
            store_id: Store ID to query. Defaults to the published store ID when not specified.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/categories/{categoryPath}"
            )
            .with_bearer_token()
            .with_path_param("categoryPath", category_path)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FullCategoryInfo.from_dict)

    async def update(
        self,
        *,
        category_path: str,
        body: CategoryUpdate | dict[str, Any],
        store_id: str,
        namespace: str | None = None,
    ) -> Result[FullCategoryInfo]:
        """Updates a category

        Updates a category's localized display names.

        Required permission: ADMIN:NAMESPACE:{namespace}:CATEGORY [UPDATE]

        Args:
            category_path: URL-encoded category path.
            namespace: Game namespace
            store_id: Store ID to update in. Defaults to the published store ID when not specified.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/categories/{categoryPath}"
            )
            .with_bearer_token()
            .with_path_param("categoryPath", category_path)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FullCategoryInfo.from_dict)

    async def delete(
        self,
        *,
        category_path: str,
        store_id: str,
        namespace: str | None = None,
    ) -> Result[FullCategoryInfo]:
        """Deletes a category by path

        Deletes a category by its path.

        Required permission: ADMIN:NAMESPACE:{namespace}:CATEGORY [DELETE]

        Args:
            category_path: URL-encoded category path.
            namespace: Game namespace
            store_id: Store ID to delete from. Defaults to the published store ID when not specified.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/categories/{categoryPath}"
            )
            .with_bearer_token()
            .with_path_param("categoryPath", category_path)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FullCategoryInfo.from_dict)

    async def list_children(
        self,
        *,
        category_path: str,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[FullCategoryInfo]]:
        """Retrieves child categories by parent path

        Retrieves direct child categories of the specified parent category path.

        Required permission: ADMIN:NAMESPACE:{namespace}:CATEGORY [READ]

        Args:
            category_path: URL-encoded parent category path.
            namespace: Game namespace
            store_id: Store ID to query. Defaults to the published store ID when not specified.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/categories/{categoryPath}/children"
            )
            .with_bearer_token()
            .with_path_param("categoryPath", category_path)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [FullCategoryInfo.from_dict(x) for x in d])

    async def list_descendants(
        self,
        *,
        category_path: str,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[FullCategoryInfo]]:
        """Retrieves all descendant categories by path

        Retrieves all descendant categories of the specified ancestor category path.

        Required permission: ADMIN:NAMESPACE:{namespace}:CATEGORY [READ]

        Args:
            category_path: URL-encoded ancestor category path.
            namespace: Game namespace
            store_id: Store ID to query. Defaults to the published store ID when not specified.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/categories/{categoryPath}/descendants"
            )
            .with_bearer_token()
            .with_path_param("categoryPath", category_path)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [FullCategoryInfo.from_dict(x) for x in d])
