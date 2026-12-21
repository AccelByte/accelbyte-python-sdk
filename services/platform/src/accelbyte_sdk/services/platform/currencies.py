# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    CurrencyConfig,
    CurrencyCreate,
    CurrencyInfo,
    CurrencySummary,
    CurrencyUpdate,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class CurrenciesResource:
    """Public currencies endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        currency_type: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[CurrencyInfo]]:
        """Lists available currencies

        List currencies of a namespace. Other detail info: Returns: Currency List

        Args:
            namespace: Game namespace
            currency_type: Filters results by currency type (e.g., REAL or VIRTUAL).
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/currencies"
            )
            .with_basic_auth()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if currency_type is not None:
            builder = builder.with_query_param("currencyType", currency_type)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [CurrencyInfo.from_dict(x) for x in d])


class AdminCurrenciesResource:
    """Admin currencies endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        currency_type: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[CurrencyInfo]]:
        """Lists currencies

        List currencies of a namespace. Other detail info: Returns: Currency List

        Required permission: ADMIN:NAMESPACE:{namespace}:CURRENCY [READ]

        Args:
            namespace: Game namespace
            currency_type: Currency type to filter by. Valid values: REAL (real money), VIRTUAL (in-game currency).
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/currencies"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if currency_type is not None:
            builder = builder.with_query_param("currencyType", currency_type)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [CurrencyInfo.from_dict(x) for x in d])

    async def create(
        self,
        *,
        body: CurrencyCreate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[CurrencyInfo]:
        """Creates a currency

        Create a currency. Other detail info: Returns: created currency

        Required permission: ADMIN:NAMESPACE:{namespace}:CURRENCY [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/currencies"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, CurrencyInfo.from_dict)

    async def update(
        self,
        *,
        currency_code: str,
        body: CurrencyUpdate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[CurrencyInfo]:
        """Updates a currency

        Update a currency by currency code. Other detail info: Returns: updated currency

        Required permission: ADMIN:NAMESPACE:{namespace}:CURRENCY [UPDATE]

        Args:
            currency_code: Currency code identifying the currency to update.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/currencies/{currencyCode}"
            )
            .with_bearer_token()
            .with_path_param("currencyCode", currency_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, CurrencyInfo.from_dict)

    async def delete(
        self,
        *,
        currency_code: str,
        namespace: str | None = None,
    ) -> Result[CurrencyInfo]:
        """Deletes a currency

        Deletes a currency by its currency code.

        Required permission: ADMIN:NAMESPACE:{namespace}:CURRENCY [DELETE]

        Args:
            currency_code: Currency code identifying the currency to delete.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/currencies/{currencyCode}"
            )
            .with_bearer_token()
            .with_path_param("currencyCode", currency_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, CurrencyInfo.from_dict)

    async def get_config(
        self,
        *,
        currency_code: str,
        namespace: str | None = None,
    ) -> Result[CurrencyConfig]:
        """Retrieves the configuration for a specific currency

        [SERVICE COMMUNICATION ONLY] Get currency config by code. Other detail info: Returns: simplified Currency

        Required permission: ADMIN:NAMESPACE:{namespace}:CURRENCY [READ]

        Args:
            currency_code: Currency code identifying the currency whose configuration to retrieve.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/currencies/{currencyCode}/config"
            )
            .with_bearer_token()
            .with_path_param("currencyCode", currency_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, CurrencyConfig.from_dict)

    async def get_summary(
        self,
        *,
        currency_code: str,
        namespace: str | None = None,
    ) -> Result[CurrencySummary]:
        """Retrieves a summary of a specific currency

        Get currency summary by code. Other detail info: Returns: simplified Currency

        Required permission: ADMIN:NAMESPACE:{namespace}:CURRENCY [READ]

        Args:
            currency_code: Currency code identifying the currency to summarise.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/currencies/{currencyCode}/summary"
            )
            .with_bearer_token()
            .with_path_param("currencyCode", currency_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, CurrencySummary.from_dict)
