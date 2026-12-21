# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    BulkCreditRequest,
    BulkCreditResult,
    BulkDebitRequest,
    BulkDebitResult,
    CheckBalanceResponse,
    CreditRequest,
    CurrencyWallet,
    DebitByCurrencyCodeRequest,
    DebitByWalletPlatformRequest,
    PaymentRequest,
    PlatformWallet,
    PlatformWalletConfigInfo,
    PlatformWalletConfigUpdate,
    WalletConfigInfo,
    WalletConfigUpdate,
    WalletInfo,
    WalletTransactionPagingSlicedResult,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class WalletsResource:
    """Public wallets endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_my_by_currency(
        self,
        *,
        currency_code: str,
        namespace: str | None = None,
    ) -> Result[PlatformWallet]:
        """Retrieves the current user's wallet for a currency

        Retrieves the current user's wallet for the specified currency. The namespace can be the publisher namespace to retrieve the wallet in a publisher context.

        Required permission: NAMESPACE:{namespace}:WALLET [READ]

        Args:
            currency_code: Currency code of the wallet to retrieve.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/me/wallets/{currencyCode}"
            )
            .with_bearer_token()
            .with_path_param("currencyCode", currency_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PlatformWallet.from_dict)

    async def get(
        self,
        *,
        currency_code: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[PlatformWallet]:
        """Retrieves a wallet by currency code

        Get a wallet by currency code. Other detail info: Returns: wallet info

        Required permission: NAMESPACE:{namespace}:USER:{userId}:WALLET [READ]

        Args:
            currency_code: Currency code of the wallet.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/wallets/{currencyCode}"
            )
            .with_bearer_token()
            .with_path_param("currencyCode", currency_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PlatformWallet.from_dict)

    async def list_transactions(
        self,
        *,
        currency_code: str,
        user_id: str,
        balance_source: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[WalletTransactionPagingSlicedResult]:
        """Lists wallet transactions for a currency code

        Lists wallet transactions for a currency code, ordered by creation time descending. Returns paginated results using offset and limit.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:WALLET [READ]

        Args:
            currency_code: Currency code of the wallet.
            namespace: Game namespace
            user_id: AccelByte user ID
            balance_source: balanceSource
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/wallets/{currencyCode}/transactions"
            )
            .with_bearer_token()
            .with_path_param("currencyCode", currency_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if balance_source is not None:
            builder = builder.with_query_param("balanceSource", balance_source)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, WalletTransactionPagingSlicedResult.from_dict)


class AdminWalletsResource:
    """Admin wallets endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_platform_config(
        self,
        *,
        platform: str,
        namespace: str | None = None,
    ) -> Result[PlatformWalletConfigInfo]:
        """Retrieves the platform wallet config list

        Get platform wallet config list. Other detail info: Returns: wallet info

        Required permission: ADMIN:NAMESPACE:{namespace}:WALLET:CONFIG [READ]

        Args:
            namespace: Game namespace
            platform: Platform identifier.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/platforms/{platform}/wallet/config"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platform", platform)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PlatformWalletConfigInfo.from_dict)

    async def update_platform_config(
        self,
        *,
        platform: str,
        body: PlatformWalletConfigUpdate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[PlatformWalletConfigInfo]:
        """Updates the platform wallet config

        Update platform wallet config. Other detail info: Returns: platform wallet config

        Required permission: ADMIN:NAMESPACE:{namespace}:WALLET:CONFIG [UPDATE]

        Args:
            namespace: Game namespace
            platform: Platform identifier to update the config for.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/platforms/{platform}/wallet/config"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platform", platform)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PlatformWalletConfigInfo.from_dict)

    async def reset_platform_config(
        self,
        *,
        platform: str,
        namespace: str | None = None,
    ) -> Result[PlatformWalletConfigInfo]:
        """Resets the platform wallet config to defaults

        Reset platform wallet config to default config. Other detail info: Returns: platform wallet config

        Required permission: ADMIN:NAMESPACE:{namespace}:WALLET:CONFIG [UPDATE]

        Args:
            namespace: Game namespace
            platform: Platform identifier to reset the config for.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/platforms/{platform}/wallet/config/reset"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platform", platform)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PlatformWalletConfigInfo.from_dict)

    async def get_currency_summary(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[list[CurrencyWallet]]:
        """Retrieves currency wallet summary for a user

        Get user currency wallet summary. Other detail info: (READ) Returns: currency wallet summary

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:WALLET [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/wallets/currencies/summary"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [CurrencyWallet.from_dict(x) for x in d])

    async def debit_currency(
        self,
        *,
        currency_code: str,
        user_id: str,
        body: DebitByCurrencyCodeRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[WalletInfo]:
        """Debits a user wallet by currency code

        Debit a user wallet by currency code, default is debit system wallet.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:WALLET [UPDATE]

        Args:
            currency_code: Currency code of the wallet to debit.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/wallets/currencies/{currencyCode}/debit"
            )
            .with_bearer_token()
            .with_path_param("currencyCode", currency_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, WalletInfo.from_dict)

    async def list_transactions_by_currency(
        self,
        *,
        currency_code: str,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[WalletTransactionPagingSlicedResult]:
        """Lists currency transactions for a user

        Lists currency transactions for a user, ordered by creation time descending. Returns paginated results using offset and limit.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:WALLET [READ]

        Args:
            currency_code: Currency code to filter transactions by.
            namespace: Game namespace
            user_id: AccelByte user ID
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/wallets/currencies/{currencyCode}/transactions"
            )
            .with_bearer_token()
            .with_path_param("currencyCode", currency_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, WalletTransactionPagingSlicedResult.from_dict)

    async def get_balance(
        self,
        *,
        currency_code: str,
        user_id: str,
        body: DebitByWalletPlatformRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[CheckBalanceResponse]:
        """Checks if a user has sufficient wallet balance

        Checks if the user has enough balance based on the provided criteria. Other detail info: Returns: boolean value indicating if the user has enough balance

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:WALLET [READ]

        Args:
            currency_code: Currency code of the wallet to check.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/wallets/{currencyCode}/balanceCheck"
            )
            .with_bearer_token()
            .with_path_param("currencyCode", currency_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, CheckBalanceResponse.from_dict)

    async def credit(
        self,
        *,
        currency_code: str,
        user_id: str,
        body: CreditRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[WalletInfo]:
        """Credits a user wallet by currency code and balance origin

        Credit a user wallet by currency code and balance origin, if wallet not exists, it will create a new wallet. Other detail info: (UPDATE)

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:WALLET [UPDATE]

        Args:
            currency_code: Currency code of the wallet to credit.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/wallets/{currencyCode}/credit"
            )
            .with_bearer_token()
            .with_path_param("currencyCode", currency_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, WalletInfo.from_dict)

    async def debit_platform(
        self,
        *,
        currency_code: str,
        user_id: str,
        body: DebitByWalletPlatformRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[PlatformWallet]:
        """Debits a user wallet by currency code and client platform

        Debits a user's wallet by currency code and client platform. Metadata key names cannot start with '$' or contain '.'.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:WALLET [UPDATE]

        Args:
            currency_code: Currency code of the wallet to debit.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/wallets/{currencyCode}/debitByWalletPlatform"
            )
            .with_bearer_token()
            .with_path_param("currencyCode", currency_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PlatformWallet.from_dict)

    async def pay(
        self,
        *,
        currency_code: str,
        user_id: str,
        body: PaymentRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[PlatformWallet]:
        """Pays with a user wallet by currency code and client platform

        Pay with user wallet by currency code and client platform.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:WALLET [UPDATE]

        Args:
            currency_code: Currency code of the wallet to charge.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/wallets/{currencyCode}/payment"
            )
            .with_bearer_token()
            .with_path_param("currencyCode", currency_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PlatformWallet.from_dict)

    async def get_config(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[WalletConfigInfo]:
        """Retrieves the wallet configuration for a namespace

        Get wallet config

        Required permission: ADMIN:NAMESPACE:{namespace}:WALLET:CONFIG [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/wallet/config"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, WalletConfigInfo.from_dict)

    async def update_config(
        self,
        *,
        body: WalletConfigUpdate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[WalletConfigInfo]:
        """Updates the wallet configuration for a namespace

        Update wallet config of a namespace

        Required permission: ADMIN:NAMESPACE:{namespace}:WALLET:CONFIG [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/wallet/config"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, WalletConfigInfo.from_dict)

    async def bulk_credit(
        self,
        *,
        body: list[BulkCreditRequest] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[BulkCreditResult]:
        """Credits multiple users' wallets in bulk

        Credit different users' wallets. Other detail info: Returns: bulk credit result

        Required permission: ADMIN:NAMESPACE:{namespace}:WALLET [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/wallets/credit"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, BulkCreditResult.from_dict)

    async def bulk_debit(
        self,
        *,
        body: list[BulkDebitRequest] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[BulkDebitResult]:
        """Debits multiple users' wallets in bulk

        Debit different users' wallets. Other detail info: Returns: bulk credit result

        Required permission: ADMIN:NAMESPACE:{namespace}:WALLET [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/wallets/debit"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, BulkDebitResult.from_dict)
