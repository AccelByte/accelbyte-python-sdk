# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsApproveStagingContentRequest,
    ModelsPaginatedListStagingContentResponse,
    ModelsStagingContentResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminStagingContentResource:
    """Admin staging-content endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        status: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedListStagingContentResponse]:
        """Lists staging content pending approval

        Lists staging content that requires admin approval. Supports offset-based pagination using the offset and limit parameters.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Sort query result available value: - createdTime - createdTime:desc - createdTime:asc - updatedTime - updatedTime:desc - updatedTime:asc
            status: Filter by content status [*PENDING*, *REJECTED*]
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/staging-contents"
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
        if status is not None:
            builder = builder.with_query_param("status", status)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedListStagingContentResponse.from_dict)

    async def get(
        self,
        *,
        content_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsStagingContentResponse]:
        """Retrieves a staging content entry by ID

        Get staging content by ID

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [READ]

        Args:
            content_id: Unique identifier for the staging content.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/staging-contents/{contentId}"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsStagingContentResponse.from_dict)

    async def approve(
        self,
        *,
        content_id: str,
        body: ModelsApproveStagingContentRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsStagingContentResponse]:
        """Approves or rejects a staging content entry

        Approves or rejects a staging content entry. Approved content is visible to all players; rejected content remains in the staging area.

        Required permission: ADMIN:NAMESPACE:{namespace}:CONTENT:APPROVAL [CREATE]

        Args:
            content_id: Unique identifier for the staging content.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/staging-contents/{contentId}/approve"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsStagingContentResponse.from_dict)

    async def list_user(
        self,
        *,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        status: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedListStagingContentResponse]:
        """Lists staging content for a user pending approval

        Lists a user's staging content that requires admin approval. Supports offset-based pagination using the offset and limit parameters.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Sort query result available value: - createdTime - createdTime:desc - createdTime:asc - updatedTime - updatedTime:desc - updatedTime:asc
            status: Filter by content status [*PENDING*, *REJECTED*]
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/users/{userId}/staging-contents"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if status is not None:
            builder = builder.with_query_param("status", status)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedListStagingContentResponse.from_dict)
