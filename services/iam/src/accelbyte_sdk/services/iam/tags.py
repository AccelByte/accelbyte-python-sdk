# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    AccountcommonTagResponse,
    AccountcommonTagsGetResponse,
    ModelTagCreateRequest,
    ModelTagUpdateRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminTagsResource:
    """Admin tags endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        tag_name: str | None = None,
        namespace: str | None = None,
    ) -> Result[AccountcommonTagsGetResponse]:
        """Queries account identifier tags

        Retrieves account identifier tags for the namespace. Filter results by tag name using partial matching. Supports offset-based pagination using the limit and offset parameters.

        Required permission: ADMIN:NAMESPACE:{namespace}:ACCOUNT:TAGS [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            tag_name: Tag name to filter by. Supports partial matching.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/tags"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if tag_name is not None:
            builder = builder.with_query_param("tagName", tag_name)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AccountcommonTagsGetResponse.from_dict)

    async def create(
        self,
        *,
        body: ModelTagCreateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[AccountcommonTagResponse]:
        """Creates an account identifier tag

        Creates a new account identifier tag for identifying and categorizing user accounts.

        Required permission: ADMIN:NAMESPACE:{namespace}:ACCOUNT:TAGS [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/tags"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AccountcommonTagResponse.from_dict)

    async def update(
        self,
        *,
        tag_id: str,
        body: ModelTagUpdateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[AccountcommonTagResponse]:
        """Updates an account identifier tag

        Updates the details of the specified account identifier tag.

        Required permission: ADMIN:NAMESPACE:{namespace}:ACCOUNT:TAGS [UPDATE]

        Args:
            namespace: Game namespace
            tag_id: Tag ID, should follow UUID version 4 without hyphen
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/tags/{tagId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("tagId", tag_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AccountcommonTagResponse.from_dict)

    async def delete(
        self,
        *,
        tag_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes an account identifier tag

        Deletes the specified account identifier tag.

        Required permission: ADMIN:NAMESPACE:{namespace}:ACCOUNT:TAGS [DELETE]

        Args:
            namespace: Game namespace
            tag_id: Tag ID, should follow UUID version 4 without hyphen
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/tags/{tagId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("tagId", tag_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
