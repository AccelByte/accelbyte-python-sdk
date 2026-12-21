# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.file_part import FilePart
from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    AdyenConfig,
    AliPayConfig,
    CheckoutConfig,
    NeonPayConfig,
    PaymentDomainWhitelistConfigEdit,
    PaymentDomainWhitelistConfigInfo,
    PaymentMerchantConfigInfo,
    PaymentProviderConfigEdit,
    PaymentProviderConfigInfo,
    PaymentProviderConfigPagingSlicedResult,
    PaymentTaxConfigEdit,
    PaymentTaxConfigInfo,
    PayPalConfig,
    StripeConfig,
    TestResult,
    WxPayConfigRequest,
    XsollaConfig,
    XsollaPaywallConfigRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminPaymentConfigResource:
    """Admin payment-config endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_domain_allow_list(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[PaymentDomainWhitelistConfigInfo]:
        """Retrieves the payment domain whitelist config for a namespace

        [Not supported yet in AGS Shared Cloud] Get payment domain whitelist config by namespace. Other detail info: Returns: payment domain whitelist config info

        Required permission: ADMIN:PAYMENT:CONFIG [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/payment/config/domains"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentDomainWhitelistConfigInfo.from_dict)

    async def update_domain_allow_list(
        self,
        *,
        body: PaymentDomainWhitelistConfigEdit | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[PaymentDomainWhitelistConfigInfo]:
        """Updates the payment domain whitelist config for a namespace

        [Not supported yet in AGS Shared Cloud] Updates the payment domain whitelist for a namespace. Domains must include the protocol (http/https), but validation checks only the host portion of the URL.

        Required permission: ADMIN:PAYMENT:CONFIG [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/payment/config/domains"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentDomainWhitelistConfigInfo.from_dict)

    async def check_adyen(
        self,
        *,
        body: AdyenConfig | dict[str, Any],
        sandbox: bool | None = None,
    ) -> Result[TestResult]:
        """Tests the Adyen payment provider configuration

        [Not supported yet in AGS Shared Cloud] Tests the Adyen configuration. Required fields: apiKey, merchantAccount. Optional fields: notificationHmacKey, notificationUsername, notificationPassword, liveEndpointUrlPrefix, allowedPaymentMethods, blockedPaymentMethods, settings.

        Required permission: ADMIN:PAYMENT:CONFIG [UPDATE]

        Args:
            sandbox: When true, tests against the Adyen sandbox environment instead of production.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/merchant/adyenconfig/test"
            )
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        if sandbox is not None:
            builder = builder.with_query_param("sandbox", sandbox)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TestResult.from_dict)

    async def check_alipay(
        self,
        *,
        body: AliPayConfig | dict[str, Any],
        sandbox: bool | None = None,
    ) -> Result[TestResult]:
        """Tests the Alipay payment provider configuration

        [Not supported yet in AGS Shared Cloud] Test AliPay configuration.Reference: Alipay Document. Other detail info: Returns: test result

        Required permission: ADMIN:PAYMENT:CONFIG [UPDATE]

        Args:
            sandbox: When true, tests against the Alipay sandbox environment instead of production.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/merchant/alipayconfig/test"
            )
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        if sandbox is not None:
            builder = builder.with_query_param("sandbox", sandbox)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TestResult.from_dict)

    async def check_checkout(
        self,
        *,
        body: CheckoutConfig | dict[str, Any],
        sandbox: bool | None = None,
    ) -> Result[TestResult]:
        """Tests the Checkout.com payment provider configuration

        [Not supported yet in AGS Shared Cloud] Tests the Checkout.com configuration. Required fields: publicKey, secretKey.

        Required permission: ADMIN:PAYMENT:CONFIG [UPDATE]

        Args:
            sandbox: When true, tests against the Checkout.com sandbox environment instead of production.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/merchant/checkoutconfig/test"
            )
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        if sandbox is not None:
            builder = builder.with_query_param("sandbox", sandbox)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TestResult.from_dict)

    async def get_matched_merchant(
        self,
        *,
        namespace: str | None = None,
        region: str | None = None,
    ) -> Result[PaymentMerchantConfigInfo]:
        """Retrieves the matched payment merchant configuration for a region

        [Not supported yet in AGS Shared Cloud] Debug matched payment merchant config. Other detail info: Returns: payment merchant config info

        Required permission: ADMIN:PAYMENT:CONFIG [READ]

        Args:
            namespace: Game namespace
            region: Region code to match the payment merchant configuration against.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/merchant/matched"
            )
            .with_bearer_token()
        )
        if namespace is not None:
            builder = builder.with_query_param("namespace", namespace)
        if region is not None:
            builder = builder.with_query_param("region", region)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentMerchantConfigInfo.from_dict)

    async def check_neonpay(
        self,
        *,
        body: NeonPayConfig | dict[str, Any],
        sandbox: bool | None = None,
    ) -> Result[TestResult]:
        """Tests the Neon Pay payment provider configuration

        [Not supported yet in AGS Shared Cloud] Tests the Neon Pay configuration. Required fields: apiKey, webhookSecretKey.

        Required permission: ADMIN:PAYMENT:CONFIG [UPDATE]

        Args:
            sandbox: When true, tests against the Neon Pay sandbox environment instead of production.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/merchant/neonpayconfig/test"
            )
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        if sandbox is not None:
            builder = builder.with_query_param("sandbox", sandbox)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TestResult.from_dict)

    async def check_paypal(
        self,
        *,
        body: PayPalConfig | dict[str, Any],
        sandbox: bool | None = None,
    ) -> Result[TestResult]:
        """Tests the PayPal payment provider configuration

        [Not supported yet in AGS Shared Cloud] Tests the PayPal configuration. Required fields: clientID, clientSecret. Optional fields: webHookId.

        Required permission: ADMIN:PAYMENT:CONFIG [UPDATE]

        Args:
            sandbox: When true, tests against the PayPal sandbox environment instead of production.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/merchant/paypalconfig/test"
            )
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        if sandbox is not None:
            builder = builder.with_query_param("sandbox", sandbox)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TestResult.from_dict)

    async def check_stripe(
        self,
        *,
        body: StripeConfig | dict[str, Any],
        sandbox: bool | None = None,
    ) -> Result[TestResult]:
        """Tests the Stripe payment provider configuration

        [Not supported yet in AGS Shared Cloud] Tests the Stripe configuration. Required fields: secretKey, allowedPaymentMethodTypes. Optional fields: publishableKey, webhookSecret.

        Required permission: ADMIN:PAYMENT:CONFIG [UPDATE]

        Args:
            sandbox: When true, tests against the Stripe sandbox environment instead of production.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/merchant/stripeconfig/test"
            )
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        if sandbox is not None:
            builder = builder.with_query_param("sandbox", sandbox)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TestResult.from_dict)

    async def check_wxpay(
        self,
        *,
        body: WxPayConfigRequest | dict[str, Any],
    ) -> Result[TestResult]:
        """Tests the WxPay payment provider configuration

        [Not supported yet in AGS Shared Cloud] Tests the WxPay payment provider configuration.

        Required permission: ADMIN:PAYMENT:CONFIG [UPDATE]
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/merchant/wxpayconfig/test"
            )
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TestResult.from_dict)

    async def check_xsolla(
        self,
        *,
        body: XsollaConfig | dict[str, Any],
    ) -> Result[TestResult]:
        """Tests the Xsolla payment provider configuration

        [Not supported yet in AGS Shared Cloud] Tests the Xsolla payment configuration. Required fields: merchantId, projectId, apiKey. Optional: projectSecretKey.

        Required permission: ADMIN:PAYMENT:CONFIG [UPDATE]
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/merchant/xsollaconfig/test"
            )
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TestResult.from_dict)

    async def get_merchant(
        self,
        *,
        id_: str,
    ) -> Result[PaymentMerchantConfigInfo]:
        """Retrieves a payment merchant configuration

        [Not supported yet in AGS Shared Cloud] Get payment merchant config by id. Other detail info: Returns: payment merchant config info

        Required permission: ADMIN:PAYMENT:CONFIG [READ]

        Args:
            id_: Payment merchant configuration identifier.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/merchant/{id}"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentMerchantConfigInfo.from_dict)

    async def update_adyen(
        self,
        *,
        id_: str,
        body: AdyenConfig | dict[str, Any],
        sandbox: bool | None = None,
        validate: bool | None = None,
    ) -> Result[PaymentMerchantConfigInfo]:
        """Updates the Adyen configuration for a payment merchant

        [Not supported yet in AGS Shared Cloud] Update adyen config. Other detail info: Returns: updated payment merchant config

        Required permission: ADMIN:PAYMENT:CONFIG [UPDATE]

        Args:
            id_: Payment merchant configuration identifier.
            sandbox: When true, targets the Adyen sandbox environment instead of production.
            validate: When true, validates the configuration before saving.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/merchant/{id}/adyenconfig"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
            .with_json_body(to_json(body))
        )
        if sandbox is not None:
            builder = builder.with_query_param("sandbox", sandbox)
        if validate is not None:
            builder = builder.with_query_param("validate", validate)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentMerchantConfigInfo.from_dict)

    async def check_adyen_by_id(
        self,
        *,
        id_: str,
        sandbox: bool | None = None,
    ) -> Result[TestResult]:
        """Tests the Adyen configuration for a payment merchant

        [Not supported yet in AGS Shared Cloud] Test adyen configuration in payment merchant config. Other detail info: Returns: test adyen config

        Required permission: ADMIN:PAYMENT:CONFIG [READ]

        Args:
            id_: Payment merchant configuration identifier.
            sandbox: When true, tests against the Adyen sandbox environment instead of production.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/merchant/{id}/adyenconfig/test"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
        )
        if sandbox is not None:
            builder = builder.with_query_param("sandbox", sandbox)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TestResult.from_dict)

    async def update_alipay(
        self,
        *,
        id_: str,
        body: AliPayConfig | dict[str, Any],
        sandbox: bool | None = None,
        validate: bool | None = None,
    ) -> Result[PaymentMerchantConfigInfo]:
        """Updates the Alipay configuration for a payment merchant

        [Not supported yet in AGS Shared Cloud] Update alipay configuration. Other detail info: Returns: updated payment merchant config

        Required permission: ADMIN:PAYMENT:CONFIG [UPDATE]

        Args:
            id_: Payment merchant configuration identifier.
            sandbox: When true, targets the Alipay sandbox environment instead of production.
            validate: When true, validates the configuration before saving.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/merchant/{id}/alipayconfig"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
            .with_json_body(to_json(body))
        )
        if sandbox is not None:
            builder = builder.with_query_param("sandbox", sandbox)
        if validate is not None:
            builder = builder.with_query_param("validate", validate)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentMerchantConfigInfo.from_dict)

    async def check_alipay_by_id(
        self,
        *,
        id_: str,
        sandbox: bool | None = None,
    ) -> Result[TestResult]:
        """Tests the Alipay configuration for a payment merchant

        [Not supported yet in AGS Shared Cloud] Test AliPay configuration in payment merchant config. Reference: Alipay Document. Other detail info: Returns: test alipay config

        Required permission: ADMIN:PAYMENT:CONFIG [READ]

        Args:
            id_: Payment merchant configuration identifier.
            sandbox: When true, tests against the Alipay sandbox environment instead of production.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/merchant/{id}/alipayconfig/test"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
        )
        if sandbox is not None:
            builder = builder.with_query_param("sandbox", sandbox)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TestResult.from_dict)

    async def update_checkout(
        self,
        *,
        id_: str,
        body: CheckoutConfig | dict[str, Any],
        sandbox: bool | None = None,
        validate: bool | None = None,
    ) -> Result[PaymentMerchantConfigInfo]:
        """Updates the Checkout.com configuration for a payment merchant

        [Not supported yet in AGS Shared Cloud] Update checkout.com config. Other detail info: Returns: updated payment merchant config

        Required permission: ADMIN:PAYMENT:CONFIG [UPDATE]

        Args:
            id_: Payment merchant configuration identifier.
            sandbox: When true, targets the Checkout.com sandbox environment instead of production.
            validate: When true, validates the configuration before saving.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/merchant/{id}/checkoutconfig"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
            .with_json_body(to_json(body))
        )
        if sandbox is not None:
            builder = builder.with_query_param("sandbox", sandbox)
        if validate is not None:
            builder = builder.with_query_param("validate", validate)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentMerchantConfigInfo.from_dict)

    async def check_checkout_by_id(
        self,
        *,
        id_: str,
        sandbox: bool | None = None,
    ) -> Result[TestResult]:
        """Tests the Checkout.com configuration for a payment merchant

        [Not supported yet in AGS Shared Cloud] Test checkout.com configuration in payment merchant config. Other detail info: Returns: test result

        Required permission: ADMIN:PAYMENT:CONFIG [READ]

        Args:
            id_: Payment merchant configuration identifier.
            sandbox: When true, tests against the Checkout.com sandbox environment instead of production.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/merchant/{id}/checkoutconfig/test"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
        )
        if sandbox is not None:
            builder = builder.with_query_param("sandbox", sandbox)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TestResult.from_dict)

    async def update_neonpay(
        self,
        *,
        id_: str,
        body: NeonPayConfig | dict[str, Any],
        sandbox: bool | None = None,
        validate: bool | None = None,
    ) -> Result[PaymentMerchantConfigInfo]:
        """Updates the Neon Pay configuration for a payment merchant

        [Not supported yet in AGS Shared Cloud] Update Neon Pay config. Other detail info: Returns: updated payment merchant config

        Required permission: ADMIN:PAYMENT:CONFIG [UPDATE]

        Args:
            id_: Payment merchant configuration identifier.
            sandbox: When true, targets the Neon Pay sandbox environment instead of production.
            validate: When true, validates the configuration before saving.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/merchant/{id}/neonpayconfig"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
            .with_json_body(to_json(body))
        )
        if sandbox is not None:
            builder = builder.with_query_param("sandbox", sandbox)
        if validate is not None:
            builder = builder.with_query_param("validate", validate)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentMerchantConfigInfo.from_dict)

    async def check_neonpay_by_id(
        self,
        *,
        id_: str,
        sandbox: bool | None = None,
    ) -> Result[TestResult]:
        """Tests the Neon Pay configuration for a payment merchant

        [Not supported yet in AGS Shared Cloud] Test Neon Pay configuration in payment merchant config. Other detail info: Returns: test result

        Required permission: ADMIN:PAYMENT:CONFIG [READ]

        Args:
            id_: Payment merchant configuration identifier.
            sandbox: When true, tests against the Neon Pay sandbox environment instead of production.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/merchant/{id}/neonpayconfig/test"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
        )
        if sandbox is not None:
            builder = builder.with_query_param("sandbox", sandbox)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TestResult.from_dict)

    async def update_paypal(
        self,
        *,
        id_: str,
        body: PayPalConfig | dict[str, Any],
        sandbox: bool | None = None,
        validate: bool | None = None,
    ) -> Result[PaymentMerchantConfigInfo]:
        """Updates the PayPal configuration for a payment merchant

        [Not supported yet in AGS Shared Cloud] Update PayPal config. Other detail info: Returns: updated payment merchant config

        Required permission: ADMIN:PAYMENT:CONFIG [UPDATE]

        Args:
            id_: Payment merchant configuration identifier.
            sandbox: When true, targets the PayPal sandbox environment instead of production.
            validate: When true, validates the configuration before saving.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/merchant/{id}/paypalconfig"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
            .with_json_body(to_json(body))
        )
        if sandbox is not None:
            builder = builder.with_query_param("sandbox", sandbox)
        if validate is not None:
            builder = builder.with_query_param("validate", validate)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentMerchantConfigInfo.from_dict)

    async def check_paypal_by_id(
        self,
        *,
        id_: str,
        sandbox: bool | None = None,
    ) -> Result[TestResult]:
        """Tests the PayPal configuration for a payment merchant

        [Not supported yet in AGS Shared Cloud] Test PayPal configuration in payment merchant config. Other detail info: Returns: test result

        Required permission: ADMIN:PAYMENT:CONFIG [READ]

        Args:
            id_: Payment merchant configuration identifier.
            sandbox: When true, tests against the PayPal sandbox environment instead of production.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/merchant/{id}/paypalconfig/test"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
        )
        if sandbox is not None:
            builder = builder.with_query_param("sandbox", sandbox)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TestResult.from_dict)

    async def update_stripe(
        self,
        *,
        id_: str,
        body: StripeConfig | dict[str, Any],
        sandbox: bool | None = None,
        validate: bool | None = None,
    ) -> Result[PaymentMerchantConfigInfo]:
        """Updates the Stripe configuration for a payment merchant

        [Not supported yet in AGS Shared Cloud] Update stripe config. Other detail info: Returns: updated payment merchant config

        Required permission: ADMIN:PAYMENT:CONFIG [UPDATE]

        Args:
            id_: Payment merchant configuration identifier.
            sandbox: When true, targets the Stripe sandbox environment instead of production.
            validate: When true, validates the configuration before saving.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/merchant/{id}/stripeconfig"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
            .with_json_body(to_json(body))
        )
        if sandbox is not None:
            builder = builder.with_query_param("sandbox", sandbox)
        if validate is not None:
            builder = builder.with_query_param("validate", validate)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentMerchantConfigInfo.from_dict)

    async def check_stripe_by_id(
        self,
        *,
        id_: str,
        sandbox: bool | None = None,
    ) -> Result[TestResult]:
        """Tests the Stripe configuration for a payment merchant

        [Not supported yet in AGS Shared Cloud] Test stripe configuration in payment merchant config. Other detail info: Returns: test adyen config

        Required permission: ADMIN:PAYMENT:CONFIG [READ]

        Args:
            id_: Payment merchant configuration identifier.
            sandbox: When true, tests against the Stripe sandbox environment instead of production.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/merchant/{id}/stripeconfig/test"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
        )
        if sandbox is not None:
            builder = builder.with_query_param("sandbox", sandbox)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TestResult.from_dict)

    async def update_wxpay(
        self,
        *,
        id_: str,
        body: WxPayConfigRequest | dict[str, Any],
        validate: bool | None = None,
    ) -> Result[PaymentMerchantConfigInfo]:
        """Updates the WxPay configuration for a payment merchant

        [Not supported yet in AGS Shared Cloud] Update wxpay configuration. Other detail info: Returns: updated payment merchant config

        Required permission: ADMIN:PAYMENT:CONFIG [UPDATE]

        Args:
            id_: Payment merchant configuration identifier.
            validate: When true, validates the configuration before saving.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/merchant/{id}/wxpayconfig"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
            .with_json_body(to_json(body))
        )
        if validate is not None:
            builder = builder.with_query_param("validate", validate)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentMerchantConfigInfo.from_dict)

    async def update_wxpay_certificate(
        self,
        *,
        id_: str,
        file: FilePart | None = None,
    ) -> Result[PaymentMerchantConfigInfo]:
        """Uploads the WxPay certificate file for a payment merchant

        [Not supported yet in AGS Shared Cloud] Upload wxpay cert file. Other detail info: Returns: updated payment merchant config

        Required permission: ADMIN:PAYMENT:CONFIG [UPDATE]

        Args:
            id_: Payment merchant configuration identifier.
            file: WxPay certificate file to upload.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/merchant/{id}/wxpayconfig/cert"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
        )
        if file is not None:
            builder = builder.with_multipart_file("file", file)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentMerchantConfigInfo.from_dict)

    async def check_wxpay_by_id(
        self,
        *,
        id_: str,
    ) -> Result[TestResult]:
        """Tests the WxPay configuration for a payment merchant

        [Not supported yet in AGS Shared Cloud] Tests the WxPay configuration for the specified payment merchant.

        Required permission: ADMIN:PAYMENT:CONFIG [READ]

        Args:
            id_: Payment merchant configuration identifier.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/merchant/{id}/wxpayconfig/test"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TestResult.from_dict)

    async def update_xsolla(
        self,
        *,
        id_: str,
        body: XsollaConfig | dict[str, Any],
        validate: bool | None = None,
    ) -> Result[PaymentMerchantConfigInfo]:
        """Updates the Xsolla configuration for a payment merchant

        [Not supported yet in AGS Shared Cloud] Update xsolla configuration. Reference: Xsolla Document. Other detail info: Returns: updated payment merchant config

        Required permission: ADMIN:PAYMENT:CONFIG [UPDATE]

        Args:
            id_: Payment merchant configuration identifier.
            validate: When true, validates the configuration before saving.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/merchant/{id}/xsollaconfig"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
            .with_json_body(to_json(body))
        )
        if validate is not None:
            builder = builder.with_query_param("validate", validate)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentMerchantConfigInfo.from_dict)

    async def check_xsolla_by_id(
        self,
        *,
        id_: str,
    ) -> Result[TestResult]:
        """Tests the Xsolla configuration for a payment merchant

        [Not supported yet in AGS Shared Cloud] Test xsolla configuration in payment merchant config. Reference: Xsolla Document. Other detail info: Returns: test xsolla config

        Required permission: ADMIN:PAYMENT:CONFIG [READ]

        Args:
            id_: Payment merchant configuration identifier.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/merchant/{id}/xsollaconfig/test"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TestResult.from_dict)

    async def update_xsolla_ui(
        self,
        *,
        id_: str,
        body: XsollaPaywallConfigRequest | dict[str, Any],
    ) -> Result[PaymentMerchantConfigInfo]:
        """Updates the Xsolla UI configuration for a payment merchant

        [Not supported yet in AGS Shared Cloud] Update xsolla UI configuration.Reference: Xsolla Document. Other detail info: Returns: updated payment merchant config

        Required permission: ADMIN:PAYMENT:CONFIG [UPDATE]

        Args:
            id_: Payment merchant configuration identifier.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/merchant/{id}/xsollauiconfig"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentMerchantConfigInfo.from_dict)

    async def list_providers(
        self,
        *,
        limit: int | None = None,
        namespace: str | None = None,
        offset: int | None = None,
        region: str | None = None,
    ) -> Result[PaymentProviderConfigPagingSlicedResult]:
        """Queries payment provider configurations

        [Not supported yet in AGS Shared Cloud] Queries payment provider configurations. Returns paginated results using offset and limit.

        Required permission: ADMIN:PAYMENT:CONFIG [READ]

        Args:
            limit: Number of results to return
            namespace: Game namespace
            offset: Number of results to skip for pagination
            region: Region code to filter configurations by.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url() + "/platform/admin/payment/config/provider"
            )
            .with_bearer_token()
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if namespace is not None:
            builder = builder.with_query_param("namespace", namespace)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if region is not None:
            builder = builder.with_query_param("region", region)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentProviderConfigPagingSlicedResult.from_dict)

    async def create_provider(
        self,
        *,
        body: PaymentProviderConfigEdit | dict[str, Any],
    ) -> Result[PaymentProviderConfigInfo]:
        """Creates a payment provider configuration

        [Not supported yet in AGS Shared Cloud] Creates a payment provider configuration for a namespace and region. Provider priority order: exact namespace+region match, then namespace-only match, then region-only match, then wildcard match.

        Required permission: ADMIN:PAYMENT:CONFIG [CREATE]
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url() + "/platform/admin/payment/config/provider"
            )
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentProviderConfigInfo.from_dict)

    async def list_aggregate_providers(self) -> Result[list[str]]:
        """Retrieves available aggregate payment providers

        [Not supported yet in AGS Shared Cloud] Retrieves available aggregate payment providers such as XSOLLA and ADYEN.

        Required permission: ADMIN:PAYMENT:CONFIG [READ]
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/provider/aggregate"
            )
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def get_matched_provider(
        self,
        *,
        namespace: str | None = None,
        region: str | None = None,
    ) -> Result[PaymentProviderConfigInfo]:
        """Retrieves the matched payment provider configuration for a namespace and region

        [Not supported yet in AGS Shared Cloud] Debug matched payment provider config. Other detail info: Returns: payment provider config

        Required permission: ADMIN:PAYMENT:CONFIG [READ]

        Args:
            namespace: Game namespace
            region: Region code to match the payment provider configuration against.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/provider/matched"
            )
            .with_bearer_token()
        )
        if namespace is not None:
            builder = builder.with_query_param("namespace", namespace)
        if region is not None:
            builder = builder.with_query_param("region", region)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentProviderConfigInfo.from_dict)

    async def list_special_providers(self) -> Result[list[str]]:
        """Retrieves available special payment providers

        [Not supported yet in AGS Shared Cloud] Get special payment providers, such as ALIPAY, WXPAY. Other detail info: Returns: payment provider list

        Required permission: ADMIN:PAYMENT:CONFIG [READ]
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/provider/special"
            )
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def update_provider(
        self,
        *,
        id_: str,
        body: PaymentProviderConfigEdit | dict[str, Any],
    ) -> Result[PaymentProviderConfigInfo]:
        """Updates a payment provider configuration

        [Not supported yet in AGS Shared Cloud] Updates a payment provider configuration.

        Required permission: ADMIN:PAYMENT:CONFIG [UPDATE]

        Args:
            id_: Payment provider configuration identifier.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/provider/{id}"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentProviderConfigInfo.from_dict)

    async def delete_provider(
        self,
        *,
        id_: str,
    ) -> Result[None]:
        """Deletes a payment provider configuration

        [Not supported yet in AGS Shared Cloud] Delete payment provider config. Other detail info: Returns: payment provider config

        Required permission: ADMIN:PAYMENT:CONFIG [DELETE]

        Args:
            id_: Payment provider configuration identifier.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/platform/admin/payment/config/provider/{id}"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_tax(self) -> Result[PaymentTaxConfigInfo]:
        """Retrieves the global payment tax configuration

        [Not supported yet in AGS Shared Cloud] Get payment global tax config. Other detail info: Returns: payment provider list

        Required permission: ADMIN:PAYMENT:CONFIG [READ]
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/platform/admin/payment/config/tax")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentTaxConfigInfo.from_dict)

    async def update_tax(
        self,
        *,
        body: PaymentTaxConfigEdit | dict[str, Any],
    ) -> Result[PaymentTaxConfigInfo]:
        """Updates the global payment tax configuration

        [Not supported yet in AGS Shared Cloud] Updates the payment tax configuration for the namespace.

        Required permission: ADMIN:PAYMENT:CONFIG [UPDATE]
        """
        builder = (
            self._sdk.raw()
            .put(self._sdk.config.base_url() + "/platform/admin/payment/config/tax")
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentTaxConfigInfo.from_dict)
