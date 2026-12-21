# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelCountryBlacklistRequest,
    ModelCountryBlacklistResponse,
    ModelCountryResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class CountriesResource:
    """Public countries endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[list[ModelCountryResponse]]:
        """Retrieves the list of countries

        Public get country list, will filter out countries in black list

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/countries"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [ModelCountryResponse.from_dict(x) for x in d]
        )


class AdminCountriesResource:
    """Admin countries endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        filter_blacklist: bool | None = None,
        namespace: str | None = None,
    ) -> Result[list[ModelCountryResponse]]:
        """Lists available countries

        Admin get country list

        Args:
            namespace: Game namespace
            filter_blacklist: Filter black list
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/countries"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if filter_blacklist is not None:
            builder = builder.with_query_param("filterBlacklist", filter_blacklist)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [ModelCountryResponse.from_dict(x) for x in d]
        )

    async def get_deny_list(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ModelCountryBlacklistResponse]:
        """Retrieves the country blacklist

        Admin get country blacklist

        Required permission: ADMIN:NAMESPACE:{namespace}:MISC [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/countries/blacklist"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelCountryBlacklistResponse.from_dict)

    async def update_deny_list(
        self,
        *,
        body: ModelCountryBlacklistRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates the country blacklist

        Admin update country blacklist

        Required permission: ADMIN:NAMESPACE:{namespace}:MISC [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/countries/blacklist"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
