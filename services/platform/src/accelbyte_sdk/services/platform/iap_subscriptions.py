# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ThirdPartySubscriptionGroupCreate,
    ThirdPartySubscriptionGroupInfo,
    ThirdPartySubscriptionOwnership,
    ThirdPartySubscriptionTierCreate,
    ThirdPartySubscriptionTierInfo,
    ThirdPartySubscriptionTransactionHistoryPagingSlicedResult,
    ThirdPartySubscriptionTransactionInfo,
    ThirdPartySubscriptionTransactionPagingSlicedResult,
    ThirdPartyUserSubscriptionInfo,
    ThirdPartyUserSubscriptionPagingSlicedResult,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class IapSubscriptionsResource:
    """Public iap-subscriptions endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_platform(
        self,
        *,
        platform: str,
        user_id: str,
        active_only: bool | None = None,
        group_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        product_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[ThirdPartyUserSubscriptionPagingSlicedResult]:
        """Retrieves a user's IAP subscriptions for a platform

        Retrieves IAP subscriptions for a user on a specific platform, sorted by updatedAt by default. Returns paginated results using offset and limit.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:IAP [READ]

        Args:
            namespace: Game namespace
            platform: IAP platform to query subscriptions for.
            user_id: AccelByte user ID
            active_only: Filters to only return active subscriptions.
            group_id: If platform is Google, please pass google subscription product id. if platform is Apple, please pass apple subscription group id
            limit: Number of results to return.
            offset: Number of results to skip for pagination
            product_id: If platform is Google, please pass google subscription plan id. if platform is Apple, please pass apple subscription product id
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/iap/subscriptions/platforms/{platform}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platform", platform)
            .with_path_param("userId", user_id)
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        if group_id is not None:
            builder = builder.with_query_param("groupId", group_id)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if product_id is not None:
            builder = builder.with_query_param("productId", product_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, ThirdPartyUserSubscriptionPagingSlicedResult.from_dict
        )


class AdminIapSubscriptionsResource:
    """Admin iap-subscriptions endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_oculus_groups(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[list[ThirdPartySubscriptionGroupInfo]]:
        """Lists all Meta Quest subscription groups

        List Meta Quest(Oculus) subscriptions group

        Required permission: ADMIN:NAMESPACE:{namespace}:INTEGRATION [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/oculus/subscription/group"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ThirdPartySubscriptionGroupInfo.from_dict(x) for x in d],
        )

    async def create_oculus_group(
        self,
        *,
        body: ThirdPartySubscriptionGroupCreate | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[ThirdPartySubscriptionGroupInfo]:
        """Creates a Meta Quest subscription group

        Create subscriptions group

        Required permission: ADMIN:NAMESPACE:{namespace}:INTEGRATION [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/oculus/subscription/group"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ThirdPartySubscriptionGroupInfo.from_dict)

    async def delete_oculus_group(
        self,
        *,
        sku: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a Meta Quest subscription group

        Deletes a Meta Quest subscription group. The group must not be in use.

        Required permission: ADMIN:NAMESPACE:{namespace}:INTEGRATION [DELETE]

        Args:
            namespace: Game namespace
            sku: SKU identifier of the subscription group to delete.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/oculus/subscription/group/{sku}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sku", sku)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_oculus_tiers(
        self,
        *,
        sku: str,
        namespace: str | None = None,
    ) -> Result[list[ThirdPartySubscriptionTierInfo]]:
        """Lists all tiers for a Meta Quest subscription group

        List All Tier of AGS Meta Quest(Oculus) subscriptions group

        Required permission: ADMIN:NAMESPACE:{namespace}:INTEGRATION [READ]

        Args:
            namespace: Game namespace
            sku: SKU identifier of the subscription group whose tiers to list.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/oculus/subscription/group/{sku}/tiers"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sku", sku)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ThirdPartySubscriptionTierInfo.from_dict(x) for x in d],
        )

    async def create_oculus_tier(
        self,
        *,
        body: ThirdPartySubscriptionTierCreate | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[ThirdPartySubscriptionTierInfo]:
        """Creates a Meta Quest subscription tier

        Create Meta Quest(Oculus) subscriptions tier

        Required permission: ADMIN:NAMESPACE:{namespace}:INTEGRATION [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/oculus/subscription/tier"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ThirdPartySubscriptionTierInfo.from_dict)

    async def delete_oculus_tier(
        self,
        *,
        sku: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a Meta Quest subscription tier

        Deletes a Meta Quest subscription tier by its SKU identifier.

        Required permission: ADMIN:NAMESPACE:{namespace}:INTEGRATION [DELETE]

        Args:
            namespace: Game namespace
            sku: SKU identifier of the subscription tier to delete.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/oculus/subscription/tier/{sku}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sku", sku)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_all(
        self,
        *,
        active_only: bool | None = None,
        group_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        platform: str | None = None,
        product_id: str | None = None,
        user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[ThirdPartyUserSubscriptionPagingSlicedResult]:
        """Queries IAP subscriptions

        Lists IAP subscriptions, sorted by last update time. Returns paginated results using offset and limit.

        Required permission: ADMIN:NAMESPACE:{namespace}:INTEGRATION [READ]

        Args:
            namespace: Game namespace
            active_only: Filters results to active subscriptions only when true.
            group_id: If platform is Google, please pass google subscription product id. if platform is Apple, please pass apple subscription group id
            limit: Number of results to return
            offset: Number of results to skip for pagination
            platform: Platform to filter subscriptions by.
            product_id: If platform is Google, please pass google subscription plan id. if platform is Apple, please pass apple subscription product id
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/subscriptions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        if group_id is not None:
            builder = builder.with_query_param("groupId", group_id)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if platform is not None:
            builder = builder.with_query_param("platform", platform)
        if product_id is not None:
            builder = builder.with_query_param("productId", product_id)
        if user_id is not None:
            builder = builder.with_query_param("userId", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, ThirdPartyUserSubscriptionPagingSlicedResult.from_dict
        )

    async def list(
        self,
        *,
        user_id: str,
        active_only: bool | None = None,
        group_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        platform: str | None = None,
        product_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[ThirdPartyUserSubscriptionPagingSlicedResult]:
        """Queries user subscriptions

        Queries user subscriptions, sorted by updatedAt by default. Returns paginated results using offset and limit.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:IAP [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            active_only: Filter to return only active subscriptions.
            group_id: If platform is Google, please pass google subscription product id. if platform is Apple, please pass apple subscription group id
            limit: Number of results to return
            offset: Number of results to skip for pagination
            platform: Filter by third-party IAP platform.
            product_id: If platform is Google, please pass google subscription plan id. if platform is Apple, please pass apple subscription product id
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/iap/subscriptions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        if group_id is not None:
            builder = builder.with_query_param("groupId", group_id)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if platform is not None:
            builder = builder.with_query_param("platform", platform)
        if product_id is not None:
            builder = builder.with_query_param("productId", product_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, ThirdPartyUserSubscriptionPagingSlicedResult.from_dict
        )

    async def check_ownership_by_group_id(
        self,
        *,
        platform: str,
        user_id: str,
        group_id: str,
        namespace: str | None = None,
    ) -> Result[ThirdPartySubscriptionOwnership]:
        """Retrieves user subscription ownership by subscription group ID

        Get user third party subscription by subscription group id.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:IAP[READ]

        Args:
            namespace: Game namespace
            platform: Third-party IAP platform identifier.
            user_id: AccelByte user ID
            group_id: If platform is Google, please pass google subscription product id. if platform is Apple, please pass apple subscription group id
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/iap/subscriptions/platforms/{platform}/ownership/byGroupId"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platform", platform)
            .with_path_param("userId", user_id)
        )
        builder = builder.with_query_param("groupId", group_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ThirdPartySubscriptionOwnership.from_dict)

    async def check_ownership_by_product_id(
        self,
        *,
        platform: str,
        user_id: str,
        product_id: str,
        namespace: str | None = None,
    ) -> Result[ThirdPartySubscriptionOwnership]:
        """Retrieves user subscription ownership by subscription product ID

        Get user third party subscription by subscription product id.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:IAP[READ]

        Args:
            namespace: Game namespace
            platform: Third-party IAP platform identifier.
            user_id: AccelByte user ID
            product_id: If platform is Google, please pass google subscription plan id. if platform is Apple, please pass apple subscription product id
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/iap/subscriptions/platforms/{platform}/ownership/byProductId"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platform", platform)
            .with_path_param("userId", user_id)
        )
        builder = builder.with_query_param("productId", product_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ThirdPartySubscriptionOwnership.from_dict)

    async def list_stransactions(
        self,
        *,
        user_id: str,
        active_only: bool | None = None,
        group_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        platform: str | None = None,
        product_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[ThirdPartySubscriptionTransactionPagingSlicedResult]:
        """Queries subscription transactions for a user

        Queries subscription transactions for a user, sorted by startAt by default. Returns paginated results using offset and limit.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:IAP [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            active_only: Filter to return only active subscriptions.
            group_id: If platform is Google, please pass google subscription product id. if platform is Apple, please pass apple subscription group id
            limit: Number of results to return
            offset: Number of results to skip for pagination
            platform: Filter by third-party IAP platform.
            product_id: If platform is Google, please pass google subscription plan id. if platform is Apple, please pass apple subscription product id
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/iap/subscriptions/transactions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        if group_id is not None:
            builder = builder.with_query_param("groupId", group_id)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if platform is not None:
            builder = builder.with_query_param("platform", platform)
        if product_id is not None:
            builder = builder.with_query_param("productId", product_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, ThirdPartySubscriptionTransactionPagingSlicedResult.from_dict
        )

    async def get_transaction(
        self,
        *,
        id_: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ThirdPartySubscriptionTransactionInfo]:
        """Retrieves details of a user subscription transaction

        Returns the details of a third-party subscription transaction for the specified user.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:IAP [READ]

        Args:
            id_: Subscription transaction identifier.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/iap/subscriptions/transactions/{id}"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ThirdPartySubscriptionTransactionInfo.from_dict)

    async def get_transaction_history(
        self,
        *,
        id_: str,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ThirdPartySubscriptionTransactionHistoryPagingSlicedResult]:
        """Retrieves subscription transaction update history

        Retrieves the update history for a user subscription transaction. Returns paginated results using offset and limit.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:IAP[READ]

        Args:
            id_: Subscription transaction identifier.
            namespace: Game namespace
            user_id: AccelByte user ID
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/iap/subscriptions/transactions/{id}/histories"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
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
        return parse(
            response.ok,
            ThirdPartySubscriptionTransactionHistoryPagingSlicedResult.from_dict,
        )

    async def sync_transaction(
        self,
        *,
        id_: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ThirdPartySubscriptionTransactionInfo]:
        """Syncs a subscription transaction

        Sync Subscription Status

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:IAP[UPDATE]

        Args:
            id_: Subscription transaction identifier.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/iap/subscriptions/transactions/{id}/sync"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ThirdPartySubscriptionTransactionInfo.from_dict)

    async def get(
        self,
        *,
        id_: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ThirdPartyUserSubscriptionInfo]:
        """Retrieves user subscription details

        Retrieves details for a user subscription.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:IAP [READ]

        Args:
            id_: Subscription identifier.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/iap/subscriptions/{id}"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ThirdPartyUserSubscriptionInfo.from_dict)

    async def sync(
        self,
        *,
        id_: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ThirdPartyUserSubscriptionInfo]:
        """Syncs subscription status for a user

        Sync Subscription Status

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:IAP[UPDATE]

        Args:
            id_: Subscription identifier.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/iap/subscriptions/{id}/sync"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ThirdPartyUserSubscriptionInfo.from_dict)
