# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    AppInfo,
    AppUpdate,
    AvailablePredicate,
    BasicItem,
    BulkRegionDataChangeRequest,
    ChangeStatusItemRequest,
    EstimatedPriceInfo,
    FullAppInfo,
    FullItemInfo,
    FullItemPagingResult,
    FullItemPagingSlicedResult,
    InGameItemSync,
    ItemAcquireRequest,
    ItemAcquireResult,
    ItemCreate,
    ItemDependency,
    ItemDynamicDataInfo,
    ItemID,
    ItemInfo,
    ItemPagingSlicedResult,
    ItemPurchaseConditionValidateRequest,
    ItemPurchaseConditionValidateResult,
    ItemReturnRequest,
    ItemTypeConfigCreate,
    ItemTypeConfigInfo,
    ItemTypeConfigUpdate,
    ItemUpdate,
    PopulatedItemInfo,
    PurchaseConditionUpdate,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class ItemsResource:
    """Public items endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_by_app_id(
        self,
        *,
        app_id: str,
        language: str | None = None,
        region: str | None = None,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[ItemInfo]:
        """Retrieves an item by its app ID

        Retrieves an item by its application ID. Users with PREVIEW or SANDBOX permissions can view draft store items.

        Args:
            namespace: Game namespace
            language: Language code for localizing item text.
            region: Region code for applying regional pricing.
            store_id: Store to query. Defaults to the published store.
            app_id: Application ID to look up.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/items/byAppId"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if language is not None:
            builder = builder.with_query_param("language", language)
        if region is not None:
            builder = builder.with_query_param("region", region)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        builder = builder.with_query_param("appId", app_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ItemInfo.from_dict)

    async def list(
        self,
        *,
        app_type: str | None = None,
        auto_calc_estimated_price: bool | None = None,
        base_app_id: str | None = None,
        category_path: str | None = None,
        features: str | None = None,
        include_sub_category_item: bool | None = None,
        item_type: str | None = None,
        language: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        region: str | None = None,
        sort_by: list[str] | None = None,
        store_id: str | None = None,
        tags: str | None = None,
        namespace: str | None = None,
    ) -> Result[ItemPagingSlicedResult]:
        """Queries store items by criteria

        Queries items within a store by criteria. Falls back to the default region item if the requested region has no match. Users with PREVIEW or SANDBOX permissions can view draft store items. Returns paginated results using offset and limit.

        Args:
            namespace: Game namespace
            app_type: Filters items by application type (e.g., GAME, DLC, SOFTWARE).
            auto_calc_estimated_price: When true, includes estimated price calculation for items.
            base_app_id: Filters items by base application ID.
            category_path: Catalog category path to filter items by. Must match the full path exactly.
            features: Item features to filter by, comma-separated.
            include_sub_category_item: When true, returns all items under the specified category path and its subcategories. Defaults to false. Only applies when filtering by category path.
            item_type: Filters items by item type (e.g., APP, COINS, INGAMEITEM, BUNDLE, CODE, SUBSCRIPTION).
            language: Language code for localizing item text.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            region: Region code for applying regional pricing.
            sort_by: Default is name:asc,displayOrder:asc, allow values: [name, name:asc, name:desc, createdAt, createdAt:asc, createdAt:desc, updatedAt, updatedAt:asc, updatedAt:desc, displayOrder, displayOrder:asc, displayOrder:desc],and support sort group, eg: sortBy=name:asc,createdAt:desc. Make sure to always use more than one sort if the first sort is not an unique value for example, if you wish to sort by displayOrder, make sure to include other sort such as name or createdAt after the first sort, eg: displayOrder:asc,name:asc
            store_id: Store to query. Defaults to the published store.
            tags: Tags to filter by, comma-separated.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/items/byCriteria"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if app_type is not None:
            builder = builder.with_query_param("appType", app_type)
        if auto_calc_estimated_price is not None:
            builder = builder.with_query_param(
                "autoCalcEstimatedPrice", auto_calc_estimated_price
            )
        if base_app_id is not None:
            builder = builder.with_query_param("baseAppId", base_app_id)
        if category_path is not None:
            builder = builder.with_query_param("categoryPath", category_path)
        if features is not None:
            builder = builder.with_query_param("features", features)
        if include_sub_category_item is not None:
            builder = builder.with_query_param(
                "includeSubCategoryItem", include_sub_category_item
            )
        if item_type is not None:
            builder = builder.with_query_param("itemType", item_type)
        if language is not None:
            builder = builder.with_query_param("language", language)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if region is not None:
            builder = builder.with_query_param("region", region)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ItemPagingSlicedResult.from_dict)

    async def get_by_sku(
        self,
        *,
        sku: str,
        auto_calc_estimated_price: bool | None = None,
        language: str | None = None,
        region: str | None = None,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[ItemInfo]:
        """Retrieves an item by its SKU

        Retrieves an item by its SKU. Users with PREVIEW or SANDBOX permissions can view draft store items.

        Args:
            namespace: Game namespace
            auto_calc_estimated_price: When true, includes estimated price calculation for the item.
            language: Language code for localizing item text.
            region: Region code for applying regional pricing.
            store_id: Store to query. Defaults to the published store.
            sku: Item SKU to look up.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/items/bySku"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if auto_calc_estimated_price is not None:
            builder = builder.with_query_param(
                "autoCalcEstimatedPrice", auto_calc_estimated_price
            )
        if language is not None:
            builder = builder.with_query_param("language", language)
        if region is not None:
            builder = builder.with_query_param("region", region)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        builder = builder.with_query_param("sku", sku)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ItemInfo.from_dict)

    async def get_estimated_price(
        self,
        *,
        item_ids: str,
        region: str | None = None,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[EstimatedPriceInfo]]:
        """Retrieves estimated prices for items

        Retrieves estimated prices for one or more items.

        Args:
            namespace: Game namespace
            region: Region code for applying regional pricing.
            store_id: Use published store id by default
            item_ids: Commas separated item ids
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/items/estimatedPrice"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if region is not None:
            builder = builder.with_query_param("region", region)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        builder = builder.with_query_param("itemIds", item_ids)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [EstimatedPriceInfo.from_dict(x) for x in d]
        )

    async def list_locale(
        self,
        *,
        item_ids: str,
        auto_calc_estimated_price: bool | None = None,
        language: str | None = None,
        region: str | None = None,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[ItemInfo]]:
        """Retrieves locale-specific item details in bulk

        Retrieves locale-specific details for multiple items. Falls back to the default region item if the requested region has no match. Users with PREVIEW or SANDBOX permissions can view draft store items.

        Args:
            namespace: Game namespace
            auto_calc_estimated_price: When true, includes estimated price calculation for items.
            language: Language code for localizing item text.
            region: Region code for applying regional pricing.
            store_id: Store to query. Defaults to the published store.
            item_ids: Commas separated item ids
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/items/locale/byIds"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if auto_calc_estimated_price is not None:
            builder = builder.with_query_param(
                "autoCalcEstimatedPrice", auto_calc_estimated_price
            )
        if language is not None:
            builder = builder.with_query_param("language", language)
        if region is not None:
            builder = builder.with_query_param("region", region)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        builder = builder.with_query_param("itemIds", item_ids)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [ItemInfo.from_dict(x) for x in d])

    async def validate_purchase_condition(
        self,
        *,
        body: ItemPurchaseConditionValidateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[list[ItemPurchaseConditionValidateResult]]:
        """Validates whether a user meets the purchase conditions for items

        Validates whether a user meets the purchase conditions for the specified items.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/items/purchase/conditions/validate"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ItemPurchaseConditionValidateResult.from_dict(x) for x in d],
        )

    async def search(
        self,
        *,
        keyword: str,
        language: str,
        auto_calc_estimated_price: bool | None = None,
        item_type: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        region: str | None = None,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[ItemPagingSlicedResult]:
        """Searches store items by keyword

        Searches items by keyword across title, description, and long description. Results are language-constrained and fall back to the default region if the requested region has no match. Users with PREVIEW or SANDBOX permissions can view draft store items. Returns paginated results using offset and limit.

        Args:
            namespace: Game namespace
            auto_calc_estimated_price: When true, includes estimated price calculation for items.
            item_type: Filters results by item type (e.g., APP, COINS, INGAMEITEM).
            limit: Number of results to return
            offset: Number of results to skip for pagination
            region: Region code for applying regional pricing and filtering.
            store_id: Store to search. Defaults to the published store.
            keyword: Keyword to search for across item title, description, and long description.
            language: Language code for localizing item text and constraining keyword search.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/items/search"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if auto_calc_estimated_price is not None:
            builder = builder.with_query_param(
                "autoCalcEstimatedPrice", auto_calc_estimated_price
            )
        if item_type is not None:
            builder = builder.with_query_param("itemType", item_type)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if region is not None:
            builder = builder.with_query_param("region", region)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        builder = builder.with_query_param("keyword", keyword)
        builder = builder.with_query_param("language", language)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ItemPagingSlicedResult.from_dict)

    async def get_app(
        self,
        *,
        item_id: str,
        language: str | None = None,
        region: str | None = None,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[AppInfo]:
        """Retrieves an app item with locale-specific details

        Retrieves an app item with locale-specific details. Falls back to the default region if the requested region has no match. Users with PREVIEW or SANDBOX permissions can view draft store apps.

        Args:
            item_id: Item identifier.
            namespace: Game namespace
            language: Language code for localizing item text.
            region: Region code for applying regional pricing.
            store_id: Store to query. Defaults to the published store.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/items/{itemId}/app/locale"
            )
            .with_basic_auth()
            .with_path_param("itemId", item_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if language is not None:
            builder = builder.with_query_param("language", language)
        if region is not None:
            builder = builder.with_query_param("region", region)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AppInfo.from_dict)

    async def get_dynamic_data(
        self,
        *,
        item_id: str,
        namespace: str | None = None,
    ) -> Result[ItemDynamicDataInfo]:
        """Retrieves dynamic data for an item

        Get item dynamic data for a published item. Other detail info: Returns: item dynamic data

        Args:
            item_id: Item identifier.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/items/{itemId}/dynamic"
            )
            .with_bearer_token()
            .with_path_param("itemId", item_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ItemDynamicDataInfo.from_dict)

    async def get(
        self,
        *,
        item_id: str,
        auto_calc_estimated_price: bool | None = None,
        language: str | None = None,
        populate_bundle: bool | None = None,
        region: str | None = None,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[PopulatedItemInfo]:
        """Retrieves an item with locale-specific details

        Retrieves an item with locale-specific details. Falls back to the default region if the requested region has no match. Users with PREVIEW or SANDBOX permissions can view draft store items.

        Args:
            item_id: Item identifier.
            namespace: Game namespace
            auto_calc_estimated_price: When true, calculates and includes the estimated price in the response.
            language: Language code for localizing item text.
            populate_bundle: Whether populate bundled items if it's a bundle
            region: Region code for applying regional pricing.
            store_id: Store to query. Defaults to the published store.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/items/{itemId}/locale"
            )
            .with_bearer_token()
            .with_path_param("itemId", item_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if auto_calc_estimated_price is not None:
            builder = builder.with_query_param(
                "autoCalcEstimatedPrice", auto_calc_estimated_price
            )
        if language is not None:
            builder = builder.with_query_param("language", language)
        if populate_bundle is not None:
            builder = builder.with_query_param("populateBundle", populate_bundle)
        if region is not None:
            builder = builder.with_query_param("region", region)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PopulatedItemInfo.from_dict)


class AdminItemsResource:
    """Admin items endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_type_config(self) -> Result[list[ItemTypeConfigInfo]]:
        """Lists all item type configurations

        [Not supported yet in AGS Shared Cloud] Retrieves all item type configurations.

        Required permission: ADMIN:ITEM:CONFIG [READ]
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/platform/admin/items/configs")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [ItemTypeConfigInfo.from_dict(x) for x in d]
        )

    async def create_type_config(
        self,
        *,
        body: ItemTypeConfigCreate | dict[str, Any],
    ) -> Result[None]:
        """Creates an item type configuration

        [Not supported yet in AGS Shared Cloud] Creates an item type configuration.

        Required permission: ADMIN:ITEM:CONFIG [CREATE]
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/platform/admin/items/configs")
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def search_type_config(
        self,
        *,
        item_type: str,
        clazz: str | None = None,
    ) -> Result[ItemTypeConfigInfo]:
        """Searches for an item type configuration by item type and class

        [Not supported yet in AGS Shared Cloud] Retrieves an item type configuration matching the specified item type and optional class.

        Required permission: ADMIN:ITEM:CONFIG [READ]

        Args:
            clazz: Custom item class to filter by.
            item_type: Item type to search for. Valid values: APP, BUNDLE, CODE, COINS, EXTENSION, INGAMEITEM, LOOTBOX, MEDIA, OPTIONBOX, SEASON, SUBSCRIPTION.
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/platform/admin/items/configs/search")
            .with_bearer_token()
        )
        if clazz is not None:
            builder = builder.with_query_param("clazz", clazz)
        builder = builder.with_query_param("itemType", item_type)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ItemTypeConfigInfo.from_dict)

    async def get_type_config(
        self,
        *,
        id_: str,
    ) -> Result[ItemTypeConfigInfo]:
        """Retrieves an item type configuration by ID

        [Not supported yet in AGS Shared Cloud] Retrieves an item type configuration by its ID.

        Required permission: ADMIN:ITEM:CONFIG [READ]

        Args:
            id_: Item type configuration ID.
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/platform/admin/items/configs/{id}")
            .with_bearer_token()
            .with_path_param("id", id_)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ItemTypeConfigInfo.from_dict)

    async def update_type_config(
        self,
        *,
        id_: str,
        body: ItemTypeConfigUpdate | dict[str, Any],
    ) -> Result[ItemTypeConfigInfo]:
        """Updates an item type configuration

        [Not supported yet in AGS Shared Cloud] Updates an item type configuration.

        Required permission: ADMIN:ITEM:CONFIG [UPDATE]

        Args:
            id_: Item type configuration ID.
        """
        builder = (
            self._sdk.raw()
            .put(self._sdk.config.base_url() + "/platform/admin/items/configs/{id}")
            .with_bearer_token()
            .with_path_param("id", id_)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ItemTypeConfigInfo.from_dict)

    async def delete_type_config(
        self,
        *,
        id_: str,
    ) -> Result[None]:
        """Deletes an item type configuration permanently

        [Not supported yet in AGS Shared Cloud] Deletes an item type configuration permanently.

        Required permission: ADMIN:ITEM:CONFIG [DELETE]

        Args:
            id_: Item type configuration ID.
        """
        builder = (
            self._sdk.raw()
            .delete(self._sdk.config.base_url() + "/platform/admin/items/configs/{id}")
            .with_bearer_token()
            .with_path_param("id", id_)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def sync_in_game(
        self,
        *,
        body: InGameItemSync | dict[str, Any],
        store_id: str,
        namespace: str | None = None,
    ) -> Result[FullItemInfo]:
        """Syncs an in-game item

        [Not supported yet in AGS Shared Cloud] Syncs an in-game item from a game namespace to the publisher namespace. Supported item types: INGAMEITEM, CODE, COINS, and SEASON. The synced item carries a targetItemId field in addition to targetNamespace and should not be modified manually after syncing.

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM [UPDATE]

        Args:
            namespace: Game namespace
            store_id: Store to sync the item into. Defaults to the primary store if omitted.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FullItemInfo.from_dict)

    async def create(
        self,
        *,
        body: ItemCreate | dict[str, Any],
        store_id: str,
        namespace: str | None = None,
    ) -> Result[FullItemInfo]:
        """Creates an item in the store

        Creates an item in the specified store. APP items can only be created in the publisher namespace. Supported item types: APP, COINS, INGAMEITEM, CODE, BUNDLE, LOOT_BOX, OPTION_BOX, and EXTENSION. At least one region with pricing data is required. Key names in item extension, localization extension, and inventory config custom attributes cannot start with '$' or contain '.'.

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM [CREATE]

        Args:
            namespace: Game namespace
            store_id: Store to create the item in. Defaults to the primary store if omitted.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FullItemInfo.from_dict)

    async def get_by_app_id(
        self,
        *,
        app_id: str,
        active_only: bool | None = None,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[FullItemInfo]:
        """Retrieves an item by its application identifier

        Retrieves the item associated with the specified application identifier.

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM [READ]

        Args:
            namespace: Game namespace
            active_only: Filters results to active items only when true.
            store_id: Store identifier to search in. Defaults to the published store.
            app_id: Application identifier to look up.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items/byAppId"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        builder = builder.with_query_param("appId", app_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FullItemInfo.from_dict)

    async def list_v1(
        self,
        *,
        active_only: bool | None = None,
        app_type: str | None = None,
        available_date: str | None = None,
        base_app_id: str | None = None,
        category_path: str | None = None,
        features: str | None = None,
        include_sub_category_item: bool | None = None,
        item_type: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        region: str | None = None,
        sort_by: list[str] | None = None,
        store_id: str | None = None,
        tags: str | None = None,
        target_namespace: str | None = None,
        namespace: str | None = None,
    ) -> Result[FullItemPagingSlicedResult]:
        """Queries items by criteria within a store

        Queries items by criteria within a store. Supports filtering by category, item type, features, tags, and region. Returns paginated results using offset and limit.

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM [READ]

        Args:
            namespace: Game namespace
            active_only: Filters results to active items only when true.
            app_type: Application type to filter items by.
            available_date: Allowed format: \\d{4}-\\d{2}-\\d{2}T\\d{2}:\\d{2}:\\d{2}Z , filter date include(purchaseAt, expireAt)
            base_app_id: Base application identifier to filter items by.
            category_path: Category path to filter items by.
            features: Comma-separated list of features to filter items by.
            include_sub_category_item: When true, includes items from sub-categories. Only available when filtering by category path. Defaults to false.
            item_type: Item type to filter results by.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            region: Exist in region
            sort_by: Default is name:asc,displayOrder:asc, allow values: [name, name:asc, name:desc, createdAt, createdAt:asc, createdAt:desc, updatedAt, updatedAt:asc, updatedAt:desc, displayOrder, displayOrder:asc, displayOrder:desc],and support sort group, eg: sortBy=name:asc,createdAt:desc. Make sure to always use more than one sort if the first sort is not an unique valuefor example, if you wish to sort by displayOrder, make sure to include other sort such as name or createdAt after the first sort, eg: displayOrder:asc,name:asc
            store_id: Store identifier to search in. Defaults to the published store.
            tags: Comma-separated list of tags to filter items by.
            target_namespace: Target namespace to cross-query items from.
        """
        warnings.warn(
            "list_v1 is deprecated: use list() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items/byCriteria"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        if app_type is not None:
            builder = builder.with_query_param("appType", app_type)
        if available_date is not None:
            builder = builder.with_query_param("availableDate", available_date)
        if base_app_id is not None:
            builder = builder.with_query_param("baseAppId", base_app_id)
        if category_path is not None:
            builder = builder.with_query_param("categoryPath", category_path)
        if features is not None:
            builder = builder.with_query_param("features", features)
        if include_sub_category_item is not None:
            builder = builder.with_query_param(
                "includeSubCategoryItem", include_sub_category_item
            )
        if item_type is not None:
            builder = builder.with_query_param("itemType", item_type)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if region is not None:
            builder = builder.with_query_param("region", region)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        if target_namespace is not None:
            builder = builder.with_query_param("targetNamespace", target_namespace)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FullItemPagingSlicedResult.from_dict)

    async def list_basic_by_features(
        self,
        *,
        active_only: bool | None = None,
        features: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[list[BasicItem]]:
        """Lists basic items filtered by features

        [SERVICE COMMUNICATION ONLY] Lists basic items that match the specified features.

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM [READ]

        Args:
            namespace: Game namespace
            active_only: Filters results to active items only when true.
            features: Comma-separated list of features to filter items by.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items/byFeatures/basic"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        if features is not None:
            for item in features:
                builder = builder.with_query_param("features", item)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [BasicItem.from_dict(x) for x in d])

    async def list_by_user_id(
        self,
        *,
        item_ids: str,
        active_only: bool | None = None,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[FullItemInfo]]:
        """Retrieves items by their identifiers

        Retrieves a list of items by their identifiers.

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM [READ]

        Args:
            namespace: Game namespace
            active_only: Filters results to active items only when true.
            store_id: Store identifier to search in. Defaults to the published store.
            item_ids: Commas separated item ids
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items/byIds"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        builder = builder.with_query_param("itemIds", item_ids)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [FullItemInfo.from_dict(x) for x in d])

    async def get_by_sku(
        self,
        *,
        sku: str,
        active_only: bool | None = None,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[FullItemInfo]:
        """Retrieves an item by its SKU

        Retrieves the item with the specified SKU.

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM [READ]

        Args:
            namespace: Game namespace
            active_only: Filters results to active items only when true.
            store_id: Store identifier to search in. Defaults to the published store.
            sku: Stock keeping unit to look up.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items/bySku"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        builder = builder.with_query_param("sku", sku)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FullItemInfo.from_dict)

    async def get_locale_by_sku(
        self,
        *,
        sku: str,
        active_only: bool | None = None,
        language: str | None = None,
        populate_bundle: bool | None = None,
        region: str | None = None,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[PopulatedItemInfo]:
        """Retrieves an item by SKU with locale-specific content

        Retrieves an item by SKU with content localised to the specified language and region. Falls back to the default region if the item does not exist in the requested region.

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM [READ]

        Args:
            namespace: Game namespace
            active_only: Filters results to active items only when true.
            language: Language code for localised content, e.g. en, id.
            populate_bundle: Whether populate bundled items if it's a bundle
            region: Region code for locale-specific pricing, e.g. US, ID.
            store_id: Store identifier to search in. Defaults to the published store.
            sku: Stock keeping unit to look up.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items/bySku/locale"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        if language is not None:
            builder = builder.with_query_param("language", language)
        if populate_bundle is not None:
            builder = builder.with_query_param("populateBundle", populate_bundle)
        if region is not None:
            builder = builder.with_query_param("region", region)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        builder = builder.with_query_param("sku", sku)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PopulatedItemInfo.from_dict)

    async def get_estimated_price(
        self,
        *,
        item_ids: str,
        user_id: str,
        platform: str | None = None,
        region: str | None = None,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[EstimatedPriceInfo]]:
        """Retrieves estimated prices for flexible pricing bundle items

        Retrieves estimated prices for items in a flexible pricing bundle, taking into account user-specific pricing and regional rates.

        Args:
            namespace: Game namespace
            platform: Platform to apply platform-specific pricing for.
            region: Region code to apply regional pricing for.
            store_id: Use published store id by default
            item_ids: Commas separated item ids
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items/estimatedPrice"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if platform is not None:
            builder = builder.with_query_param("platform", platform)
        if region is not None:
            builder = builder.with_query_param("region", region)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        builder = builder.with_query_param("itemIds", item_ids)
        builder = builder.with_query_param("userId", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [EstimatedPriceInfo.from_dict(x) for x in d]
        )

    async def get_id_by_sku(
        self,
        *,
        sku: str,
        active_only: bool | None = None,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[ItemID]:
        """Retrieves an item identifier by SKU

        [SERVICE COMMUNICATION ONLY] Retrieves the item ID for the item matching the specified SKU.

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM [READ]

        Args:
            namespace: Game namespace
            active_only: Filters results to active items only when true.
            store_id: Store identifier to search in. Defaults to the published store.
            sku: Stock keeping unit to look up.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items/itemId/bySku"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        builder = builder.with_query_param("sku", sku)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ItemID.from_dict)

    async def list_id_by_skus(
        self,
        *,
        sku: list[str] | None = None,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[ItemID]]:
        """Retrieves item IDs for a list of SKUs within a store

        Retrieves a list of item identifiers for the provided SKUs.

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM [READ]

        Args:
            namespace: Game namespace
            sku: Comma-separated list of SKUs to look up.
            store_id: Store identifier to search in. Defaults to the published store.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items/itemId/bySkus"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if sku is not None:
            for item in sku:
                builder = builder.with_query_param("sku", item)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [ItemID.from_dict(x) for x in d])

    async def list_locale(
        self,
        *,
        item_ids: str,
        active_only: bool | None = None,
        language: str | None = None,
        region: str | None = None,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[ItemInfo]]:
        """Retrieves multiple items with localized content for a specific language and region

        Retrieves multiple items with content localized to the specified language and region. Falls back to the default region for items not offered in the requested region.

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM [READ]

        Args:
            namespace: Game namespace
            active_only: Filters results to active items only when true.
            language: Language code for localised content, e.g. en, id.
            region: Region code for locale-specific pricing, e.g. US, ID.
            store_id: Store identifier to search in. Defaults to the published store.
            item_ids: Commas separated item ids
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items/locale/byIds"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        if language is not None:
            builder = builder.with_query_param("language", language)
        if region is not None:
            builder = builder.with_query_param("region", region)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        builder = builder.with_query_param("itemIds", item_ids)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [ItemInfo.from_dict(x) for x in d])

    async def list_predicate_types(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[list[AvailablePredicate]]:
        """Retrieves available predicate types for items

        Get available predicate types. Other detail info: Returns: available predicate types

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM[READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items/predicate/types"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [AvailablePredicate.from_dict(x) for x in d]
        )

    async def validate_purchase_condition(
        self,
        *,
        body: ItemPurchaseConditionValidateRequest | dict[str, Any],
        user_id: str,
        platform: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[ItemPurchaseConditionValidateResult]]:
        """Validates purchase conditions for a user

        Validates whether a user meets the purchase conditions for the specified items.

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM[READ]

        Args:
            namespace: Game namespace
            platform: The platform to apply when evaluating purchase conditions.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items/purchase/conditions/validate"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        if platform is not None:
            builder = builder.with_query_param("platform", platform)
        builder = builder.with_query_param("userId", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ItemPurchaseConditionValidateResult.from_dict(x) for x in d],
        )

    async def bulk_update_region_data(
        self,
        *,
        store_id: str,
        body: BulkRegionDataChangeRequest | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates region data for items in bulk

        Updates region pricing and availability data for multiple items in a single request.

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM[UPDATE]

        Args:
            namespace: Game namespace
            store_id: Store identifier where the items reside.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items/regiondata"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body) if body is not None else {})
        )
        builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def search(
        self,
        *,
        keyword: str,
        language: str,
        active_only: bool | None = None,
        item_type: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[FullItemPagingSlicedResult]:
        """Searches items by keyword

        Searches items by keyword across title, description, and long description within a store. Returns paginated results using offset and limit.

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM [READ]

        Args:
            namespace: Game namespace
            active_only: Filters results to active items only when true.
            item_type: Item type to filter results by.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Default is name:asc,createdAt:asc, allow values: [name, name:asc, name:desc, createdAt, createdAt:asc, createdAt:desc, updatedAt, updatedAt:asc, updatedAt:desc, displayOrder, displayOrder:asc, displayOrder:desc],and support sort group, eg: sortBy=name:asc,createdAt:desc. Make sure to always use more than one sort if the first sort is not an unique valuefor example, if you wish to sort by displayOrder, make sure to include other sort such as name or createdAt after the first sort, eg: displayOrder:asc,name:asc
            store_id: Store identifier to search in. Defaults to the published store.
            keyword: Keyword to search for in item titles, descriptions, and long descriptions.
            language: Language code to search localised content in, e.g. en, id.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items/search"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        if item_type is not None:
            builder = builder.with_query_param("itemType", item_type)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        builder = builder.with_query_param("keyword", keyword)
        builder = builder.with_query_param("language", language)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FullItemPagingSlicedResult.from_dict)

    async def list_uncategorized(
        self,
        *,
        active_only: bool | None = None,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: list[str] | None = None,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[FullItemPagingSlicedResult]:
        """Queries uncategorized items in a store

        Lists items that have no category assignment within a store. Returns paginated results using offset and limit.

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM [READ]

        Args:
            namespace: Game namespace
            active_only: Filters results to active items only when true.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Default is name:asc, allow values: [name, name:asc, name:desc, createdAt, createdAt:asc, createdAt:desc, updatedAt, updatedAt:asc, updatedAt:desc, displayOrder, displayOrder:asc, displayOrder:desc],and support sort group, eg: sortBy=name:asc,createdAt:desc Make sure to always use more than one sort if the first sort is not an unique valuefor example, if you wish to sort by displayOrder, make sure to include other sort such as name or createdAt after the first sort, eg: displayOrder:asc,name:asc
            store_id: Store identifier to search in. Defaults to the published store.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items/uncategorized"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FullItemPagingSlicedResult.from_dict)

    async def get(
        self,
        *,
        item_id: str,
        active_only: bool | None = None,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[FullItemInfo]:
        """Retrieves an item by identifier

        Retrieves a single item from the specified store.

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM [READ]

        Args:
            item_id: Item identifier to retrieve.
            namespace: Game namespace
            active_only: Filters results to return only active items when set to true.
            store_id: Store identifier to query. Defaults to the published store.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items/{itemId}"
            )
            .with_bearer_token()
            .with_path_param("itemId", item_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FullItemInfo.from_dict)

    async def update(
        self,
        *,
        item_id: str,
        body: ItemUpdate | dict[str, Any],
        store_id: str,
        namespace: str | None = None,
    ) -> Result[FullItemInfo]:
        """Updates an item in the store

        Updates item properties such as category, localizations, pricing, images, and availability. Submit only the fields to change.

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM [UPDATE]

        Args:
            item_id: Item identifier to update.
            namespace: Game namespace
            store_id: Store identifier where the item resides. Defaults to the published store.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items/{itemId}"
            )
            .with_bearer_token()
            .with_path_param("itemId", item_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FullItemInfo.from_dict)

    async def delete(
        self,
        *,
        item_id: str,
        features_to_check: list[str] | None = None,
        force: bool | None = None,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes an item permanently

        Permanently deletes an item from the store. Set force to true to bypass safety checks.

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM [DELETE]

        Args:
            item_id: Item identifier to delete.
            namespace: Game namespace
            features_to_check: Default is empty list
            force: Default is false
            store_id: Store identifier where the item resides. Defaults to the published store.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items/{itemId}"
            )
            .with_bearer_token()
            .with_path_param("itemId", item_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if features_to_check is not None:
            for item in features_to_check:
                builder = builder.with_query_param("featuresToCheck", item)
        if force is not None:
            builder = builder.with_query_param("force", force)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def acquire(
        self,
        *,
        item_id: str,
        body: ItemAcquireRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ItemAcquireResult]:
        """Acquires a published item and decrements its available sale count

        Acquires a published item that has a maxCount limit, decreasing the available sale count. For internal service use only.

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM [UPDATE]

        Args:
            item_id: Store containing the item to acquire.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items/{itemId}/acquire"
            )
            .with_bearer_token()
            .with_path_param("itemId", item_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ItemAcquireResult.from_dict)

    async def get_app(
        self,
        *,
        item_id: str,
        active_only: bool | None = None,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[FullAppInfo]:
        """Retrieves app info for an item

        Retrieves the app information associated with the specified item.

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM [READ]

        Args:
            item_id: Item identifier to retrieve app info for.
            namespace: Game namespace
            active_only: Filters results to return only active items when set to true.
            store_id: Store identifier to query. Defaults to the published store.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items/{itemId}/app"
            )
            .with_bearer_token()
            .with_path_param("itemId", item_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FullAppInfo.from_dict)

    async def update_app(
        self,
        *,
        item_id: str,
        body: AppUpdate | dict[str, Any],
        store_id: str,
        namespace: str | None = None,
    ) -> Result[FullAppInfo]:
        """Updates app properties for an item

        Updates app properties for the specified item, including developer info, platform availability, release date, and website URLs.

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM [UPDATE]

        Args:
            item_id: Item identifier to update.
            namespace: Game namespace
            store_id: Store identifier where the item resides. Defaults to the published store.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items/{itemId}/app"
            )
            .with_bearer_token()
            .with_path_param("itemId", item_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FullAppInfo.from_dict)

    async def disable(
        self,
        *,
        item_id: str,
        store_id: str,
        body: ChangeStatusItemRequest | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[FullItemInfo]:
        """Disables an item in the store

        Disable an item. Other detail info: Returns: updated item

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM [UPDATE]

        Args:
            item_id: Item identifier to disable.
            namespace: Game namespace
            store_id: Store identifier where the item resides. Defaults to the published store.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items/{itemId}/disable"
            )
            .with_bearer_token()
            .with_path_param("itemId", item_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body) if body is not None else {})
        )
        builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FullItemInfo.from_dict)

    async def get_dynamic_data(
        self,
        *,
        item_id: str,
        namespace: str | None = None,
    ) -> Result[ItemDynamicDataInfo]:
        """Retrieves dynamic data for a published item

        Get item dynamic data for published item. Other detail info: Returns: item dynamic data

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM [READ]

        Args:
            item_id: Item identifier to retrieve dynamic data for.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items/{itemId}/dynamic"
            )
            .with_bearer_token()
            .with_path_param("itemId", item_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ItemDynamicDataInfo.from_dict)

    async def enable(
        self,
        *,
        item_id: str,
        store_id: str,
        namespace: str | None = None,
    ) -> Result[FullItemInfo]:
        """Enables an item in the store

        Enable an item. Other detail info: Returns: updated item

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM [UPDATE]

        Args:
            item_id: Item identifier to enable.
            namespace: Game namespace
            store_id: Store identifier where the item resides. Defaults to the published store.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items/{itemId}/enable"
            )
            .with_bearer_token()
            .with_path_param("itemId", item_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FullItemInfo.from_dict)

    async def add_feature(
        self,
        *,
        feature: str,
        item_id: str,
        store_id: str,
        namespace: str | None = None,
    ) -> Result[FullItemInfo]:
        """Adds a feature tag to an item

        Add a feature to an item. Other detail info: Returns: updated item

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM [UPDATE]

        Args:
            feature: Feature tag to add.
            item_id: Item identifier to add the feature to.
            namespace: Game namespace
            store_id: Store identifier where the item resides. Defaults to the published store.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items/{itemId}/features/{feature}"
            )
            .with_bearer_token()
            .with_path_param("feature", feature)
            .with_path_param("itemId", item_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FullItemInfo.from_dict)

    async def remove_feature(
        self,
        *,
        feature: str,
        item_id: str,
        store_id: str,
        namespace: str | None = None,
    ) -> Result[FullItemInfo]:
        """Removes a feature tag from an item

        Remove a feature from an item. Other detail info: Returns: updated item

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM [UPDATE]

        Args:
            feature: Feature tag to remove.
            item_id: Item identifier to remove the feature from.
            namespace: Game namespace
            store_id: Store identifier where the item resides. Defaults to the published store.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items/{itemId}/features/{feature}"
            )
            .with_bearer_token()
            .with_path_param("feature", feature)
            .with_path_param("itemId", item_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FullItemInfo.from_dict)

    async def get_locale(
        self,
        *,
        item_id: str,
        active_only: bool | None = None,
        language: str | None = None,
        populate_bundle: bool | None = None,
        region: str | None = None,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[PopulatedItemInfo]:
        """Retrieves an item in the specified locale

        Retrieves an item in the specified locale. Returns the default region item if the item does not exist in the requested region.

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM [READ]

        Args:
            item_id: Item identifier to retrieve.
            namespace: Game namespace
            active_only: Filters results to return only active items when set to true.
            language: BCP 47 language code for localization (e.g., en, fr, de).
            populate_bundle: Whether populate bundled items if it's a bundle
            region: Region code for item localization (e.g., US, EU).
            store_id: Store identifier to query. Defaults to the published store.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items/{itemId}/locale"
            )
            .with_bearer_token()
            .with_path_param("itemId", item_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        if language is not None:
            builder = builder.with_query_param("language", language)
        if populate_bundle is not None:
            builder = builder.with_query_param("populateBundle", populate_bundle)
        if region is not None:
            builder = builder.with_query_param("region", region)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PopulatedItemInfo.from_dict)

    async def update_purchase_condition(
        self,
        *,
        item_id: str,
        body: PurchaseConditionUpdate | dict[str, Any],
        store_id: str,
        namespace: str | None = None,
    ) -> Result[FullItemInfo]:
        """Updates the purchase condition for an item

        Updates the purchase eligibility condition for the specified item.

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM [UPDATE]

        Args:
            item_id: Item identifier to update.
            namespace: Game namespace
            store_id: Store identifier where the item resides. Defaults to the published store.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items/{itemId}/purchase/condition"
            )
            .with_bearer_token()
            .with_path_param("itemId", item_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FullItemInfo.from_dict)

    async def list_references(
        self,
        *,
        item_id: str,
        features_to_check: list[str] | None = None,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[ItemDependency]:
        """Retrieves references for an item

        Retrieves all references to the specified item across the store.

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM [READ]

        Args:
            item_id: Item identifier to retrieve references for.
            namespace: Game namespace
            features_to_check: Default is empty list
            store_id: Use published store id by default
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items/{itemId}/references"
            )
            .with_bearer_token()
            .with_path_param("itemId", item_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if features_to_check is not None:
            for item in features_to_check:
                builder = builder.with_query_param("featuresToCheck", item)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ItemDependency.from_dict)

    async def return_(
        self,
        *,
        item_id: str,
        body: ItemReturnRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Returns a purchased item and increments its available sale count

        Returns a published item that has a maxCount limit, increasing the available sale count. For internal service use only.

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM [UPDATE]

        Args:
            item_id: Item identifier to return.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/items/{itemId}/return"
            )
            .with_bearer_token()
            .with_path_param("itemId", item_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list(
        self,
        *,
        app_type: str | None = None,
        available_date: str | None = None,
        base_app_id: str | None = None,
        category_path: str | None = None,
        features: str | None = None,
        include_sub_category_item: bool | None = None,
        item_name: str | None = None,
        item_status: str | None = None,
        item_type: list[str] | None = None,
        keyword: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        region: str | None = None,
        search_by: str | None = None,
        section_exclusive: bool | None = None,
        sort_by: list[str] | None = None,
        store_id: str | None = None,
        tags: str | None = None,
        target_namespace: str | None = None,
        with_total: bool | None = None,
        namespace: str | None = None,
    ) -> Result[FullItemPagingResult]:
        """Queries items by criteria within a store

        Queries items by criteria within a store. For itemStatus: true returns only ACTIVE items, false returns only INACTIVE items, and omitting the parameter returns both. Returns paginated results using offset and limit.

        Required permission: ADMIN:NAMESPACE:{namespace}:ITEM [READ]

        Args:
            namespace: Game namespace
            app_type: App type to filter items by.
            available_date: Allowed format: \\d{4}-\\d{2}-\\d{2}T\\d{2}:\\d{2}:\\d{2}Z , filter date include(purchaseAt, expireAt)
            base_app_id: Base app ID to filter items by.
            category_path: Category path to filter items by.
            features: Comma-separated list of feature flags to filter items by.
            include_sub_category_item: Whether to include items from subcategories when filtering by category path; defaults to false.
            item_name: ItemName, fuzzy matching
            item_status: Item status to filter by (true = ACTIVE, false = INACTIVE).
            item_type: Item type to filter by.
            keyword: keyword matched against the field chosen by searchBy. For NAME, only the first 500 matches are paged
            limit: Number of results to return
            offset: Number of results to skip for pagination
            region: Exist in region
            search_by: field the keyword searches, ignored when keyword is not set: NAME (contains, case-insensitive, ranked by relevance), SKU (prefix, case-sensitive) or ITEM_ID (exact)
            section_exclusive: Whether to exclude items that belong exclusively to a section.
            sort_by: Default is name:asc,displayOrder:asc, allow values: [name, name:asc, name:desc, createdAt, createdAt:asc, createdAt:desc, updatedAt, updatedAt:asc, updatedAt:desc, displayOrder, displayOrder:asc, displayOrder:desc],and support sort group, eg: sortBy=name:asc,createdAt:desc. Make sure to always use more than one sort if the first sort is not an unique valuefor example, if you wish to sort by displayOrder, make sure to include other sort such as name or createdAt after the first sort, eg: displayOrder:asc,name:asc
            store_id: Store to query items from; defaults to the published store.
            tags: Comma-separated list of tags to filter items by.
            target_namespace: Namespace to search items in.
            with_total: Whether to include the total item count in the response.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/v2/admin/namespaces/{namespace}/items/byCriteria"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if app_type is not None:
            builder = builder.with_query_param("appType", app_type)
        if available_date is not None:
            builder = builder.with_query_param("availableDate", available_date)
        if base_app_id is not None:
            builder = builder.with_query_param("baseAppId", base_app_id)
        if category_path is not None:
            builder = builder.with_query_param("categoryPath", category_path)
        if features is not None:
            builder = builder.with_query_param("features", features)
        if include_sub_category_item is not None:
            builder = builder.with_query_param(
                "includeSubCategoryItem", include_sub_category_item
            )
        if item_name is not None:
            builder = builder.with_query_param("itemName", item_name)
        if item_status is not None:
            builder = builder.with_query_param("itemStatus", item_status)
        if item_type is not None:
            for item in item_type:
                builder = builder.with_query_param("itemType", item)
        if keyword is not None:
            builder = builder.with_query_param("keyword", keyword)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if region is not None:
            builder = builder.with_query_param("region", region)
        if search_by is not None:
            builder = builder.with_query_param("searchBy", search_by)
        if section_exclusive is not None:
            builder = builder.with_query_param("sectionExclusive", section_exclusive)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        if target_namespace is not None:
            builder = builder.with_query_param("targetNamespace", target_namespace)
        if with_total is not None:
            builder = builder.with_query_param("withTotal", with_total)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FullItemPagingResult.from_dict)
