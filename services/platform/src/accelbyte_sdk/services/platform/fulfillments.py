# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    FulfillCodeRequest,
    FulfillmentHistoryInfo,
    FulfillmentHistoryPagingSlicedResult,
    FulfillmentItem,
    FulfillmentPagingSlicedResult,
    FulfillmentResult,
    FulfillmentV2Request,
    FulfillmentV2Result,
    FulfillmentV3Request,
    PreCheckFulfillmentRequest,
    RevokeFulfillmentV2Result,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class FulfillmentsResource:
    """Public fulfillments endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def redeem_code(
        self,
        *,
        user_id: str,
        body: FulfillCodeRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[FulfillmentResult]:
        """Redeems a campaign code for a user

        Redeem campaign code, this api have rate limit, default: only allow request once per user in 2 seconds Other detail info: Returns: fulfillment result

        Required permission: NAMESPACE:{namespace}:USER:{userId}:FULFILLMENT [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/fulfillment/code"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FulfillmentResult.from_dict)


class AdminFulfillmentsResource:
    """Admin fulfillments endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_history(
        self,
        *,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        status: str | None = None,
        namespace: str | None = None,
    ) -> Result[FulfillmentHistoryPagingSlicedResult]:
        """Queries fulfillment histories in the namespace

        Lists fulfillment histories for the namespace. Returns paginated results using offset and limit.

        Required permission: ADMIN:NAMESPACE:{namespace}:FULFILLMENT [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            status: Fulfillment status to filter results by.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/fulfillment/history"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if status is not None:
            builder = builder.with_query_param("status", status)
        builder = builder.with_query_param("userId", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FulfillmentHistoryPagingSlicedResult.from_dict)

    async def redeem_code(
        self,
        *,
        user_id: str,
        body: FulfillCodeRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[FulfillmentResult]:
        """Redeems a campaign code for a user

        Redeem campaign code. Other detail info: Returns: fulfillment result

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:FULFILLMENT [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/fulfillment/code"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FulfillmentResult.from_dict)

    async def check(
        self,
        *,
        user_id: str,
        body: PreCheckFulfillmentRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[list[FulfillmentItem]]:
        """Checks fulfillment items before processing

        Retrieve and check fulfillment items based on the provided request. Other detail info: Returns: list of fulfillment items

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:FULFILLMENT

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/fulfillment/preCheck"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [FulfillmentItem.from_dict(x) for x in d])

    async def list(
        self,
        *,
        end_time: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        start_time: str | None = None,
        state: str | None = None,
        transaction_id: str | None = None,
        user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[FulfillmentPagingSlicedResult]:
        """Lists fulfillments in a namespace

        [Not supported yet in AGS Shared Cloud] Lists fulfillments in a namespace within a time range. Returns paginated results using offset and limit.

        Required permission: ADMIN:NAMESPACE:{namespace}:FULFILLMENT [READ]

        Args:
            namespace: Game namespace
            end_time: End time is exclusive, using ISO 8601 format e.g. yyyy-MM-dd'T'HH:mm:ssZZ
            limit: Number of results to return
            offset: Number of results to skip for pagination
            start_time: Start time is inclusive, using ISO 8601 format e.g. yyyy-MM-dd'T'HH:mm:ssZZ
            state: Fulfillment state to filter by.
            transaction_id: Transaction ID to filter by.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/v2/admin/namespaces/{namespace}/fulfillments"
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
        if start_time is not None:
            builder = builder.with_query_param("startTime", start_time)
        if state is not None:
            builder = builder.with_query_param("state", state)
        if transaction_id is not None:
            builder = builder.with_query_param("transactionId", transaction_id)
        if user_id is not None:
            builder = builder.with_query_param("userId", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FulfillmentPagingSlicedResult.from_dict)

    async def bulk_grant(
        self,
        *,
        user_id: str,
        body: list[FulfillmentV3Request] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[list[FulfillmentV2Result]]:
        """Fulfill multiple transactions

        Fulfill multiple transactions.&lt;br&gt;Other detail info: &lt;ul&gt;&lt;li&gt;&lt;i&gt;Request body&lt;/i&gt;: list of fulfillment v3 requests. storeId, region, language, and entitlementCollectionId can be ignored.&lt;/li&gt;&lt;li&gt;SUBSCRIPTION, SEASON (Season Pass and Season Tier), and EXTENSION items support fulfillment only; revocation is not currently supported.&lt;/li&gt;&lt;li&gt;&lt;i&gt;Returns&lt;/i&gt;: list of fulfillment v2 results. Each result contains summaries only for grants executed by this invocation, not previous attempts.&lt;/li&gt;&lt;/ul&gt;

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:FULFILLMENT [UPDATE]
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/v3/admin/namespaces/{namespace}/users/{userId}/fulfillments/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [FulfillmentV2Result.from_dict(x) for x in d]
        )

    async def grant_transaction(
        self,
        *,
        transaction_id: str,
        user_id: str,
        body: FulfillmentV2Request | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[FulfillmentV2Result]:
        """Fulfills items for a transaction

        [Not supported yet in AGS Shared Cloud] Fulfills items for a transaction ID. The storeId, region, language, and entitlementCollectionId fields in the input are not used.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:FULFILLMENT [UPDATE]

        Args:
            namespace: Game namespace
            transaction_id: Transaction ID.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/v3/admin/namespaces/{namespace}/users/{userId}/fulfillments/{transactionId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("transactionId", transaction_id)
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FulfillmentV2Result.from_dict)

    async def get_latest_history(
        self,
        *,
        transaction_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[FulfillmentHistoryInfo]:
        """Get latest execution history of a fulfilled transaction

        Returns the history referenced by the latest action of a currently FULFILLED transaction. Does not aggregate previous attempts or return revoked grants. Intended for caller recovery after a no-op retry.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:FULFILLMENT [READ]
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/v3/admin/namespaces/{namespace}/users/{userId}/fulfillments/{transactionId}/history/latest"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("transactionId", transaction_id)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FulfillmentHistoryInfo.from_dict)

    async def retry(
        self,
        *,
        transaction_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[FulfillmentV2Result]:
        """Retries a fulfillment by transaction ID

        [Not supported yet in AGS Shared Cloud] Retries a fulfillment by transaction ID without resending the original request data.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:FULFILLMENT [UPDATE]

        Args:
            namespace: Game namespace
            transaction_id: Transaction ID.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/v3/admin/namespaces/{namespace}/users/{userId}/fulfillments/{transactionId}/retry"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("transactionId", transaction_id)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FulfillmentV2Result.from_dict)

    async def revoke(
        self,
        *,
        transaction_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[RevokeFulfillmentV2Result]:
        """Revokes items for a transaction

        [Not supported yet in AGS Shared Cloud] Revokes items associated with a transaction ID.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:FULFILLMENT [UPDATE]

        Args:
            namespace: Game namespace
            transaction_id: Transaction ID.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/v3/admin/namespaces/{namespace}/users/{userId}/fulfillments/{transactionId}/revoke"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("transactionId", transaction_id)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RevokeFulfillmentV2Result.from_dict)
