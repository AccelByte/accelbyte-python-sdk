# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelsCreateInventoryConfigurationReq,
    ApimodelsInventoryConfigurationReq,
    ApimodelsInventoryConfigurationResp,
    ApimodelsListInventoryConfigurationsResp,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class InventoryDefinitionsResource:
    """Public inventory-definitions endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        code: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsListInventoryConfigurationsResp]:
        """Lists inventory configurations

        Lists inventory configurations in the namespace. The response uses the standard paginated format.

        Required permission: NAMESPACE:{namespace}:INVENTORY:CONFIGURATION [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
            code: Will partially match inventoryConfigurationCode
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Field and direction used to sort the returned inventory configurations. Defaults to `createdAt`.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/inventory/v1/public/namespaces/{namespace}/inventoryConfigurations"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if code is not None:
            builder = builder.with_query_param("code", code)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsListInventoryConfigurationsResp.from_dict)


class AdminInventoryDefinitionsResource:
    """Admin inventory-definitions endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        code: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsListInventoryConfigurationsResp]:
        """Lists inventory configurations

        Lists inventory configurations in the namespace. Results use standard offset-based pagination. You can filter them by configuration code.

        Required permission: ADMIN:NAMESPACE:{namespace}:INVENTORY:CONFIGURATION [READ]

        Args:
            namespace: Game namespace
            code: Configuration code filter. Matches inventory configurations whose code contains the provided value.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Sort order for the results. Valid values are `code`, `code:asc`, `code:desc`, `createdAt`, `createdAt:asc`, `createdAt:desc`, `updatedAt`, `updatedAt:asc`, and `updatedAt:desc`. Defaults to `createdAt`.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/inventoryConfigurations"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if code is not None:
            builder = builder.with_query_param("code", code)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsListInventoryConfigurationsResp.from_dict)

    async def create(
        self,
        *,
        body: ApimodelsCreateInventoryConfigurationReq | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsInventoryConfigurationResp]:
        """Creates an inventory configuration

        Creates an inventory configuration in the namespace. Each namespace can have only one configuration with a given code.

        Required permission: ADMIN:NAMESPACE:{namespace}:INVENTORY:CONFIGURATION [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/inventoryConfigurations"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsInventoryConfigurationResp.from_dict)

    async def get(
        self,
        *,
        inventory_configuration_id: str,
        namespace: str | None = None,
    ) -> Result[ApimodelsInventoryConfigurationResp]:
        """Retrieves an inventory configuration

        Retrieves the specified inventory configuration in the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:INVENTORY:CONFIGURATION [READ]

        Args:
            inventory_configuration_id: Unique identifier for the inventory configuration to retrieve.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/inventoryConfigurations/{inventoryConfigurationId}"
            )
            .with_bearer_token()
            .with_path_param("inventoryConfigurationId", inventory_configuration_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsInventoryConfigurationResp.from_dict)

    async def update(
        self,
        *,
        inventory_configuration_id: str,
        body: ApimodelsInventoryConfigurationReq | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsInventoryConfigurationResp]:
        """Updates an inventory configuration

        Updates an inventory configuration in the namespace. Each namespace can have only one configuration with a given code.

        Required permission: ADMIN:NAMESPACE:{namespace}:INVENTORY:CONFIGURATION [UPDATE]

        Args:
            inventory_configuration_id: Unique identifier for the inventory configuration to update.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/inventoryConfigurations/{inventoryConfigurationId}"
            )
            .with_bearer_token()
            .with_path_param("inventoryConfigurationId", inventory_configuration_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsInventoryConfigurationResp.from_dict)

    async def delete(
        self,
        *,
        inventory_configuration_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes an inventory configuration

        Deletes an inventory configuration from the namespace. You cannot delete a configuration while any inventory still references it, such as when its status is `TIED`.

        Required permission: ADMIN:NAMESPACE:{namespace}:INVENTORY:CONFIGURATION [DELETE]

        Args:
            inventory_configuration_id: Unique identifier for the inventory configuration to delete.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/inventoryConfigurations/{inventoryConfigurationId}"
            )
            .with_bearer_token()
            .with_path_param("inventoryConfigurationId", inventory_configuration_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
