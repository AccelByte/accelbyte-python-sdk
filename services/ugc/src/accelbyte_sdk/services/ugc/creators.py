# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsCreatorResponse,
    ModelsPaginatedCreatorOverviewResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class CreatorsResource:
    """Public creators endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def search(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        orderby: str | None = None,
        sortby: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedCreatorOverviewResponse]:
        """Searches for creators in a namespace

        Searches for creators in the namespace. Use `limit` and `offset` to paginate results.

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            orderby: Sorting order: asc, desc. default=desc
            sortby: Sorting criteria: followCount, totalLikedContent. default=object id
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/users"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if orderby is not None:
            builder = builder.with_query_param("orderby", orderby)
        if sortby is not None:
            builder = builder.with_query_param("sortby", sortby)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedCreatorOverviewResponse.from_dict)

    async def get(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsCreatorResponse]:
        """Retrieves stats for a creator including likes, followers, and following counts

        Public user can access without token or if token specified, requires valid user token

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/users/{userId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreatorResponse.from_dict)
