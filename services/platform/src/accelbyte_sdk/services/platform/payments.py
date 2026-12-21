# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ExternalPaymentOrderCreate,
    PaymentOrderCreateResult,
    PaymentOrderRefund,
    PaymentOrderRefundResult,
    PaymentOrderSyncResult,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminPaymentsResource:
    """Admin payments endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def create_platform_order(
        self,
        *,
        body: ExternalPaymentOrderCreate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[PaymentOrderCreateResult]:
        """Creates a payment order from a non-Justice service

        Creates a payment order from a non-Justice service such as a dedicated server. Returns the payment station URL. Intended for internal service communication only.

        Required permission: ADMIN:NAMESPACE:{namespace}:PAYMENT [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/payment/orders"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentOrderCreateResult.from_dict)

    async def refund_platform_order(
        self,
        *,
        payment_order_no: str,
        body: PaymentOrderRefund | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[PaymentOrderRefundResult]:
        """Refunds a payment order from a non-Justice service

        Refunds a payment order from a non-Justice service such as a dedicated server. REFUNDED status means the order is already refunded (wallet payments); REFUNDING status means a webhook notification fires once the refund completes (real currency). For internal service use only.

        Required permission: ADMIN:NAMESPACE:{namespace}:PAYMENT [UPDATE]

        Args:
            namespace: Game namespace
            payment_order_no: Payment order number to refund.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/payment/orders/{paymentOrderNo}/refund"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("paymentOrderNo", payment_order_no)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentOrderRefundResult.from_dict)

    async def sync_platform_orders(
        self,
        *,
        end: str,
        start: str,
        next_evaluated_key: str | None = None,
    ) -> Result[PaymentOrderSyncResult]:
        """Syncs payment orders within a time range

        [Not supported yet in AGS Shared Cloud] Sync payment orders. If response contains nextEvaluatedKey, please use it as query param in the next call to fetch the next batch, a batch has 1000 elements or less. Other detail info: Returns: sync payment orders

        Required permission: ADMIN:PAYMENT [READ]

        Args:
            next_evaluated_key: Pagination cursor from the previous response for fetching the next page.
            end: Exclude ISODateTimeFormat no millis like yyyy-MM-dd'T'HH:mm:ssZZ
            start: Include ISODateTimeFormat no millis like yyyy-MM-dd'T'HH:mm:ssZZ
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/platform/admin/payment/orders")
            .with_bearer_token()
        )
        if next_evaluated_key is not None:
            builder = builder.with_query_param("nextEvaluatedKey", next_evaluated_key)
        builder = builder.with_query_param("end", end)
        builder = builder.with_query_param("start", start)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentOrderSyncResult.from_dict)
