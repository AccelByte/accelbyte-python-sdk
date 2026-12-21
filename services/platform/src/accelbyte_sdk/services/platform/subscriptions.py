# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    BillingHistoryPagingSlicedResult,
    CancelRequest,
    GrantSubscriptionDaysRequest,
    PlatformSubscribeRequest,
    RecurringChargeResult,
    Subscribable,
    SubscribeRequest,
    SubscriptionActivityPagingSlicedResult,
    SubscriptionInfo,
    SubscriptionPagingSlicedResult,
    TradeNotification,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class SubscriptionsResource:
    """Public subscriptions endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        user_id: str,
        charge_status: str | None = None,
        item_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        sku: str | None = None,
        status: str | None = None,
        subscribed_by: str | None = None,
        namespace: str | None = None,
    ) -> Result[SubscriptionPagingSlicedResult]:
        """Lists a user's subscriptions

        Query user subscriptions. Other detail info: Returns: paginated subscription

        Required permission: NAMESPACE:{namespace}:USER:{userId}:SUBSCRIPTION [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            charge_status: Charge status to filter subscriptions by.
            item_id: Item ID to filter subscriptions by.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sku: Item SKU to filter subscriptions by.
            status: Subscription status to filter by.
            subscribed_by: Indicates who initiated the subscription (USER or PLATFORM).
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/subscriptions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if charge_status is not None:
            builder = builder.with_query_param("chargeStatus", charge_status)
        if item_id is not None:
            builder = builder.with_query_param("itemId", item_id)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sku is not None:
            builder = builder.with_query_param("sku", sku)
        if status is not None:
            builder = builder.with_query_param("status", status)
        if subscribed_by is not None:
            builder = builder.with_query_param("subscribedBy", subscribed_by)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, SubscriptionPagingSlicedResult.from_dict)

    async def create(
        self,
        *,
        user_id: str,
        body: SubscribeRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Creates a subscription for a user

        Creates a subscription for a user. Supports both real and virtual payment. Use the checkout link returned in the response to complete the payment flow.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:SUBSCRIPTION [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/subscriptions"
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

    async def check_subscribable_item(
        self,
        *,
        user_id: str,
        item_id: str,
        namespace: str | None = None,
    ) -> Result[Subscribable]:
        """Checks whether a user can subscribe to an item

        Check user subscription subscribable by itemId, ACTIVE USER subscription can't do subscribe again. Other detail info: Returns: subscribable info

        Required permission: NAMESPACE:{namespace}:USER:{userId}:SUBSCRIPTION [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            item_id: Item ID to check subscription eligibility for.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/subscriptions/subscribable/byItemId"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        builder = builder.with_query_param("itemId", item_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, Subscribable.from_dict)

    async def get(
        self,
        *,
        subscription_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[SubscriptionInfo]:
        """Retrieves a user subscription by ID

        Get user subscription. Other detail info: Returns: subscription

        Required permission: NAMESPACE:{namespace}:USER:{userId}:SUBSCRIPTION [READ]

        Args:
            namespace: Game namespace
            subscription_id: Subscription ID.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/subscriptions/{subscriptionId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("subscriptionId", subscription_id)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, SubscriptionInfo.from_dict)

    async def update_billing_account(
        self,
        *,
        subscription_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[SubscriptionInfo]:
        """Requests a billing account change for a subscription

        Initiates a billing account change for a subscription and returns a payment station URL. The change takes effect when the system receives the first successful payment notification. Only active subscriptions support this operation.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:SUBSCRIPTION [UPDATE]

        Args:
            namespace: Game namespace
            subscription_id: Subscription ID.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/subscriptions/{subscriptionId}/billingAccount"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("subscriptionId", subscription_id)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, SubscriptionInfo.from_dict)

    async def cancel(
        self,
        *,
        subscription_id: str,
        user_id: str,
        body: CancelRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[SubscriptionInfo]:
        """Cancels a subscription

        Cancels a subscription. Only ACTIVE subscriptions support cancellation. For billing safety, cancel at least one day before the current period ends. Set immediateCancel to true to cancel immediately without waiting for the period to end.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:SUBSCRIPTION [UPDATE]

        Args:
            namespace: Game namespace
            subscription_id: Subscription ID.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/subscriptions/{subscriptionId}/cancel"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("subscriptionId", subscription_id)
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, SubscriptionInfo.from_dict)

    async def get_billing_history(
        self,
        *,
        subscription_id: str,
        user_id: str,
        exclude_free: bool | None = None,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[BillingHistoryPagingSlicedResult]:
        """Retrieves billing history for a subscription

        Get user subscription billing histories. Other detail info: Returns: paginated subscription history

        Required permission: NAMESPACE:{namespace}:USER:{userId}:SUBSCRIPTION [READ]

        Args:
            namespace: Game namespace
            subscription_id: Subscription ID.
            user_id: AccelByte user ID
            exclude_free: Whether to exclude free billing records from the history.
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/subscriptions/{subscriptionId}/history"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("subscriptionId", subscription_id)
            .with_path_param("userId", user_id)
        )
        if exclude_free is not None:
            builder = builder.with_query_param("excludeFree", exclude_free)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, BillingHistoryPagingSlicedResult.from_dict)


class AdminSubscriptionsResource:
    """Admin subscriptions endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_all(
        self,
        *,
        charge_status: str | None = None,
        item_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        sku: str | None = None,
        status: str | None = None,
        subscribed_by: str | None = None,
        user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[SubscriptionPagingSlicedResult]:
        """Queries subscriptions

        Query subscriptions. Other detail info: Returns: paginated subscriptions

        Required permission: ADMIN:NAMESPACE:{namespace}:SUBSCRIPTION [READ]

        Args:
            namespace: Game namespace
            charge_status: Subscription charge status filter.
            item_id: Item identifier filter.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sku: Item SKU filter.
            status: Subscription status filter.
            subscribed_by: Filter by who initiated the subscription.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/subscriptions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if charge_status is not None:
            builder = builder.with_query_param("chargeStatus", charge_status)
        if item_id is not None:
            builder = builder.with_query_param("itemId", item_id)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sku is not None:
            builder = builder.with_query_param("sku", sku)
        if status is not None:
            builder = builder.with_query_param("status", status)
        if subscribed_by is not None:
            builder = builder.with_query_param("subscribedBy", subscribed_by)
        if user_id is not None:
            builder = builder.with_query_param("userId", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, SubscriptionPagingSlicedResult.from_dict)

    async def charge_recurring(
        self,
        *,
        subscription_id: str,
        namespace: str | None = None,
    ) -> Result[RecurringChargeResult]:
        """Triggers a recurring charge for a subscription

        [TEST FACILITY ONLY] Forbidden in live environment. Recurring charge subscription, it will trigger recurring charge if the USER subscription status is ACTIVE, nextBillingDate is before now and no fail recurring charge within X(default 12) hours. Other detail info: Returns: recurring charge result

        Required permission: ADMIN:NAMESPACE:{namespace}:SUBSCRIPTION [UPDATE]

        Args:
            namespace: Game namespace
            subscription_id: Subscription identifier to charge.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/subscriptions/{subscriptionId}/recurring"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("subscriptionId", subscription_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RecurringChargeResult.from_dict)

    async def list(
        self,
        *,
        user_id: str,
        charge_status: str | None = None,
        item_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        sku: str | None = None,
        status: str | None = None,
        subscribed_by: str | None = None,
        namespace: str | None = None,
    ) -> Result[SubscriptionPagingSlicedResult]:
        """Queries subscriptions for a user

        Query user subscriptions. Other detail info: Returns: paginated subscription

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:SUBSCRIPTION [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            charge_status: Filter by subscription charge status.
            item_id: Filter by item identifier.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sku: Filter by SKU.
            status: Filter by subscription status.
            subscribed_by: Filters results by the subscription initiation method.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/subscriptions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if charge_status is not None:
            builder = builder.with_query_param("chargeStatus", charge_status)
        if item_id is not None:
            builder = builder.with_query_param("itemId", item_id)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sku is not None:
            builder = builder.with_query_param("sku", sku)
        if status is not None:
            builder = builder.with_query_param("status", status)
        if subscribed_by is not None:
            builder = builder.with_query_param("subscribedBy", subscribed_by)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, SubscriptionPagingSlicedResult.from_dict)

    async def list_activities(
        self,
        *,
        user_id: str,
        exclude_system: bool | None = None,
        limit: int | None = None,
        offset: int | None = None,
        subscription_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[SubscriptionActivityPagingSlicedResult]:
        """Retrieves subscription activity for a user

        Get user subscription activity. Other detail info: Returns: paginated subscription activity

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:SUBSCRIPTION [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            exclude_system: Exclude system-generated activities from results.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            subscription_id: Filter by subscription identifier.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/subscriptions/activities"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if exclude_system is not None:
            builder = builder.with_query_param("excludeSystem", exclude_system)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if subscription_id is not None:
            builder = builder.with_query_param("subscriptionId", subscription_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, SubscriptionActivityPagingSlicedResult.from_dict)

    async def create(
        self,
        *,
        user_id: str,
        body: PlatformSubscribeRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[SubscriptionInfo]:
        """Subscribes a user for free via a platform

        Free subscribe by platform, can used by other justice service to redeem/reward the subscription. Other detail info: Returns: result subscription

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:SUBSCRIPTION [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/subscriptions/platformSubscribe"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, SubscriptionInfo.from_dict)

    async def check_subscribable_item(
        self,
        *,
        user_id: str,
        item_id: str,
        namespace: str | None = None,
    ) -> Result[Subscribable]:
        """Checks if a user can subscribe to an item

        Check user subscription subscribable by itemId, ACTIVE USER subscription can't do subscribe again. Other detail info: Returns: subscribable info

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:SUBSCRIPTION [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            item_id: Item identifier to check subscribability for.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/subscriptions/subscribable/byItemId"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        builder = builder.with_query_param("itemId", item_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, Subscribable.from_dict)

    async def get(
        self,
        *,
        subscription_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[SubscriptionInfo]:
        """Retrieves a user subscription

        Get user subscription. Other detail info: Returns: subscription

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:SUBSCRIPTION [READ]

        Args:
            namespace: Game namespace
            subscription_id: Subscription identifier to retrieve.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/subscriptions/{subscriptionId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("subscriptionId", subscription_id)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, SubscriptionInfo.from_dict)

    async def delete(
        self,
        *,
        subscription_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a user subscription

        &lt;b&gt;[TEST FACILITY ONLY] Forbidden in live environment. &lt;/b&gt; Delete user subscription.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:SUBSCRIPTION [DELETE]

        Args:
            namespace: Game namespace
            subscription_id: Subscription identifier to delete.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/subscriptions/{subscriptionId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("subscriptionId", subscription_id)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def cancel(
        self,
        *,
        subscription_id: str,
        user_id: str,
        body: CancelRequest | dict[str, Any],
        force: bool | None = None,
        namespace: str | None = None,
    ) -> Result[SubscriptionInfo]:
        """Cancels a user subscription

        Cancels an active subscription. Cancel at least one day before the billing period ends to avoid charges. When immediate is true, the subscription ends immediately; otherwise it continues until the end of the billing cycle. When force is true, the service ignores recurring charging errors.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:SUBSCRIPTION [UPDATE]

        Args:
            namespace: Game namespace
            subscription_id: Subscription identifier to cancel.
            user_id: AccelByte user ID
            force: If true, ignores errors during recurring charging.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/subscriptions/{subscriptionId}/cancel"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("subscriptionId", subscription_id)
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        if force is not None:
            builder = builder.with_query_param("force", force)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, SubscriptionInfo.from_dict)

    async def grant_days(
        self,
        *,
        subscription_id: str,
        user_id: str,
        body: GrantSubscriptionDaysRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[SubscriptionInfo]:
        """Grants additional days to a subscription

        Grant days to a subscription, if grantDays is positive, it will add free days and push the next billing date by the amount of day. if the grantDays is negative or zero, it only apply to active/cancelled subscription, remove days will decrease current period end, and move the next billing date closer. Other detail info: Returns: updated subscription

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:SUBSCRIPTION [UPDATE]

        Args:
            namespace: Game namespace
            subscription_id: Subscription identifier to grant days to.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/subscriptions/{subscriptionId}/grant"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("subscriptionId", subscription_id)
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, SubscriptionInfo.from_dict)

    async def get_billing_history(
        self,
        *,
        subscription_id: str,
        user_id: str,
        exclude_free: bool | None = None,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[BillingHistoryPagingSlicedResult]:
        """Retrieves subscription billing history for a user

        Get user subscription billing histories. Other detail info: Returns: paginated subscription billing history

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:SUBSCRIPTION [READ]

        Args:
            namespace: Game namespace
            subscription_id: Subscription identifier to retrieve billing history for.
            user_id: AccelByte user ID
            exclude_free: Exclude free billing records from results.
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/subscriptions/{subscriptionId}/history"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("subscriptionId", subscription_id)
            .with_path_param("userId", user_id)
        )
        if exclude_free is not None:
            builder = builder.with_query_param("excludeFree", exclude_free)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, BillingHistoryPagingSlicedResult.from_dict)

    async def process_notification(
        self,
        *,
        subscription_id: str,
        user_id: str,
        body: TradeNotification | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Processes a subscription payment notification webhook

        [SERVICE COMMUNICATION ONLY] Receives subscription payment notification webhooks from the justice payment service. Intended for internal service communication only.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:SUBSCRIPTION [UPDATE]

        Args:
            namespace: Game namespace
            subscription_id: Subscription identifier associated with the notification.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/subscriptions/{subscriptionId}/notifications"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("subscriptionId", subscription_id)
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
