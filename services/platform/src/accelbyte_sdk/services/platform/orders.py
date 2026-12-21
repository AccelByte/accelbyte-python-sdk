# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    AdminOrderCreate,
    OrderCreate,
    OrderDiscountPreviewRequest,
    OrderDiscountPreviewResponse,
    OrderHistoryInfo,
    OrderInfo,
    OrderPagingResult,
    OrderPagingSlicedResult,
    OrderRefundCreate,
    OrderStatistics,
    OrderSyncResult,
    OrderUpdate,
    PurchasedItemCount,
    TradeNotification,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class OrdersResource:
    """Public orders endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_user(
        self,
        *,
        user_id: str,
        discounted: bool | None = None,
        item_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        status: str | None = None,
        namespace: str | None = None,
    ) -> Result[OrderPagingSlicedResult]:
        """Lists a user's orders

        Lists a user's orders sorted by most recent. Returns paginated results using offset and limit.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:ORDER [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            discounted: Filters to only return discounted orders.
            item_id: Item ID to filter orders by.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            status: Order status to filter by.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/orders"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if discounted is not None:
            builder = builder.with_query_param("discounted", discounted)
        if item_id is not None:
            builder = builder.with_query_param("itemId", item_id)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if status is not None:
            builder = builder.with_query_param("status", status)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OrderPagingSlicedResult.from_dict)

    async def create(
        self,
        *,
        user_id: str,
        body: OrderCreate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[OrderInfo]:
        """Creates an order for a user

        Creates an order and returns the checkout link and payment token. Users with the SANDBOX permission create sandbox orders, which skip real payment for xsolla and alipay, and skip price validation for wxpay.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:ORDER [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/orders"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OrderInfo.from_dict)

    async def preview_price(
        self,
        *,
        user_id: str,
        body: OrderDiscountPreviewRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[OrderDiscountPreviewResponse]:
        """Previews an order price after applying a discount code

        Calculates the order price after applying a discount code. Does not perform full order validation; only validates the discount code and computes the discounted price.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:ORDER [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/orders/discount/preview"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OrderDiscountPreviewResponse.from_dict)

    async def get_user(
        self,
        *,
        order_no: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[OrderInfo]:
        """Retrieves a user order by order number

        Get user order. Other detail info: Returns: get order

        Required permission: NAMESPACE:{namespace}:USER:{userId}:ORDER [READ]

        Args:
            namespace: Game namespace
            order_no: Order number.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/orders/{orderNo}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("orderNo", order_no)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OrderInfo.from_dict)

    async def cancel(
        self,
        *,
        order_no: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[OrderInfo]:
        """Cancels a user order

        Cancel user order. Other detail info: Returns: cancelled order

        Required permission: NAMESPACE:{namespace}:USER:{userId}:ORDER [UPDATE]

        Args:
            namespace: Game namespace
            order_no: Order number.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/orders/{orderNo}/cancel"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("orderNo", order_no)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OrderInfo.from_dict)

    async def get_history(
        self,
        *,
        order_no: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[list[OrderHistoryInfo]]:
        """Retrieves the history of a user order

        Get user order histories. Other detail info: Returns: get order history

        Required permission: NAMESPACE:{namespace}:USER:{userId}:ORDER [READ]

        Args:
            namespace: Game namespace
            order_no: Order number.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/orders/{orderNo}/history"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("orderNo", order_no)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [OrderHistoryInfo.from_dict(x) for x in d])

    async def download_receipt(
        self,
        *,
        order_no: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[bytes]:
        """Downloads the receipt PDF for a user order

        Download user order receipt by orderNo. Other detail info: Returns: order receipt pdf

        Required permission: NAMESPACE:{namespace}:USER:{userId}:ORDER [READ]

        Args:
            namespace: Game namespace
            order_no: Order number.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/orders/{orderNo}/receipt.pdf"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("orderNo", order_no)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)


class AdminOrdersResource:
    """Admin orders endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        end_time: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        order_nos: list[str] | None = None,
        sort_by: str | None = None,
        start_time: str | None = None,
        status: str | None = None,
        with_total: bool | None = None,
        namespace: str | None = None,
    ) -> Result[OrderPagingResult]:
        """Queries orders in a namespace

        Queries orders in the namespace. Filters by status, order numbers, and time range. Returns paginated results using offset and limit.

        Required permission: ADMIN:NAMESPACE:{namespace}:ORDER [READ]

        Args:
            namespace: Game namespace
            end_time: End time is exclusive, using ISO 8601 format e.g. yyyy-MM-dd'T'HH:mm:ssZZ
            limit: Number of results to return
            offset: Number of results to skip for pagination
            order_nos: Comma-separated list of order numbers to filter by.
            sort_by: Default is createdTime:desc, support sort group, e.g. sortBy=status:asc,createdTime:desc
            start_time: Start time is inclusive, using ISO 8601 format e.g. yyyy-MM-dd'T'HH:mm:ssZZ
            status: Order status filter (e.g., INIT, CHARGED, FULFILLED, REFUNDED).
            with_total: Return total in slice result when true
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/orders"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if end_time is not None:
            builder = builder.with_query_param("endTime", end_time)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if order_nos is not None:
            for item in order_nos:
                builder = builder.with_query_param("orderNos", item)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if start_time is not None:
            builder = builder.with_query_param("startTime", start_time)
        if status is not None:
            builder = builder.with_query_param("status", status)
        if with_total is not None:
            builder = builder.with_query_param("withTotal", with_total)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OrderPagingResult.from_dict)

    async def get_statistics(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[OrderStatistics]:
        """Retrieves order statistics for a namespace

        Get Order Statistics. Other detail info: Returns: order statistics

        Required permission: ADMIN:NAMESPACE:{namespace}:ORDER [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/orders/stats"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OrderStatistics.from_dict)

    async def get(
        self,
        *,
        order_no: str,
        namespace: str | None = None,
    ) -> Result[OrderInfo]:
        """Retrieves an order by order number

        Get order by orderNo. Other detail info: Returns: order instance

        Required permission: ADMIN:NAMESPACE:{namespace}:ORDER [READ]

        Args:
            namespace: Game namespace
            order_no: Order number to retrieve.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/orders/{orderNo}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("orderNo", order_no)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OrderInfo.from_dict)

    async def refund(
        self,
        *,
        order_no: str,
        body: OrderRefundCreate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[OrderInfo]:
        """Refunds an order

        Refund order by orderNo.

        Required permission: ADMIN:NAMESPACE:{namespace}:ORDER [UPDATE]

        Args:
            namespace: Game namespace
            order_no: Order number to refund.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/orders/{orderNo}/refund"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("orderNo", order_no)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OrderInfo.from_dict)

    async def list_user(
        self,
        *,
        user_id: str,
        discounted: bool | None = None,
        item_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        status: str | None = None,
        namespace: str | None = None,
    ) -> Result[OrderPagingSlicedResult]:
        """Queries orders for a user

        Queries orders for a user. Returns paginated results using offset and limit.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ORDER [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            discounted: Filter to return only discounted orders.
            item_id: Filter by item identifier.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            status: Filter by order status.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/orders"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if discounted is not None:
            builder = builder.with_query_param("discounted", discounted)
        if item_id is not None:
            builder = builder.with_query_param("itemId", item_id)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if status is not None:
            builder = builder.with_query_param("status", status)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OrderPagingSlicedResult.from_dict)

    async def create(
        self,
        *,
        user_id: str,
        body: AdminOrderCreate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[OrderInfo]:
        """Creates an order for a user

        Creates an order for a user. Returns the checkout link and payment token. Users with the SANDBOX permission create sandbox orders that bypass real payment for xsolla and alipay, and skip price validation for wxpay.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ORDER [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/orders"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OrderInfo.from_dict)

    async def get_item_count(
        self,
        *,
        user_id: str,
        item_id: str,
        namespace: str | None = None,
    ) -> Result[PurchasedItemCount]:
        """Retrieves the count of purchased items for a user

        Retrieves the number of times a user has purchased an item.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ORDER [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            item_id: Item identifier to count purchases for.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/orders/countOfItem"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        builder = builder.with_query_param("itemId", item_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PurchasedItemCount.from_dict)

    async def get_user(
        self,
        *,
        order_no: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[OrderInfo]:
        """Retrieves an order

        Get an order. Other detail info: Returns: get order

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ORDER [READ]

        Args:
            namespace: Game namespace
            order_no: Order number to retrieve.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/orders/{orderNo}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("orderNo", order_no)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OrderInfo.from_dict)

    async def update_status(
        self,
        *,
        order_no: str,
        user_id: str,
        body: OrderUpdate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[OrderInfo]:
        """Updates the status of an order

        Update order status. Other detail info: Returns: updated order

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ORDER [UPDATE]

        Args:
            namespace: Game namespace
            order_no: Order number to update.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/orders/{orderNo}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("orderNo", order_no)
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OrderInfo.from_dict)

    async def grant(
        self,
        *,
        order_no: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[OrderInfo]:
        """Fulfills a charged but unfulfilled order

        Fulfills a charged order awaiting fulfillment.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ORDER [UPDATE]

        Args:
            namespace: Game namespace
            order_no: Order number to fulfill.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/orders/{orderNo}/fulfill"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("orderNo", order_no)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OrderInfo.from_dict)

    async def get_history(
        self,
        *,
        order_no: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[list[OrderHistoryInfo]]:
        """Retrieves order history for a user

        Get user order history. Other detail info: Returns: get order history

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ORDER [READ]

        Args:
            namespace: Game namespace
            order_no: Order number to retrieve history for.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/orders/{orderNo}/history"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("orderNo", order_no)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [OrderHistoryInfo.from_dict(x) for x in d])

    async def process_notification(
        self,
        *,
        order_no: str,
        user_id: str,
        body: TradeNotification | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Processes a payment notification webhook

        [SERVICE COMMUNICATION ONLY] Receives payment notification webhooks from the justice payment service. Intended for internal service communication only.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ORDER [UPDATE]

        Args:
            namespace: Game namespace
            order_no: Order number associated with the notification.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/orders/{orderNo}/notifications"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("orderNo", order_no)
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def download_receipt(
        self,
        *,
        order_no: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[bytes]:
        """Downloads an order receipt as PDF

        Download user order receipt by orderNo. Other detail info: Returns: order receipt pdf

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ORDER [READ]

        Args:
            namespace: Game namespace
            order_no: Order number to download the receipt for.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/orders/{orderNo}/receipt.pdf"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("orderNo", order_no)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def sync(
        self,
        *,
        end: str,
        start: str,
        next_evaluated_key: str | None = None,
    ) -> Result[OrderSyncResult]:
        """Syncs orders within a time range

        [Not supported yet in AGS Shared Cloud] Sync orders. If response contains nextEvaluatedKey, please use it as query param in the next call to fetch the next batch, a batch has 1000 elements or less. Other detail info: Returns: sync orders

        Required permission: ADMIN:ORDER [READ]

        Args:
            next_evaluated_key: Pagination cursor from the previous response for fetching the next page.
            end: Exclude ISODateTimeFormat no millis like yyyy-MM-dd'T'HH:mm:ssZZ
            start: Include ISODateTimeFormat no millis like yyyy-MM-dd'T'HH:mm:ssZZ
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/platform/admin/orders")
            .with_bearer_token()
        )
        if next_evaluated_key is not None:
            builder = builder.with_query_param("nextEvaluatedKey", next_evaluated_key)
        builder = builder.with_query_param("end", end)
        builder = builder.with_query_param("start", start)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OrderSyncResult.from_dict)
