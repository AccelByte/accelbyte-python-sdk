# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    PaymentMethod,
    PaymentOrderDetails,
    PaymentOrderPaidResult,
    PaymentProcessResult,
    PaymentToken,
    PaymentURL,
    PaymentURLCreate,
    TaxResult,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class PaymentStationResource:
    """Public payment-station endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_url(
        self,
        *,
        body: PaymentURLCreate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[PaymentURL]:
        """Retrieves a payment URL for a payment order

        [Not supported yet in AGS Shared Cloud] Retrieves a payment URL for a payment order. For Neon Pay, the neonPayConfig field sets separate success and cancel URLs; if absent, returnUrl applies to both.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/payment/link"
            )
            .with_basic_auth()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentURL.from_dict)

    async def get_methods(
        self,
        *,
        payment_order_no: str,
        namespace: str | None = None,
    ) -> Result[list[PaymentMethod]]:
        """Retrieves available payment methods for a payment order

        [Not supported yet in AGS Shared Cloud] Get payment methods. Other detail info: Returns: Payment method list

        Args:
            namespace: Game namespace
            payment_order_no: Payment order number to retrieve methods for.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/payment/methods"
            )
            .with_basic_auth()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("paymentOrderNo", payment_order_no)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [PaymentMethod.from_dict(x) for x in d])

    async def get_unpaid(
        self,
        *,
        payment_order_no: str,
        namespace: str | None = None,
    ) -> Result[PaymentOrderDetails]:
        """Retrieves payment order information

        [Not supported yet in AGS Shared Cloud] Get payment order info. Other detail info: Returns: Payment order details

        Args:
            namespace: Game namespace
            payment_order_no: Payment order number.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/payment/orders/{paymentOrderNo}/info"
            )
            .with_basic_auth()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("paymentOrderNo", payment_order_no)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentOrderDetails.from_dict)

    async def pay(
        self,
        *,
        payment_order_no: str,
        body: PaymentToken | dict[str, Any],
        payment_provider: str | None = None,
        zip_code: str | None = None,
        namespace: str | None = None,
    ) -> Result[PaymentProcessResult]:
        """Submits payment for a payment order

        [Not supported yet in AGS Shared Cloud] Do payment(For now, this only support checkout.com). Other detail info: Returns: Payment process result

        Args:
            namespace: Game namespace
            payment_order_no: Payment order number to pay.
            payment_provider: Payment provider to use for the transaction.
            zip_code: Billing ZIP code, used for tax calculation.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/payment/orders/{paymentOrderNo}/pay"
            )
            .with_basic_auth()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("paymentOrderNo", payment_order_no)
            .with_json_body(to_json(body))
        )
        if payment_provider is not None:
            builder = builder.with_query_param("paymentProvider", payment_provider)
        if zip_code is not None:
            builder = builder.with_query_param("zipCode", zip_code)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentProcessResult.from_dict)

    async def check_paid(
        self,
        *,
        payment_order_no: str,
        namespace: str | None = None,
    ) -> Result[PaymentOrderPaidResult]:
        """Checks the paid status of a payment order

        [Not supported yet in AGS Shared Cloud] Check payment order paid status. Other detail info: Returns: Payment order paid result

        Args:
            namespace: Game namespace
            payment_order_no: Payment order number.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/payment/orders/{paymentOrderNo}/status"
            )
            .with_basic_auth()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("paymentOrderNo", payment_order_no)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentOrderPaidResult.from_dict)

    async def get_public_config(
        self,
        *,
        payment_provider: str,
        region: str,
        sandbox: bool | None = None,
        namespace: str | None = None,
    ) -> Result[dict[str, Any]]:
        """Retrieves the public configuration for a payment provider

        [Not supported yet in AGS Shared Cloud] Get payment provider public config, at current only Strip provide public config. Other detail info: Returns: Public config

        Args:
            namespace: Game namespace
            sandbox: When true, returns the sandbox environment configuration.
            payment_provider: Payment provider to retrieve the public configuration for.
            region: Region code for retrieving region-specific public configuration.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/payment/publicconfig"
            )
            .with_basic_auth()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if sandbox is not None:
            builder = builder.with_query_param("sandbox", sandbox)
        builder = builder.with_query_param("paymentProvider", payment_provider)
        builder = builder.with_query_param("region", region)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def get_qr_code(
        self,
        *,
        code: str,
        namespace: str | None = None,
    ) -> Result[bytes]:
        """Retrieves a QR code for a payment

        [Not supported yet in AGS Shared Cloud] Get qrcode. Other detail info: Returns: QRCode image stream

        Args:
            namespace: Game namespace
            code: QR code value from the payment provider.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/payment/qrcode"
            )
            .with_basic_auth()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("code", code)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def normalized_return_url(
        self,
        *,
        order_no: str,
        payment_order_no: str,
        payment_provider: str,
        return_url: str,
        payer_id: str | None = None,
        foreinginvoice: str | None = None,
        invoice_id: str | None = None,
        payload: str | None = None,
        redirect_result: str | None = None,
        result_code: str | None = None,
        session_id: str | None = None,
        status: str | None = None,
        token: str | None = None,
        type_: str | None = None,
        user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Normalizes a payment provider return URL after payment

        [Not supported yet in AGS Shared Cloud] Normalizes the return URL after a payment provider redirect. Payment status values: DONE (payment completed), CANCELLED (cancelled before completion), PENDING (awaiting completion). Redirects to the configured return URL with payment result parameters appended.

        Args:
            namespace: Game namespace
            payer_id: PayPal payer id
            foreinginvoice: Alipay foreign invoice reference.
            invoice_id: Alipay invoice identifier.
            payload: Adyen redirect session data for checkout sdk
            redirect_result: Adyen redirect session data for drop in
            result_code: Adyen redirect resultCode from checkout sdk
            session_id: Adyen redirect session Id for drop in
            status: Paypal and xsolla will return this
            token: PayPal token
            type_: Payment result type from the payment provider.
            user_id: User identifier from the payment provider.
            order_no: Platform order no
            payment_order_no: Platform payment order no
            payment_provider: Platform payment provider
            return_url: URL to redirect to after payment processing.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/payment/returnurl"
            )
            .with_basic_auth()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if payer_id is not None:
            builder = builder.with_query_param("PayerID", payer_id)
        if foreinginvoice is not None:
            builder = builder.with_query_param("foreinginvoice", foreinginvoice)
        if invoice_id is not None:
            builder = builder.with_query_param("invoice_id", invoice_id)
        if payload is not None:
            builder = builder.with_query_param("payload", payload)
        if redirect_result is not None:
            builder = builder.with_query_param("redirectResult", redirect_result)
        if result_code is not None:
            builder = builder.with_query_param("resultCode", result_code)
        if session_id is not None:
            builder = builder.with_query_param("sessionId", session_id)
        if status is not None:
            builder = builder.with_query_param("status", status)
        if token is not None:
            builder = builder.with_query_param("token", token)
        if type_ is not None:
            builder = builder.with_query_param("type", type_)
        if user_id is not None:
            builder = builder.with_query_param("user_id", user_id)
        builder = builder.with_query_param("orderNo", order_no)
        builder = builder.with_query_param("paymentOrderNo", payment_order_no)
        builder = builder.with_query_param("paymentProvider", payment_provider)
        builder = builder.with_query_param("returnUrl", return_url)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_tax(
        self,
        *,
        payment_order_no: str,
        payment_provider: str,
        zip_code: str | None = None,
        namespace: str | None = None,
    ) -> Result[TaxResult]:
        """Retrieves the tax calculation result for a payment order

        [Not supported yet in AGS Shared Cloud] Check and get a payment order's should pay tax. Other detail info: Returns: tax result

        Args:
            namespace: Game namespace
            zip_code: Billing ZIP code for tax calculation.
            payment_order_no: Payment order number to calculate tax for.
            payment_provider: Payment provider to use for tax calculation.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/payment/tax"
            )
            .with_basic_auth()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if zip_code is not None:
            builder = builder.with_query_param("zipCode", zip_code)
        builder = builder.with_query_param("paymentOrderNo", payment_order_no)
        builder = builder.with_query_param("paymentProvider", payment_provider)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TaxResult.from_dict)
