# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelsCreateTagReq,
    ApimodelsCreateTagResp,
    ApimodelsListTagsResp,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class TagsResource:
    """Public tags endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsListTagsResp]:
        """Lists tags

        Lists tags in the namespace. The response uses the standard paginated format.

        Required permission: NAMESPACE:{namespace}:INVENTORY:TAG [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Field and direction used to sort the returned tags. Defaults to `createdAt`.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/inventory/v1/public/namespaces/{namespace}/tags"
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
        return parse(response.ok, ApimodelsListTagsResp.from_dict)


class AdminTagsResource:
    """Admin tags endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        owner: str | None = None,
        sort_by: str | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsListTagsResp]:
        """Lists tags

        Lists tags in the namespace. Results use standard offset-based pagination. You can filter them by owner.

        Required permission: ADMIN:NAMESPACE:{namespace}:INVENTORY:TAG [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            owner: Owner filter for the returned tags. Valid values are `SERVER` and `CLIENT`.
            sort_by: Sort order for the results. Valid values are `createdAt`, `createdAt:asc`, `createdAt:desc`, `name`, `name:asc`, and `name:desc`. Defaults to `createdAt`.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/tags"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if owner is not None:
            builder = builder.with_query_param("owner", owner)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsListTagsResp.from_dict)

    async def create(
        self,
        *,
        body: ApimodelsCreateTagReq | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsCreateTagResp]:
        """Creates a tag

        Creates a new tag in the namespace. The tag name must be unique within the namespace, and you can call this operation safely even if the tag already exists.

        Required permission: ADMIN:NAMESPACE:{namespace}:INVENTORY:TAG [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/tags"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsCreateTagResp.from_dict)

    async def delete(
        self,
        *,
        tag_name: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a tag

        Deletes the specified tag from the namespace. If the tag does not exist in the namespace, the operation returns `404 Not Found`.

        Required permission: ADMIN:NAMESPACE:{namespace}:INVENTORY:TAG [DELETE]

        Args:
            namespace: Game namespace
            tag_name: Name of the tag to delete.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/tags/{tagName}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("tagName", tag_name)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
