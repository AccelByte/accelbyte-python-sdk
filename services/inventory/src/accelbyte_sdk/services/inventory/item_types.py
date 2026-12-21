# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelsCreateItemTypeReq,
    ApimodelsCreateItemTypeResp,
    ApimodelsListItemTypesResp,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class ItemTypesResource:
    """Public item-types endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsListItemTypesResp]:
        """Lists item types

        Lists item types in the namespace. The response uses the standard paginated format.

        Required permission: NAMESPACE:{namespace}:INVENTORY:ITEMTYPE [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Field and direction used to sort the returned item types. Defaults to `createdAt`.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/inventory/v1/public/namespaces/{namespace}/itemtypes"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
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
        return parse(response.ok, ApimodelsListItemTypesResp.from_dict)


class AdminItemTypesResource:
    """Admin item-types endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsListItemTypesResp]:
        """Lists item types

        Lists item types in the namespace. Results use standard offset-based pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:INVENTORY:ITEMTYPE [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Sort order for the results. Valid values are `createdAt`, `createdAt:asc`, `createdAt:desc`, `name`, `name:asc`, and `name:desc`. Defaults to `createdAt`.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/itemtypes"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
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
        return parse(response.ok, ApimodelsListItemTypesResp.from_dict)

    async def create(
        self,
        *,
        body: ApimodelsCreateItemTypeReq | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsCreateItemTypeResp]:
        """Creates an item type

        Creates a new item type in the namespace. The item type name must be unique within the namespace, and you can call this operation safely even if the item type already exists.

        Required permission: ADMIN:NAMESPACE:{namespace}:INVENTORY:ITEMTYPE [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/itemtypes"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsCreateItemTypeResp.from_dict)

    async def delete(
        self,
        *,
        item_type_name: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes an item type

        Deletes the specified item type from the namespace. If the item type does not exist in the namespace, the operation returns `404 Not Found`.

        Required permission: ADMIN:NAMESPACE:{namespace}:INVENTORY:ITEMTYPE [DELETE]

        Args:
            item_type_name: Name of the item type to delete.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/itemtypes/{itemTypeName}"
            )
            .with_bearer_token()
            .with_path_param("itemTypeName", item_type_name)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
