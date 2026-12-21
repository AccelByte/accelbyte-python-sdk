# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    NotificationProcessResult,
    PaymentNotificationPagingSlicedResult,
    PaymentOrderChargeRequest,
    PaymentOrderChargeStatus,
    PaymentOrderCreate,
    PaymentOrderInfo,
    PaymentOrderNotifySimulation,
    PaymentOrderPagingSlicedResult,
    PaymentOrderRefund,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminPaymentResource:
    """Admin payment endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_notifications(
        self,
        *,
        end_date: str | None = None,
        external_id: str | None = None,
        limit: int | None = None,
        notification_source: str | None = None,
        notification_type: str | None = None,
        offset: int | None = None,
        payment_order_no: str | None = None,
        start_date: str | None = None,
        status: str | None = None,
        namespace: str | None = None,
    ) -> Result[PaymentNotificationPagingSlicedResult]:
        """Queries payment notifications

        Queries payment notifications in the namespace. Returns paginated results using offset and limit.

        Required permission: ADMIN:NAMESPACE:{namespace}:PAYMENT:NOTIFICATION [READ]

        Args:
            namespace: Game namespace
            end_date: Allowed format: \\d{4}-\\d{2}-\\d{2}T\\d{2}:\\d{2}:\\d{2}Z
            external_id: External order ID to filter by.
            limit: Number of results to return
            notification_source: Payment notification source filter.
            notification_type: Payment notification type filter.
            offset: Number of results to skip for pagination
            payment_order_no: Payment order number to filter by.
            start_date: Allowed format: \\d{4}-\\d{2}-\\d{2}T\\d{2}:\\d{2}:\\d{2}Z
            status: Notification status filter.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/payment/notifications"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if end_date is not None:
            builder = builder.with_query_param("endDate", end_date)
        if external_id is not None:
            builder = builder.with_query_param("externalId", external_id)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if notification_source is not None:
            builder = builder.with_query_param(
                "notificationSource", notification_source
            )
        if notification_type is not None:
            builder = builder.with_query_param("notificationType", notification_type)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if payment_order_no is not None:
            builder = builder.with_query_param("paymentOrderNo", payment_order_no)
        if start_date is not None:
            builder = builder.with_query_param("startDate", start_date)
        if status is not None:
            builder = builder.with_query_param("status", status)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentNotificationPagingSlicedResult.from_dict)

    async def list_orders(
        self,
        *,
        channel: str | None = None,
        ext_tx_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        status: str | None = None,
        namespace: str | None = None,
    ) -> Result[PaymentOrderPagingSlicedResult]:
        """Queries payment orders

        Queries payment orders in the namespace. Returns paginated results using offset and limit.

        Required permission: ADMIN:NAMESPACE:{namespace}:PAYMENT [READ]

        Args:
            namespace: Game namespace
            channel: Payment channel filter.
            ext_tx_id: External transaction ID to filter by.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            status: Payment order status filter.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/payment/orders"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if channel is not None:
            builder = builder.with_query_param("channel", channel)
        if ext_tx_id is not None:
            builder = builder.with_query_param("extTxId", ext_tx_id)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if status is not None:
            builder = builder.with_query_param("status", status)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentOrderPagingSlicedResult.from_dict)

    async def list_orders_by_external_transaction_id(
        self,
        *,
        ext_tx_id: str,
        namespace: str | None = None,
    ) -> Result[list[str]]:
        """Lists payment order numbers by external transaction ID

        [Not supported yet in AGS Shared Cloud] List external order No by external transaction id. Other detail info: Returns: payment orders

        Required permission: ADMIN:NAMESPACE:{namespace}:PAYMENT [READ]

        Args:
            namespace: Game namespace
            ext_tx_id: External transaction ID to query payment orders by.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/payment/orders/byExtTxId"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("extTxId", ext_tx_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def get_order(
        self,
        *,
        payment_order_no: str,
        namespace: str | None = None,
    ) -> Result[PaymentOrderInfo]:
        """Retrieves a payment order by order number

        [Not supported yet in AGS Shared Cloud] Get payment order by paymentOrderNo. Other detail info: Returns: payment order instance

        Required permission: ADMIN:NAMESPACE:{namespace}:PAYMENT [READ]

        Args:
            namespace: Game namespace
            payment_order_no: Payment order number to retrieve.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/payment/orders/{paymentOrderNo}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("paymentOrderNo", payment_order_no)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentOrderInfo.from_dict)

    async def charge(
        self,
        *,
        payment_order_no: str,
        body: PaymentOrderChargeRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[PaymentOrderInfo]:
        """Charges a payment order directly without the payment flow

        Charges an unpaid payment order directly, bypassing the payment flow. For test use only; forbidden in live environments.

        Required permission: ADMIN:NAMESPACE:{namespace}:PAYMENT [UPDATE]

        Args:
            namespace: Game namespace
            payment_order_no: Payment order number to charge.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/payment/orders/{paymentOrderNo}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("paymentOrderNo", payment_order_no)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentOrderInfo.from_dict)

    async def mock_notification(
        self,
        *,
        payment_order_no: str,
        body: PaymentOrderNotifySimulation | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[NotificationProcessResult]:
        """Simulates a payment notification for a sandbox order

        Simulates a payment notification on a sandbox payment order for testing purposes. Forbidden in live environments.

        Required permission: ADMIN:NAMESPACE:{namespace}:PAYMENT [UPDATE]

        Args:
            namespace: Game namespace
            payment_order_no: Payment order number to simulate the notification for.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/payment/orders/{paymentOrderNo}/simulate-notification"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("paymentOrderNo", payment_order_no)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, NotificationProcessResult.from_dict)

    async def get_status(
        self,
        *,
        payment_order_no: str,
        namespace: str | None = None,
    ) -> Result[PaymentOrderChargeStatus]:
        """Retrieves the charge status of a payment order

        [Not supported yet in AGS Shared Cloud] Get payment order charge status. Other detail info: Returns: payment order charge status

        Required permission: ADMIN:NAMESPACE:{namespace}:PAYMENT [READ]

        Args:
            namespace: Game namespace
            payment_order_no: Payment order number to check.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/payment/orders/{paymentOrderNo}/status"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("paymentOrderNo", payment_order_no)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentOrderChargeStatus.from_dict)

    async def create(
        self,
        *,
        user_id: str,
        body: PaymentOrderCreate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[PaymentOrderInfo]:
        """Creates a payment order for a user

        [Not supported yet in AGS Shared Cloud][SERVICE COMMUNICATION ONLY] Creates a payment order from the justice service. Returns the payment station URL. Intended for internal service communication only.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:PAYMENT [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/payment/orders"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentOrderInfo.from_dict)

    async def refund_order(
        self,
        *,
        payment_order_no: str,
        user_id: str,
        body: PaymentOrderRefund | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[PaymentOrderInfo]:
        """Refunds a payment order

        [Not supported yet in AGS Shared Cloud][SERVICE COMMUNICATION ONLY] Refunds a payment order by paymentOrderNo from the justice service.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:PAYMENT [UPDATE]

        Args:
            namespace: Game namespace
            payment_order_no: Payment order number to refund.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/payment/orders/{paymentOrderNo}/refund"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("paymentOrderNo", payment_order_no)
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PaymentOrderInfo.from_dict)
