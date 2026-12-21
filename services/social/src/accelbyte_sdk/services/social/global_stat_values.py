# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    GlobalStatItemInfo,
    GlobalStatItemPagingSlicedResult,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class GlobalStatValuesResource:
    """Public global-stat-values endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        stat_codes: str | None = None,
        namespace: str | None = None,
    ) -> Result[GlobalStatItemPagingSlicedResult]:
        """Lists global stat items

        Lists global stat items by pagination.

        Required permission: NAMESPACE:{namespace}:STATITEM [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            stat_codes: Comma separated stat codes
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/social/v1/public/namespaces/{namespace}/globalstatitems"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if stat_codes is not None:
            builder = builder.with_query_param("statCodes", stat_codes)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, GlobalStatItemPagingSlicedResult.from_dict)

    async def get(
        self,
        *,
        stat_code: str,
        namespace: str | None = None,
    ) -> Result[GlobalStatItemInfo]:
        """Retrieves a global stat item by stat code

        Retrieves a global stat item by its stat code.

        Required permission: NAMESPACE:{namespace}:STATITEM [READ]

        Args:
            namespace: Game namespace
            stat_code: The unique code identifying the global stat item.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/social/v1/public/namespaces/{namespace}/globalstatitems/{statCode}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("statCode", stat_code)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, GlobalStatItemInfo.from_dict)


class AdminGlobalStatValuesResource:
    """Admin global-stat-values endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        stat_codes: str | None = None,
        namespace: str | None = None,
    ) -> Result[GlobalStatItemPagingSlicedResult]:
        """Lists global stat items

        Lists global stat items by pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:STATITEM [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            stat_codes: Comma separated stat codes
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/globalstatitems"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if stat_codes is not None:
            builder = builder.with_query_param("statCodes", stat_codes)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, GlobalStatItemPagingSlicedResult.from_dict)

    async def get(
        self,
        *,
        stat_code: str,
        namespace: str | None = None,
    ) -> Result[GlobalStatItemInfo]:
        """Retrieves a global stat item by stat code

        Retrieves a global stat item by its stat code.

        Required permission: ADMIN:NAMESPACE:{namespace}:STATITEM [READ]

        Args:
            namespace: Game namespace
            stat_code: The unique code identifying the global stat item.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/globalstatitems/{statCode}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("statCode", stat_code)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, GlobalStatItemInfo.from_dict)
