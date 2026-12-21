# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    IAPConsumeHistoryPagingSlicedResult,
    IAPItemConfigInfo,
    IAPItemConfigUpdate,
    IAPItemMappingInfo,
    IAPOrderConsumeDetailInfo,
    IAPOrderInfo,
    IAPOrderLineItemInfo,
    IAPOrderPagingSlicedResult,
    MockIAPReceipt,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class IapResource:
    """Public iap endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_item_mapping(
        self,
        *,
        platform: str | None = None,
        namespace: str | None = None,
    ) -> Result[IAPItemMappingInfo]:
        """Retrieves the IAP item mapping for a platform

        Get iap item mapping.

        Args:
            namespace: Game namespace
            platform: Third-party platform identifier to retrieve the IAP mapping for.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/iap/item/mapping"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if platform is not None:
            builder = builder.with_query_param("platform", platform)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, IAPItemMappingInfo.from_dict)


class AdminIapResource:
    """Admin iap endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_item_config(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[IAPItemConfigInfo]:
        """Retrieves the IAP item configuration

        Get iap item config.

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/item"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, IAPItemConfigInfo.from_dict)

    async def update_item_config(
        self,
        *,
        body: IAPItemConfigUpdate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[IAPItemConfigInfo]:
        """Updates the IAP item configuration

        Update iap item config. Other detail info: Returns: updated iap item config

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/item"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, IAPItemConfigInfo.from_dict)

    async def delete_item(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes an IAP item configuration

        Delete a iap item config.

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG [DELETE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/item"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def refund(
        self,
        *,
        iap_order_no: str,
        namespace: str | None = None,
    ) -> Result[IAPOrderInfo]:
        """Refunds a Steam IAP order

        Only support steam transaction mode

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:IAP

        Args:
            iap_order_no: IAP order number to refund.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/steam/orders/{iapOrderNo}/refund"
            )
            .with_bearer_token()
            .with_path_param("iapOrderNo", iap_order_no)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, IAPOrderInfo.from_dict)

    async def get_order_details(
        self,
        *,
        iap_order_no: str,
        namespace: str | None = None,
    ) -> Result[list[IAPOrderConsumeDetailInfo]]:
        """Retrieves IAP order consumption details by order number

        Get IAP Order Consume Details by IAP Order Number.

        Required permission: ADMIN:NAMESPACE:{namespace}:INTEGRATION [READ]

        Args:
            iap_order_no: IAP order number to retrieve consumption details for.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/{iapOrderNo}/consumedetails"
            )
            .with_bearer_token()
            .with_path_param("iapOrderNo", iap_order_no)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [IAPOrderConsumeDetailInfo.from_dict(x) for x in d]
        )

    async def list(
        self,
        *,
        user_id: str,
        end_time: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        product_id: str | None = None,
        start_time: str | None = None,
        status: str | None = None,
        type_: str | None = None,
        namespace: str | None = None,
    ) -> Result[IAPOrderPagingSlicedResult]:
        """Queries IAP orders for a user

        Query IAP orders. Other detail info: Returns: paginated iap orders

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:IAP [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            end_time: End time is exclusive, using ISO 8601 format e.g. yyyy-MM-dd'T'HH:mm:ssZZ
            limit: Number of results to return
            offset: Number of results to skip for pagination
            product_id: Filter by product identifier.
            start_time: Start time is inclusive, using ISO 8601 format e.g. yyyy-MM-dd'T'HH:mm:ssZZ
            status: Filter by IAP order status.
            type_: Filter by IAP provider type.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/iap"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if end_time is not None:
            builder = builder.with_query_param("endTime", end_time)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if product_id is not None:
            builder = builder.with_query_param("productId", product_id)
        if start_time is not None:
            builder = builder.with_query_param("startTime", start_time)
        if status is not None:
            builder = builder.with_query_param("status", status)
        if type_ is not None:
            builder = builder.with_query_param("type", type_)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, IAPOrderPagingSlicedResult.from_dict)

    async def list_all(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[IAPOrderPagingSlicedResult]:
        """Queries all IAP orders for a user

        Query all user IAP orders. Other detail info: Returns: list of iap orders

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:IAP [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/iap/all"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, IAPOrderPagingSlicedResult.from_dict)

    async def get_consume_history(
        self,
        *,
        user_id: str,
        end_time: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        start_time: str | None = None,
        status: str | None = None,
        type_: str | None = None,
        namespace: str | None = None,
    ) -> Result[IAPConsumeHistoryPagingSlicedResult]:
        """Queries IAP consumption history for a user

        Query IAP consume history. Other detail info: Returns: paginated iap consume history

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:IAP [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            end_time: End time is exclusive, using ISO 8601 format e.g. yyyy-MM-dd'T'HH:mm:ssZZ
            limit: Number of results to return
            offset: Number of results to skip for pagination
            start_time: Start time is inclusive, using ISO 8601 format e.g. yyyy-MM-dd'T'HH:mm:ssZZ
            status: Filter by consumption status.
            type_: Filter by IAP provider type.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/iap/consume/history"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if end_time is not None:
            builder = builder.with_query_param("endTime", end_time)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if start_time is not None:
            builder = builder.with_query_param("startTime", start_time)
        if status is not None:
            builder = builder.with_query_param("status", status)
        if type_ is not None:
            builder = builder.with_query_param("type", type_)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, IAPConsumeHistoryPagingSlicedResult.from_dict)

    async def mock_grant(
        self,
        *,
        user_id: str,
        body: MockIAPReceipt | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Mocks IAP item fulfillment without receipt validation

        [TEST FACILITY ONLY] Mocks IAP item fulfillment without receipt validation. For test use only; forbidden in live environments.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:IAP [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/iap/mock/receipt"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_order_line_items(
        self,
        *,
        iap_order_no: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[list[IAPOrderLineItemInfo]]:
        """Queries line items for an IAP order

        Query IAP order ine items. Other detail info: Returns: paginated iap orders

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:IAP [READ]

        Args:
            iap_order_no: IAP order number to retrieve line items for.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/iap/orders/{iapOrderNo}/line_items"
            )
            .with_bearer_token()
            .with_path_param("iapOrderNo", iap_order_no)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [IAPOrderLineItemInfo.from_dict(x) for x in d]
        )
