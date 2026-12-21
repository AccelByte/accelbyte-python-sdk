# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelsCreateInventoryReq,
    ApimodelsDeleteInventoryReq,
    ApimodelsInventoryResp,
    ApimodelsListInventoryResp,
    ApimodelsPurchaseValidationReq,
    ApimodelsUpdateInventoryReq,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class InventoriesResource:
    """Public inventories endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        inventory_configuration_code: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsListInventoryResp]:
        """Lists the current user's inventories

        Lists the current user's inventories in the namespace. The response uses the standard paginated format.

        Required permission: NAMESPACE:{namespace}:INVENTORY [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
            inventory_configuration_code: Inventory configuration code filter for the returned inventories.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Field and direction used to sort the returned inventories. Defaults to `createdAt`.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/inventory/v1/public/namespaces/{namespace}/users/me/inventories"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if inventory_configuration_code is not None:
            builder = builder.with_query_param(
                "inventoryConfigurationCode", inventory_configuration_code
            )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsListInventoryResp.from_dict)


class AdminInventoriesResource:
    """Admin inventories endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        inventory_configuration_code: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsListInventoryResp]:
        """Lists inventories

        Lists inventories in the namespace. Results use standard offset-based pagination. You can filter them by inventory configuration, user, and sort order.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:INVENTORY [READ]

        Args:
            namespace: Game namespace
            inventory_configuration_code: Inventory configuration code used to filter the returned inventories.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Sort order for the results. Valid values are `createdAt`, `createdAt:asc`, `createdAt:desc`, `inventoryConfigurationCode`, `inventoryConfigurationCode:asc`, `inventoryConfigurationCode:desc`, `updatedAt`, `updatedAt:asc`, and `updatedAt:desc`. Defaults to `createdAt`.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/inventories"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if inventory_configuration_code is not None:
            builder = builder.with_query_param(
                "inventoryConfigurationCode", inventory_configuration_code
            )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if user_id is not None:
            builder = builder.with_query_param("userId", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsListInventoryResp.from_dict)

    async def create(
        self,
        *,
        body: ApimodelsCreateInventoryReq | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsInventoryResp]:
        """Creates an inventory

        Creates an inventory for a user in the namespace. The referenced inventory configuration must already exist and sets the initial slot and upgrade-slot limits for the new inventory. You can update those limits later with the inventory update operation.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:INVENTORY [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/inventories"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsInventoryResp.from_dict)

    async def get(
        self,
        *,
        inventory_id: str,
        namespace: str | None = None,
    ) -> Result[ApimodelsInventoryResp]:
        """Retrieves an inventory

        Retrieves inventory details for the specified inventory in the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:INVENTORY [READ]

        Args:
            inventory_id: Unique identifier for the inventory to retrieve.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/inventories/{inventoryId}"
            )
            .with_bearer_token()
            .with_path_param("inventoryId", inventory_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsInventoryResp.from_dict)

    async def update(
        self,
        *,
        inventory_id: str,
        body: ApimodelsUpdateInventoryReq | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsInventoryResp]:
        """Updates an inventory

        Updates the slot capacity for an inventory. Positive `incMaxSlots` values increase the current slot limit, and negative values reduce it. You cannot switch between limited and unlimited slots through this operation.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:INVENTORY [UPDATE]

        Args:
            inventory_id: Unique identifier for the inventory to update.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/inventories/{inventoryId}"
            )
            .with_bearer_token()
            .with_path_param("inventoryId", inventory_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsInventoryResp.from_dict)

    async def delete(
        self,
        *,
        inventory_id: str,
        body: ApimodelsDeleteInventoryReq | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes an inventory

        Deletes an inventory from the namespace. Remove all items from the inventory before calling this operation.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:INVENTORY [DELETE]

        Args:
            inventory_id: Unique identifier for the inventory to delete.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/inventories/{inventoryId}"
            )
            .with_bearer_token()
            .with_path_param("inventoryId", inventory_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update_user(
        self,
        *,
        inventory_configuration_code: str,
        user_id: str,
        body: ApimodelsUpdateInventoryReq | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[list[ApimodelsInventoryResp]]:
        """Updates user inventories by inventory configuration code

        Updates the user's inventories that use the specified inventory configuration code. Positive values increase `maxSlots`, negative values decrease it, and you cannot switch between limited and unlimited slot modes with this update.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:INVENTORY [UPDATE]

        Args:
            inventory_configuration_code: Inventory configuration code shared by the user's inventories to update.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/users/{userId}/inventoryConfigurations/{inventoryConfigurationCode}/inventories"
            )
            .with_bearer_token()
            .with_path_param("inventoryConfigurationCode", inventory_configuration_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [ApimodelsInventoryResp.from_dict(x) for x in d]
        )

    async def check_purchasable(
        self,
        *,
        user_id: str,
        body: ApimodelsPurchaseValidationReq | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Checks user inventory capacity for an e-commerce order

        Checks whether the user's inventory has enough capacity for the requested e-commerce item order.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:INVENTORY [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/users/{userId}/purchaseable"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
