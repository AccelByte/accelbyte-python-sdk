# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsPaginatedTagResponse,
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
        name: str | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedTagResponse]:
        """Lists tags

        Lists achievement tags in the namespace. Supports offset-based pagination with the `limit` and `offset` query parameters.

        Required permission: NAMESPACE:{namespace}:ACHIEVEMENT [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
            limit: Number of results to return
            name: Tag name filter.
            offset: Number of results to skip for pagination
            sort_by: Sort field and direction. Default: `name:asc`. Valid values: `name`, `name:asc`, `name:desc`, `createdAt`, `createdAt:asc`, `createdAt:desc`.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/achievement/v1/public/namespaces/{namespace}/tags"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if name is not None:
            builder = builder.with_query_param("name", name)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedTagResponse.from_dict)


class AdminTagsResource:
    """Admin tags endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        limit: int | None = None,
        name: str | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedTagResponse]:
        """Lists tags

        Lists achievement tags in the namespace. Supports offset-based pagination with the `limit` and `offset` query parameters.

        Required permission: ADMIN:NAMESPACE:{namespace}:ACHIEVEMENT [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
            limit: Number of results to return
            name: Tag name filter.
            offset: Number of results to skip for pagination
            sort_by: Sort field and direction. Default: `name:asc`. Valid values: `name`, `name:asc`, `name:desc`, `createdAt`, `createdAt:asc`, `createdAt:desc`.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/achievement/v1/admin/namespaces/{namespace}/tags"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if name is not None:
            builder = builder.with_query_param("name", name)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedTagResponse.from_dict)
