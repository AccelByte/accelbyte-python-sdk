# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelsAdminUpdateItemReq,
    ApimodelsBulkConsumeItemReq,
    ApimodelsBulkConsumeItemResp,
    ApimodelsBulkSaveItemResp,
    ApimodelsConsumeItemReq,
    ApimodelsItemResp,
    ApimodelsListItemResp,
    ApimodelsMoveItemsReq,
    ApimodelsMoveItemsResp,
    ApimodelsRemoveInventoryItemReq,
    ApimodelsSaveItemReq,
    ApimodelsSaveItemToInventoryReq,
    ApimodelsUpdateItemReq,
    ApimodelsUpdateItemResp,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class ItemsResource:
    """Public items endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def consume_my(
        self,
        *,
        inventory_id: str,
        body: ApimodelsConsumeItemReq | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsItemResp]:
        """Updates the current user's inventory by consuming an item

        Consumes an item from the current user's inventory. If the item type is `OPTIONBOX`, include the selected item ID in `options`.

        Required permission: NAMESPACE:{namespace}:INVENTORY:ITEM [UPDATE]
        Required client scope: social

        Args:
            inventory_id: Unique identifier for the inventory that contains the item to consume.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/inventory/v1/public/namespaces/{namespace}/users/me/inventories/{inventoryId}/consume"
            )
            .with_bearer_token()
            .with_path_param("inventoryId", inventory_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsItemResp.from_dict)

    async def list(
        self,
        *,
        inventory_id: str,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        source_item_id: str | None = None,
        tags: str | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsListItemResp]:
        """Lists items in the current user's inventory

        Lists items owned by the current user in the specified inventory. The response uses the standard paginated format.

        Required permission: NAMESPACE:{namespace}:INVENTORY:ITEM [READ]
        Required client scope: social

        Args:
            inventory_id: Unique identifier for the inventory whose items to list.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Field and direction used to sort the returned inventory items. Defaults to `createdAt`.
            source_item_id: Source item identifier filter for the returned inventory items.
            tags: Comma-separated tag filter for the returned inventory items.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/inventory/v1/public/namespaces/{namespace}/users/me/inventories/{inventoryId}/items"
            )
            .with_bearer_token()
            .with_path_param("inventoryId", inventory_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if source_item_id is not None:
            builder = builder.with_query_param("sourceItemId", source_item_id)
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsListItemResp.from_dict)

    async def bulk_update_my(
        self,
        *,
        inventory_id: str,
        body: list[ApimodelsUpdateItemReq] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[list[ApimodelsUpdateItemResp]]:
        """Updates items in the current user's inventory

        Updates one or more items in the current user's inventory in a single request.

        Required permission: NAMESPACE:{namespace}:INVENTORY:ITEM [UPDATE]
        Required client scope: social

        Args:
            inventory_id: Unique identifier for the inventory that contains the items to update.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/inventory/v1/public/namespaces/{namespace}/users/me/inventories/{inventoryId}/items"
            )
            .with_bearer_token()
            .with_path_param("inventoryId", inventory_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [ApimodelsUpdateItemResp.from_dict(x) for x in d]
        )

    async def bulk_remove_my(
        self,
        *,
        inventory_id: str,
        body: list[ApimodelsRemoveInventoryItemReq] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[list[ApimodelsUpdateItemResp]]:
        """Removes items from the current user's inventory

        Removes one or more items from the current user's inventory in a single request.

        Required permission: NAMESPACE:{namespace}:INVENTORY:ITEM [DELETE]
        Required client scope: social

        Args:
            inventory_id: Unique identifier for the inventory that contains the items to remove.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/inventory/v1/public/namespaces/{namespace}/users/me/inventories/{inventoryId}/items"
            )
            .with_bearer_token()
            .with_path_param("inventoryId", inventory_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [ApimodelsUpdateItemResp.from_dict(x) for x in d]
        )

    async def bulk_consume_my(
        self,
        *,
        inventory_id: str,
        body: list[ApimodelsBulkConsumeItemReq] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[list[ApimodelsBulkConsumeItemResp]]:
        """Consumes items from the current user's inventory

        Consumes one or more items from the current user's inventory in a single request. If an item's type is `OPTIONBOX`, include the selected item ID in that item's `options`. This operation is not atomic: each item is consumed independently, so partial success is expected, and items already consumed are not rolled back if another item in the same request fails. Do not retry the entire batch after a timeout or network error without first confirming item state, since already-consumed items would be consumed again. Request parsing and validation failures return HTTP 400 with a single error body before any item is processed; item-level failures (not found, forbidden, insufficient quantity, etc.) are instead reported per item inside the HTTP 200 response body's `errorDetails` field, so the documented HTTP 404 and 500 responses are not expected in practice for this operation. Each successful entry also includes `item`, the inventory item after consumption, with the same fields the single consume endpoint returns; its `qty` is the quantity left, which is 0 when the item was fully consumed and removed from the inventory. `item` is omitted for failed entries, and also when a retry with the same `transactionId` finds that the item was already fully consumed.

        Args:
            inventory_id: Unique identifier for the inventory that contains the items to consume.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/inventory/v1/public/namespaces/{namespace}/users/me/inventories/{inventoryId}/items/consume"
            )
            .with_bearer_token()
            .with_path_param("inventoryId", inventory_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ApimodelsBulkConsumeItemResp.from_dict(x) for x in d],
        )

    async def move_my(
        self,
        *,
        inventory_id: str,
        body: ApimodelsMoveItemsReq | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsMoveItemsResp]:
        """Moves items between the current user's inventories

        Moves items between inventories owned by the same user. For `ECOMMERCE` items, `qty` represents the entitlement `useCount`. For example, moving a quantity of 2 moves 2 units of the entitlement use count.

        Required permission: NAMESPACE:{namespace}:INVENTORY:ITEM [UPDATE]
        Required client scope: social

        Args:
            inventory_id: Unique identifier for the source inventory that contains the items to move.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/inventory/v1/public/namespaces/{namespace}/users/me/inventories/{inventoryId}/items/movement"
            )
            .with_bearer_token()
            .with_path_param("inventoryId", inventory_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsMoveItemsResp.from_dict)

    async def get(
        self,
        *,
        inventory_id: str,
        slot_id: str,
        source_item_id: str,
        namespace: str | None = None,
    ) -> Result[ApimodelsItemResp]:
        """Gets an item from the current user's inventory

        Retrieves details of a specific item in the current user's inventory.

        Required permission: NAMESPACE:{namespace}:INVENTORY:ITEM [UPDATE]
        Required client scope: social

        Args:
            inventory_id: Unique identifier for the inventory that contains the item.
            namespace: Game namespace
            slot_id: Unique identifier for the slot that contains the item.
            source_item_id: Unique identifier for the source item associated with the inventory item.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/inventory/v1/public/namespaces/{namespace}/users/me/inventories/{inventoryId}/slots/{slotId}/sourceItems/{sourceItemId}"
            )
            .with_bearer_token()
            .with_path_param("inventoryId", inventory_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("slotId", slot_id)
            .with_path_param("sourceItemId", source_item_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsItemResp.from_dict)


class AdminItemsResource:
    """Admin items endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        inventory_id: str,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        source_item_id: str | None = None,
        tags: str | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsListItemResp]:
        """Lists inventory items

        Lists items in the specified inventory. Results use standard offset-based pagination. You can filter them by source item and tags.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:INVENTORY:ITEM [READ]

        Args:
            inventory_id: Unique identifier for the inventory whose items to list.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Sort order for the results. Valid values are `createdAt`, `createdAt:asc`, `createdAt:desc`, `updatedAt`, `updatedAt:asc`, and `updatedAt:desc`. Defaults to `createdAt`.
            source_item_id: Source item identifier used to filter the returned inventory items.
            tags: Tag filter applied when listing inventory items.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/inventories/{inventoryId}/items"
            )
            .with_bearer_token()
            .with_path_param("inventoryId", inventory_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if source_item_id is not None:
            builder = builder.with_query_param("sourceItemId", source_item_id)
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsListItemResp.from_dict)

    async def get(
        self,
        *,
        inventory_id: str,
        slot_id: str,
        source_item_id: str,
        namespace: str | None = None,
    ) -> Result[ApimodelsItemResp]:
        """Retrieves an inventory item

        Retrieves the inventory item that matches the specified inventory, slot, and source item identifiers.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:INVENTORY:ITEM [READ]

        Args:
            inventory_id: Unique identifier for the inventory that contains the item.
            namespace: Game namespace
            slot_id: Unique identifier for the slot that contains the item.
            source_item_id: Unique identifier for the source item associated with the inventory item.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/inventories/{inventoryId}/slots/{slotId}/sourceItems/{sourceItemId}"
            )
            .with_bearer_token()
            .with_path_param("inventoryId", inventory_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("slotId", slot_id)
            .with_path_param("sourceItemId", source_item_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsItemResp.from_dict)

    async def consume_user(
        self,
        *,
        inventory_id: str,
        user_id: str,
        body: ApimodelsConsumeItemReq | dict[str, Any],
        date_range_validation: str | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsItemResp]:
        """Consumes an item from a user's inventory

        Consumes an item from the user's inventory. If the item type is `OPTIONBOX`, include the selected item ID in `options`.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:INVENTORY:ITEM [UPDATE]

        Args:
            inventory_id: Unique identifier for the inventory that contains the item to consume.
            namespace: Game namespace
            user_id: AccelByte user ID
            date_range_validation: Whether to check the item's date-range restrictions. Defaults to `false`.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/users/{userId}/inventories/{inventoryId}/consume"
            )
            .with_bearer_token()
            .with_path_param("inventoryId", inventory_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        if date_range_validation is not None:
            builder = builder.with_query_param(
                "dateRangeValidation", date_range_validation
            )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsItemResp.from_dict)

    async def bulk_update(
        self,
        *,
        inventory_id: str,
        user_id: str,
        body: list[ApimodelsAdminUpdateItemReq] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[list[ApimodelsUpdateItemResp]]:
        """Updates inventory items

        Updates items in the user's inventory in a single request. The operation creates referenced tags automatically when needed.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:INVENTORY:ITEM [UPDATE]

        Args:
            inventory_id: Unique identifier for the inventory that contains the items to update.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/users/{userId}/inventories/{inventoryId}/items"
            )
            .with_bearer_token()
            .with_path_param("inventoryId", inventory_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [ApimodelsUpdateItemResp.from_dict(x) for x in d]
        )

    async def add(
        self,
        *,
        inventory_id: str,
        user_id: str,
        body: ApimodelsSaveItemToInventoryReq | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsItemResp]:
        """Saves items to a specific inventory

        Saves items to a specific inventory for the user. For `ECOMMERCE` items, store-configured values can override fields such as `slotUsed`, `serverCustomAttributes`, `customAttributes`, and `type`, and the item's configured `useCount` multiplies the stored quantity. For `OTHER` items, you can define the item type directly in the request.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:INVENTORY:ITEM [CREATE]

        Args:
            inventory_id: Unique identifier for the inventory that will receive the saved items.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/users/{userId}/inventories/{inventoryId}/items"
            )
            .with_bearer_token()
            .with_path_param("inventoryId", inventory_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsItemResp.from_dict)

    async def bulk_remove(
        self,
        *,
        inventory_id: str,
        user_id: str,
        body: list[ApimodelsRemoveInventoryItemReq] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[list[ApimodelsUpdateItemResp]]:
        """Removes inventory items

        Removes items from the user's inventory in a single request.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:INVENTORY:ITEM [DELETE]

        Args:
            inventory_id: Unique identifier for the inventory that contains the items to remove.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/users/{userId}/inventories/{inventoryId}/items"
            )
            .with_bearer_token()
            .with_path_param("inventoryId", inventory_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [ApimodelsUpdateItemResp.from_dict(x) for x in d]
        )

    async def bulk_add(
        self,
        *,
        inventory_id: str,
        user_id: str,
        body: list[ApimodelsSaveItemToInventoryReq] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[list[ApimodelsBulkSaveItemResp]]:
        """Saves items to a specific inventory

        Saves items to a specific inventory for the user in one bulk request. For `ECOMMERCE` items, store-configured values can override fields such as `slotUsed`, `serverCustomAttributes`, `customAttributes`, and `type`, and the item's configured `useCount` multiplies the stored quantity. For `OTHER` items, you can define the item type directly in each request item. A single bulk request can save up to 10 items.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:INVENTORY:ITEM [CREATE]

        Args:
            inventory_id: Unique identifier for the inventory that will receive the saved items.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/users/{userId}/inventories/{inventoryId}/items/bulk"
            )
            .with_bearer_token()
            .with_path_param("inventoryId", inventory_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [ApimodelsBulkSaveItemResp.from_dict(x) for x in d]
        )

    async def bulk_consume(
        self,
        *,
        inventory_id: str,
        user_id: str,
        body: list[ApimodelsBulkConsumeItemReq] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[list[ApimodelsBulkConsumeItemResp]]:
        """Consumes items from a user's inventory

        Consumes one or more items from the user's inventory in a single request. If an item's type is `OPTIONBOX`, include the selected item ID in that item's `options`. This operation is not atomic: each item is consumed independently, so partial success is expected, and items already consumed are not rolled back if another item in the same request fails. Do not retry the entire batch after a timeout or network error without first confirming item state, since already-consumed items would be consumed again. Request parsing and validation failures return HTTP 400 with a single error body before any item is processed; item-level failures (not found, forbidden, insufficient quantity, etc.) are instead reported per item inside the HTTP 200 response body's `errorDetails` field, so the documented HTTP 404 and 500 responses are not expected in practice for this operation. Each successful entry also includes `item`, the inventory item after consumption, with the same fields the single consume endpoint returns; its `qty` is the quantity left, which is 0 when the item was fully consumed and removed from the inventory. `item` is omitted for failed entries, and also when a retry with the same `transactionId` finds that the item was already fully consumed.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:INVENTORY:ITEM [UPDATE]

        Args:
            inventory_id: Unique identifier for the inventory that contains the items to consume.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/users/{userId}/inventories/{inventoryId}/items/consume"
            )
            .with_bearer_token()
            .with_path_param("inventoryId", inventory_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ApimodelsBulkConsumeItemResp.from_dict(x) for x in d],
        )

    async def add_user(
        self,
        *,
        user_id: str,
        body: ApimodelsSaveItemReq | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsItemResp]:
        """Saves an item to the user's inventory

        Saves an item to the user's inventory using the provided `inventoryConfigurationCode`. If the user does not already have an inventory for that configuration, the service creates one. If the item already exists, the quantity increases. When an inventory is full, the service checks the user's other inventories in creation order for an available slot. For `ECOMMERCE` items, store-configured values can override fields such as `slotUsed`, `serverCustomAttributes`, `customAttributes`, and `type`, and the item's configured `useCount` multiplies the stored quantity.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:INVENTORY:ITEM [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/users/{userId}/items"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsItemResp.from_dict)

    async def bulk_add_user(
        self,
        *,
        user_id: str,
        body: list[ApimodelsSaveItemReq] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[list[ApimodelsBulkSaveItemResp]]:
        """Saves items to the user's inventory

        Saves items to the user's inventory in a bulk request using the provided `inventoryConfigurationCode` values. If the user does not already have an inventory for a configuration, the service creates one. If an item already exists, the quantity increases. When an inventory is full, the service checks the user's other inventories in creation order for an available slot. For `ECOMMERCE` items, store-configured values can override fields such as `slotUsed`, `serverCustomAttributes`, `customAttributes`, and `type`, and the item's configured `useCount` multiplies the stored quantity. A single bulk request can save up to 10 items.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:INVENTORY:ITEM [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/users/{userId}/items/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [ApimodelsBulkSaveItemResp.from_dict(x) for x in d]
        )

    async def sync_entitlements(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates inventory from user entitlements

        Synchronizes entitlements from the e-commerce service into the user's inventory for items that do not already exist there. The operation skips existing inventory items.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:INVENTORY:ITEM [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/users/{userId}/items/entitlements/sync"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
