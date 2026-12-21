# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    RestapiActionAPIRequest,
    RestapiActionAPIResponse,
    RestapiActionListAPIResponse,
    RestapiExtensionCategoryAPIRequest,
    RestapiExtensionCategoryAPIResponse,
    RestapiExtensionCategoryListAPIResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminExtensionsResource:
    """Admin extensions endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_actions(self) -> Result[RestapiActionListAPIResponse]:
        """Retrieves all auto moderation actions

        Returns all auto moderation actions available in the system.

        Required permission: ADMIN:REPORTINGCONFIG [READ]
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/reporting/v1/admin/extensionActions")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RestapiActionListAPIResponse.from_dict)

    async def create_action(
        self,
        *,
        body: RestapiActionAPIRequest | dict[str, Any],
    ) -> Result[RestapiActionAPIResponse]:
        """Creates an auto moderation action

        Creates a new auto moderation action in the system.

        Required permission: ADMIN:REPORTINGCONFIG [CREATE]
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/reporting/v1/admin/extensionActions")
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RestapiActionAPIResponse.from_dict)

    async def list_categories(
        self,
        *,
        order: str | None = None,
        sort_by: str | None = None,
    ) -> Result[RestapiExtensionCategoryListAPIResponse]:
        """Retrieves all extension categories

        Returns all extension categories, optionally filtered by name.

        Required permission: ADMIN:REPORTINGCONFIG [READ]

        Args:
            order: Sort order for results. Valid values: asc or desc. Defaults to asc.
            sort_by: Sort field for results. Valid values: extensionCategory or extensionCategoryName. Defaults to extensionCategory.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url() + "/reporting/v1/admin/extensionCategories"
            )
            .with_bearer_token()
        )
        if order is not None:
            builder = builder.with_query_param("order", order)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RestapiExtensionCategoryListAPIResponse.from_dict)

    async def create_category(
        self,
        *,
        body: RestapiExtensionCategoryAPIRequest | dict[str, Any],
    ) -> Result[RestapiExtensionCategoryAPIResponse]:
        """Creates an extension category

        Creates a new extension category in the system.

        Required permission: ADMIN:REPORTINGCONFIG [CREATE]
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url() + "/reporting/v1/admin/extensionCategories"
            )
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RestapiExtensionCategoryAPIResponse.from_dict)
