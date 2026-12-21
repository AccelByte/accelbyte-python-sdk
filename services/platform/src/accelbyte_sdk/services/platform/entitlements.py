# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    AdminEntitlementDecrement,
    AdminEntitlementSoldRequest,
    AppEntitlementInfo,
    AppEntitlementPagingSlicedResult,
    BulkEntitlementGrantRequest,
    BulkEntitlementGrantResult,
    BulkEntitlementRevokeResult,
    BulkOperationResult,
    EntitlementConfigInfo,
    EntitlementDecrementResult,
    EntitlementGrant,
    EntitlementHistoryInfo,
    EntitlementIfc,
    EntitlementInfo,
    EntitlementOwnership,
    EntitlementPagingSlicedResult,
    EntitlementPlatformConfigInfo,
    EntitlementPlatformConfigUpdate,
    EntitlementPrechekResult,
    EntitlementRevokeRequest,
    EntitlementSoldRequest,
    EntitlementSoldResult,
    EntitlementSplitRequest,
    EntitlementSplitResult,
    EntitlementTransferRequest,
    EntitlementTransferResult,
    EntitlementUpdate,
    Ownership,
    OwnershipToken,
    PlatformOwnership,
    PsnEntitlementOwnershipRequest,
    PublicEntitlementDecrement,
    RevokeUseCountRequest,
    StackableEntitlementInfo,
    TimedOwnership,
    UserEntitlementHistoryPagingSlicedResult,
    XblEntitlementOwnershipRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class EntitlementsResource:
    """Public entitlements endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def check_my_ownership_any(
        self,
        *,
        app_ids: list[str] | None = None,
        item_ids: list[str] | None = None,
        skus: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[Ownership]:
        """Exists any my active entitlement

        Checks whether the current user has any active entitlement for the specified item IDs, SKUs, or app IDs.

        Required permission: NAMESPACE:{namespace}:ENTITLEMENT [READ]

        Args:
            namespace: Game namespace
            app_ids: Comma-separated list of app IDs to check ownership for.
            item_ids: Comma-separated list of item IDs to check ownership for.
            skus: Comma-separated list of SKUs to check ownership for.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/me/entitlements/ownership/any"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if app_ids is not None:
            for item in app_ids:
                builder = builder.with_query_param("appIds", item)
        if item_ids is not None:
            for item in item_ids:
                builder = builder.with_query_param("itemIds", item)
        if skus is not None:
            for item in skus:
                builder = builder.with_query_param("skus", item)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, Ownership.from_dict)

    async def check_my_ownership_by_app_id(
        self,
        *,
        app_id: str,
        namespace: str | None = None,
    ) -> Result[Ownership]:
        """Checks ownership of a specific app entitlement

        Checks the current user's entitlement ownership for a specific app. The namespace can be the publisher namespace to check ownership in a publisher context.

        Required permission: NAMESPACE:{namespace}:ENTITLEMENT [READ]

        Args:
            namespace: Game namespace
            app_id: Application ID to check ownership for.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/me/entitlements/ownership/byAppId"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("appId", app_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, Ownership.from_dict)

    async def check_my_ownership_by_item_id(
        self,
        *,
        item_id: str,
        entitlement_clazz: str | None = None,
        namespace: str | None = None,
    ) -> Result[TimedOwnership]:
        """Checks ownership of a specific item entitlement

        Checks the current user's entitlement ownership for a specific item. The namespace can be the publisher namespace to check ownership in a publisher context.

        Required permission: NAMESPACE:{namespace}:ENTITLEMENT [READ]

        Args:
            namespace: Game namespace
            entitlement_clazz: Entitlement class to filter by (e.g., APP, GAME, DLC, ENTITLEMENT).
            item_id: Item ID to check ownership for.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/me/entitlements/ownership/byItemId"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if entitlement_clazz is not None:
            builder = builder.with_query_param("entitlementClazz", entitlement_clazz)
        builder = builder.with_query_param("itemId", item_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TimedOwnership.from_dict)

    async def check_my_ownership_by_sku(
        self,
        *,
        sku: str,
        entitlement_clazz: str | None = None,
        namespace: str | None = None,
    ) -> Result[TimedOwnership]:
        """Checks ownership of a specific SKU entitlement

        Checks the current user's entitlement ownership for a specific SKU. The namespace can be the publisher namespace to check ownership in a publisher context.

        Required permission: NAMESPACE:{namespace}:ENTITLEMENT [READ]

        Args:
            namespace: Game namespace
            entitlement_clazz: Entitlement class to filter by (e.g., APP, GAME, DLC, ENTITLEMENT).
            sku: SKU to check ownership for.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/me/entitlements/ownership/bySku"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if entitlement_clazz is not None:
            builder = builder.with_query_param("entitlementClazz", entitlement_clazz)
        builder = builder.with_query_param("sku", sku)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TimedOwnership.from_dict)

    async def get_my_ownership_token(
        self,
        *,
        app_ids: list[str] | None = None,
        item_ids: list[str] | None = None,
        skus: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[OwnershipToken]:
        """Gets an entitlement ownership token

        Generates a signed JWT ownership token for the specified item IDs, SKUs, and app IDs. Verify the token using the JWKS operation at /platform/jwks.

        Required permission: NAMESPACE:{namespace}:ENTITLEMENT [READ]

        Args:
            namespace: Game namespace
            app_ids: Comma-separated list of app IDs to include in the ownership token.
            item_ids: Comma-separated list of item IDs to include in the ownership token.
            skus: Comma-separated list of SKUs to include in the ownership token.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/me/entitlements/ownershipToken"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if app_ids is not None:
            for item in app_ids:
                builder = builder.with_query_param("appIds", item)
        if item_ids is not None:
            for item in item_ids:
                builder = builder.with_query_param("itemIds", item)
        if skus is not None:
            for item in skus:
                builder = builder.with_query_param("skus", item)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OwnershipToken.from_dict)

    async def list(
        self,
        *,
        user_id: str,
        app_type: str | None = None,
        entitlement_clazz: str | None = None,
        entitlement_name: str | None = None,
        features: list[str] | None = None,
        item_id: list[str] | None = None,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[EntitlementPagingSlicedResult]:
        """Queries entitlements for a user

        Queries entitlements for a user, with optional filtering by app type, entitlement class, name, features, or item. Returns paginated results using offset and limit.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            app_type: Filters entitlements by application type.
            entitlement_clazz: Filters entitlements by class (e.g., APP, GAME, DLC, ENTITLEMENT).
            entitlement_name: Filters entitlements by name.
            features: Filters entitlements by feature tags.
            item_id: Filters entitlements by item ID.
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/entitlements"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if app_type is not None:
            builder = builder.with_query_param("appType", app_type)
        if entitlement_clazz is not None:
            builder = builder.with_query_param("entitlementClazz", entitlement_clazz)
        if entitlement_name is not None:
            builder = builder.with_query_param("entitlementName", entitlement_name)
        if features is not None:
            for item in features:
                builder = builder.with_query_param("features", item)
        if item_id is not None:
            for item in item_id:
                builder = builder.with_query_param("itemId", item)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, EntitlementPagingSlicedResult.from_dict)

    async def get_app(
        self,
        *,
        user_id: str,
        app_id: str,
        namespace: str | None = None,
    ) -> Result[AppEntitlementInfo]:
        """Retrieves a user's app entitlement by app ID

        Get user app entitlement by appId.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            app_id: Application ID to look up the entitlement for.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/entitlements/byAppId"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        builder = builder.with_query_param("appId", app_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AppEntitlementInfo.from_dict)

    async def list_by_app_type(
        self,
        *,
        user_id: str,
        app_type: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[AppEntitlementPagingSlicedResult]:
        """Queries a user's app entitlements by application type

        Query app entitlements by appType. Other detail info: Returns: app entitlement pagination

        Required permission: NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            limit: Number of results to return
            offset: Number of results to skip for pagination
            app_type: Application type to filter entitlements by (e.g., GAME, DLC, SOFTWARE).
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/entitlements/byAppType"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        builder = builder.with_query_param("appType", app_type)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AppEntitlementPagingSlicedResult.from_dict)

    async def bulk_get(
        self,
        *,
        user_id: str,
        available_platform_only: bool | None = None,
        ids: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[list[EntitlementInfo]]:
        """Retrieves user entitlements by their identifiers

        Get user entitlements by ids.. Other detail info: Returns: entitlement list

        Required permission: NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            available_platform_only: When true, returns only entitlements available on the current platform.
            ids: Comma-separated list of entitlement IDs to retrieve.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/entitlements/byIds"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if available_platform_only is not None:
            builder = builder.with_query_param(
                "availablePlatformOnly", available_platform_only
            )
        if ids is not None:
            for item in ids:
                builder = builder.with_query_param("ids", item)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [EntitlementInfo.from_dict(x) for x in d])

    async def get_history(
        self,
        *,
        user_id: str,
        end_date: str | None = None,
        entitlement_clazz: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        start_date: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[UserEntitlementHistoryPagingSlicedResult]]:
        """Retrieves entitlement history for a user

        Retrieves the entitlement history for a user. Returns paginated results using offset and limit.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            end_date: Allowed format: \\d{4}-\\d{2}-\\d{2}T\\d{2}:\\d{2}:\\d{2}Z
            entitlement_clazz: Filters history by entitlement class (e.g., APP, GAME, DLC, ENTITLEMENT).
            limit: Number of results to return
            offset: Number of results to skip for pagination
            start_date: Allowed format: \\d{4}-\\d{2}-\\d{2}T\\d{2}:\\d{2}:\\d{2}Z
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/entitlements/history"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if end_date is not None:
            builder = builder.with_query_param("endDate", end_date)
        if entitlement_clazz is not None:
            builder = builder.with_query_param("entitlementClazz", entitlement_clazz)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if start_date is not None:
            builder = builder.with_query_param("startDate", start_date)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [
                UserEntitlementHistoryPagingSlicedResult.from_dict(x) for x in d
            ],
        )

    async def check_ownership_any(
        self,
        *,
        user_id: str,
        app_ids: list[str] | None = None,
        item_ids: list[str] | None = None,
        skus: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[Ownership]:
        """Exists any user active entitlement

        Checks whether a user has any active entitlement for the specified item IDs, SKUs, or app IDs.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            app_ids: Comma-separated list of app IDs to check ownership for.
            item_ids: Comma-separated list of item IDs to check ownership for.
            skus: Comma-separated list of SKUs to check ownership for.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/entitlements/ownership/any"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if app_ids is not None:
            for item in app_ids:
                builder = builder.with_query_param("appIds", item)
        if item_ids is not None:
            for item in item_ids:
                builder = builder.with_query_param("itemIds", item)
        if skus is not None:
            for item in skus:
                builder = builder.with_query_param("skus", item)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, Ownership.from_dict)

    async def check_ownership_by_app_id(
        self,
        *,
        user_id: str,
        app_id: str,
        namespace: str | None = None,
    ) -> Result[Ownership]:
        """Checks a user's ownership of a specific app entitlement

        Get user app entitlement ownership by appId.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            app_id: Application ID to check ownership for.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/entitlements/ownership/byAppId"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        builder = builder.with_query_param("appId", app_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, Ownership.from_dict)

    async def check_ownership_by_item_id(
        self,
        *,
        user_id: str,
        item_id: str,
        entitlement_clazz: str | None = None,
        namespace: str | None = None,
    ) -> Result[TimedOwnership]:
        """Checks a user's entitlement ownership for a specific item

        Get user entitlement ownership by itemId.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            entitlement_clazz: Entitlement class to filter by.
            item_id: Item ID to check ownership for.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/entitlements/ownership/byItemId"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if entitlement_clazz is not None:
            builder = builder.with_query_param("entitlementClazz", entitlement_clazz)
        builder = builder.with_query_param("itemId", item_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TimedOwnership.from_dict)

    async def check_ownership_by_item_ids(
        self,
        *,
        user_id: str,
        ids: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[list[EntitlementOwnership]]:
        """Checks a user's entitlement ownership for multiple items

        Get user entitlement ownership by itemIds.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT[READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            ids: Comma-separated list of item IDs to check ownership for.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/entitlements/ownership/byItemIds"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if ids is not None:
            for item in ids:
                builder = builder.with_query_param("ids", item)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [EntitlementOwnership.from_dict(x) for x in d]
        )

    async def check_ownership_by_sku(
        self,
        *,
        user_id: str,
        sku: str,
        entitlement_clazz: str | None = None,
        namespace: str | None = None,
    ) -> Result[TimedOwnership]:
        """Checks a user's entitlement ownership for a specific SKU

        Get user entitlement ownership by sku.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            entitlement_clazz: Entitlement class to filter by.
            sku: Item SKU to check ownership for.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/entitlements/ownership/bySku"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if entitlement_clazz is not None:
            builder = builder.with_query_param("entitlementClazz", entitlement_clazz)
        builder = builder.with_query_param("sku", sku)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TimedOwnership.from_dict)

    async def get(
        self,
        *,
        entitlement_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[EntitlementInfo]:
        """Retrieves a user entitlement by ID

        Get user entitlement. Other detail info: Returns: entitlement

        Required permission: NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [READ]

        Args:
            entitlement_id: Entitlement ID.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/entitlements/{entitlementId}"
            )
            .with_bearer_token()
            .with_path_param("entitlementId", entitlement_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, EntitlementInfo.from_dict)

    async def consume(
        self,
        *,
        entitlement_id: str,
        user_id: str,
        body: PublicEntitlementDecrement | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[EntitlementDecrementResult]:
        """Consumes a user entitlement

        Decrements the use count of a user entitlement. If the use count reaches 0, the entitlement status changes to CONSUMED. For OPTIONBOX entitlements, include the item ID in the request options.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [UPDATE]

        Args:
            entitlement_id: Entitlement ID.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/entitlements/{entitlementId}/decrement"
            )
            .with_bearer_token()
            .with_path_param("entitlementId", entitlement_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, EntitlementDecrementResult.from_dict)

    async def sell(
        self,
        *,
        entitlement_id: str,
        user_id: str,
        body: EntitlementSoldRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[EntitlementSoldResult]:
        """Sells a user entitlement

        Marks a user entitlement as sold. For consumable entitlements with a use count of 0, the status changes to CONSUMED. For durable entitlements, the status changes to SOLD.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [UPDATE]

        Args:
            entitlement_id: Entitlement ID.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/entitlements/{entitlementId}/sell"
            )
            .with_bearer_token()
            .with_path_param("entitlementId", entitlement_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, EntitlementSoldResult.from_dict)

    async def split(
        self,
        *,
        entitlement_id: str,
        user_id: str,
        body: EntitlementSplitRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[EntitlementSplitResult]:
        """Splits a user entitlement into two

        Splits a specified use count from an entitlement and creates a new entitlement with the split use count. Returns the updated entitlement.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [UPDATE]

        Args:
            entitlement_id: Entitlement ID.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/entitlements/{entitlementId}/split"
            )
            .with_bearer_token()
            .with_path_param("entitlementId", entitlement_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, EntitlementSplitResult.from_dict)

    async def transfer(
        self,
        *,
        entitlement_id: str,
        user_id: str,
        body: EntitlementTransferRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[EntitlementTransferResult]:
        """Transfers use count from one entitlement to another

        Transfers a specified use count from one entitlement to another. Returns the updated entitlement.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [UPDATE]

        Args:
            entitlement_id: Source entitlement ID.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/entitlements/{entitlementId}/transfer"
            )
            .with_bearer_token()
            .with_path_param("entitlementId", entitlement_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, EntitlementTransferResult.from_dict)


class AdminEntitlementsResource:
    """Admin entitlements endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_all(
        self,
        *,
        active_only: bool | None = None,
        app_type: str | None = None,
        entitlement_clazz: str | None = None,
        entitlement_name: str | None = None,
        item_id: list[str] | None = None,
        limit: int | None = None,
        offset: int | None = None,
        origin: str | None = None,
        user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[EntitlementPagingSlicedResult]:
        """Queries entitlements across the namespace

        Lists entitlements across the namespace. Supports filtering by user, item, entitlement class, and origin. Returns paginated results using offset and limit.

        Required permission: ADMIN:NAMESPACE:{namespace}:ENTITLEMENT [READ]

        Args:
            namespace: Game namespace
            active_only: Filters results to active entitlements only when true.
            app_type: Application type to filter entitlements by.
            entitlement_clazz: Entitlement class to filter results by.
            entitlement_name: Entitlement name to filter results by.
            item_id: Item identifier to filter entitlements by.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            origin: Platform origin to filter entitlements by.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/entitlements"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        if app_type is not None:
            builder = builder.with_query_param("appType", app_type)
        if entitlement_clazz is not None:
            builder = builder.with_query_param("entitlementClazz", entitlement_clazz)
        if entitlement_name is not None:
            builder = builder.with_query_param("entitlementName", entitlement_name)
        if item_id is not None:
            for item in item_id:
                builder = builder.with_query_param("itemId", item)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if origin is not None:
            builder = builder.with_query_param("origin", origin)
        if user_id is not None:
            builder = builder.with_query_param("userId", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, EntitlementPagingSlicedResult.from_dict)

    async def list_all_by_item_ids(
        self,
        *,
        active_only: bool | None = None,
        item_ids: list[str] | None = None,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[EntitlementPagingSlicedResult]:
        """Queries entitlements filtered by item identifiers

        Lists entitlements matching one or more item identifiers. Returns paginated results using offset and limit.

        Required permission: ADMIN:NAMESPACE:{namespace}:ENTITLEMENT [READ]

        Args:
            namespace: Game namespace
            active_only: Filters results to active entitlements only when true.
            item_ids: Comma-separated list of item identifiers to filter by.
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/entitlements/byItemIds"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        if item_ids is not None:
            for item in item_ids:
                builder = builder.with_query_param("itemIds", item)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, EntitlementPagingSlicedResult.from_dict)

    async def enable_origin(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[EntitlementConfigInfo]:
        """Enables the entitlement origin tracking feature

        Enable Entitlement origin feature. Other detail info: Returns: entitlement info

        Required permission: ADMIN:NAMESPACE:{namespace}:ENTITLEMENT:CONFIG[UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/entitlements/config/entitlementOrigin/enable"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, EntitlementConfigInfo.from_dict)

    async def get_config_info(
        self,
        *,
        without_cache: bool | None = None,
        namespace: str | None = None,
    ) -> Result[EntitlementConfigInfo]:
        """Retrieves entitlement configuration information

        Get entitlement config info. Other detail info: Returns: entitlement info

        Required permission: ADMIN:NAMESPACE:{namespace}:ENTITLEMENT:CONFIG[READ]

        Args:
            namespace: Game namespace
            without_cache: When true, bypasses the cache and fetches the latest configuration directly.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/entitlements/config/info"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if without_cache is not None:
            builder = builder.with_query_param("withoutCache", without_cache)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, EntitlementConfigInfo.from_dict)

    async def bulk_grant(
        self,
        *,
        body: BulkEntitlementGrantRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[BulkEntitlementGrantResult]:
        """Grants entitlements to multiple users in bulk

        Grants entitlements to multiple users in a single request. Any skipped grant counts as a failure. Supports APP, INGAMEITEM, CODE, SUBSCRIPTION, MEDIA, OPTIONBOX, and LOOTBOX item types.

        Required permission: ADMIN:NAMESPACE:{namespace}:ENTITLEMENT [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/entitlements/grant"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, BulkEntitlementGrantResult.from_dict)

    async def bulk_revoke(
        self,
        *,
        body: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[BulkEntitlementRevokeResult]:
        """Revokes entitlements in bulk by their identifiers

        Revokes entitlements in bulk by their identifiers. Skipped revocations count as failures.

        Required permission: ADMIN:NAMESPACE:{namespace}:ENTITLEMENT [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/entitlements/revoke"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, BulkEntitlementRevokeResult.from_dict)

    async def get_by_id(
        self,
        *,
        entitlement_id: str,
        namespace: str | None = None,
    ) -> Result[EntitlementInfo]:
        """Retrieves an entitlement by its identifier

        Get entitlement. Other detail info: Returns: entitlement

        Required permission: ADMIN:NAMESPACE:{namespace}:ENTITLEMENT [READ]

        Args:
            entitlement_id: Entitlement identifier.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/entitlements/{entitlementId}"
            )
            .with_bearer_token()
            .with_path_param("entitlementId", entitlement_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, EntitlementInfo.from_dict)

    async def check_playstation_ownership(
        self,
        *,
        entitlement_label: str,
        body: PsnEntitlementOwnershipRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[Ownership]:
        """Checks PSN entitlement ownership by entitlement label

        Get user psn entitlement ownership by entitlement label.

        Required permission: ADMIN:NAMESPACE:{namespace}:INTEGRATION [READ]

        Args:
            entitlement_label: PSN entitlement label to check ownership for.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/platforms/psn/entitlements/{entitlementLabel}/ownership"
            )
            .with_bearer_token()
            .with_path_param("entitlementLabel", entitlement_label)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, Ownership.from_dict)

    async def check_xbox_ownership(
        self,
        *,
        product_sku: str,
        body: XblEntitlementOwnershipRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[PlatformOwnership]:
        """Checks Xbox entitlement ownership by product SKU

        Get Xbox entitlement ownership by product sku.

        Required permission: ADMIN:NAMESPACE:{namespace}:INTEGRATION [READ]

        Args:
            namespace: Game namespace
            product_sku: Xbox product SKU to check ownership for.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/platforms/xbl/entitlements/{productSku}/ownership"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("productSku", product_sku)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PlatformOwnership.from_dict)

    async def get_config(
        self,
        *,
        platform: str,
        namespace: str | None = None,
    ) -> Result[EntitlementPlatformConfigInfo]:
        """Retrieves the platform entitlement config list

        Get platform entitlement config list. Other detail info: Returns: entitlement info

        Required permission: ADMIN:NAMESPACE:{namespace}:ENTITLEMENT:CONFIG[READ]

        Args:
            namespace: Game namespace
            platform: Platform identifier (e.g., Steam, PlayStation, Xbox).
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/platforms/{platform}/entitlement/config"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platform", platform)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, EntitlementPlatformConfigInfo.from_dict)

    async def update_config(
        self,
        *,
        platform: str,
        body: EntitlementPlatformConfigUpdate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[EntitlementPlatformConfigInfo]:
        """Updates the platform entitlement config

        Update platform entitlement config. Other detail info: Returns: platform entitlement config

        Required permission: ADMIN:NAMESPACE:{namespace}:ENTITLEMENT:CONFIG[UPDATE]

        Args:
            namespace: Game namespace
            platform: Platform identifier to update the config for.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/platforms/{platform}/entitlement/config"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platform", platform)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, EntitlementPlatformConfigInfo.from_dict)

    async def list(
        self,
        *,
        user_id: str,
        active_only: bool | None = None,
        app_type: str | None = None,
        collection_id: str | None = None,
        entitlement_clazz: str | None = None,
        entitlement_name: str | None = None,
        features: list[str] | None = None,
        fuzzy_match_name: bool | None = None,
        ignore_active_date: bool | None = None,
        item_id: list[str] | None = None,
        limit: int | None = None,
        offset: int | None = None,
        origin: str | None = None,
        namespace: str | None = None,
    ) -> Result[EntitlementPagingSlicedResult]:
        """Queries user entitlements

        Queries entitlements for a specific user. Returns paginated results using offset and limit.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            active_only: When true, returns only active entitlements.
            app_type: Application type filter.
            collection_id: Collection identifier filter.
            entitlement_clazz: Entitlement class filter.
            entitlement_name: Entitlement name filter.
            features: Feature tag filter.
            fuzzy_match_name: When true, uses fuzzy matching for the entitlement name.
            ignore_active_date: This param will work only with activeOnly=true. When fetching entitlement with active status, this param will ignore the startDate and endDate of an entitlement.
            item_id: Item identifier filter.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            origin: Entitlement origin filter.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/entitlements"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        if app_type is not None:
            builder = builder.with_query_param("appType", app_type)
        if collection_id is not None:
            builder = builder.with_query_param("collectionId", collection_id)
        if entitlement_clazz is not None:
            builder = builder.with_query_param("entitlementClazz", entitlement_clazz)
        if entitlement_name is not None:
            builder = builder.with_query_param("entitlementName", entitlement_name)
        if features is not None:
            for item in features:
                builder = builder.with_query_param("features", item)
        if fuzzy_match_name is not None:
            builder = builder.with_query_param("fuzzyMatchName", fuzzy_match_name)
        if ignore_active_date is not None:
            builder = builder.with_query_param("ignoreActiveDate", ignore_active_date)
        if item_id is not None:
            for item in item_id:
                builder = builder.with_query_param("itemId", item)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if origin is not None:
            builder = builder.with_query_param("origin", origin)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, EntitlementPagingSlicedResult.from_dict)

    async def grant(
        self,
        *,
        user_id: str,
        body: list[EntitlementGrant] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[list[StackableEntitlementInfo]]:
        """Grants entitlements to a user

        Grants entitlements to a user for supported item types: APP, INGAMEITEM, CODE, SUBSCRIPTION, MEDIA, OPTIONBOX, and LOOTBOX. The operation skips unsupported item types. Use the fulfillment operation to grant other item types such as COINS.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/entitlements"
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
            response.ok, lambda d: [StackableEntitlementInfo.from_dict(x) for x in d]
        )

    async def get_app(
        self,
        *,
        user_id: str,
        app_id: str,
        active_only: bool | None = None,
        namespace: str | None = None,
    ) -> Result[AppEntitlementInfo]:
        """Retrieves user app entitlement by app ID

        Get user app entitlement by appId.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            active_only: When true, returns only active entitlements.
            app_id: Application identifier filter.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/entitlements/byAppId"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        builder = builder.with_query_param("appId", app_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AppEntitlementInfo.from_dict)

    async def list_by_app_type(
        self,
        *,
        user_id: str,
        app_type: str,
        active_only: bool | None = None,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[AppEntitlementPagingSlicedResult]:
        """Queries app entitlements by app type

        Query app entitlements by appType. Other detail info: Returns: app entitlement pagination

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            active_only: When true, returns only active entitlements.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            app_type: Application type filter.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/entitlements/byAppType"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        builder = builder.with_query_param("appType", app_type)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AppEntitlementPagingSlicedResult.from_dict)

    async def bulk_get(
        self,
        *,
        user_id: str,
        ids: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[list[EntitlementInfo]]:
        """Retrieves user entitlements by IDs

        Get user entitlements by ids. This will return all entitlements regardless of its status Other detail info: Returns: entitlement list

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            ids: Comma-separated list of entitlement identifiers.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/entitlements/byIds"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if ids is not None:
            for item in ids:
                builder = builder.with_query_param("ids", item)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [EntitlementInfo.from_dict(x) for x in d])

    async def get_item(
        self,
        *,
        user_id: str,
        item_id: str,
        active_only: bool | None = None,
        entitlement_clazz: str | None = None,
        platform: str | None = None,
        namespace: str | None = None,
    ) -> Result[EntitlementInfo]:
        """Retrieves user entitlement by item ID

        Get user entitlement by itemId.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            active_only: When true, returns only active entitlements.
            entitlement_clazz: Entitlement class filter.
            platform: Platform filter.
            item_id: Item identifier filter.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/entitlements/byItemId"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        if entitlement_clazz is not None:
            builder = builder.with_query_param("entitlementClazz", entitlement_clazz)
        if platform is not None:
            builder = builder.with_query_param("platform", platform)
        builder = builder.with_query_param("itemId", item_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, EntitlementInfo.from_dict)

    async def list_items(
        self,
        *,
        user_id: str,
        ids: list[str] | None = None,
        platform: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[EntitlementInfo]]:
        """Retrieves user entitlements by item IDs

        Get user entitlements by itemIds.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT[READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            ids: Comma-separated list of item identifiers.
            platform: Platform filter.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/entitlements/byItemIds"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if ids is not None:
            for item in ids:
                builder = builder.with_query_param("ids", item)
        if platform is not None:
            builder = builder.with_query_param("platform", platform)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [EntitlementInfo.from_dict(x) for x in d])

    async def get_sku(
        self,
        *,
        user_id: str,
        sku: str,
        active_only: bool | None = None,
        entitlement_clazz: str | None = None,
        platform: str | None = None,
        namespace: str | None = None,
    ) -> Result[EntitlementInfo]:
        """Retrieves user entitlement by SKU

        Get user entitlement by sku.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            active_only: When true, returns only active entitlements.
            entitlement_clazz: Entitlement class filter.
            platform: Platform filter.
            sku: Item SKU filter.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/entitlements/bySku"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        if entitlement_clazz is not None:
            builder = builder.with_query_param("entitlementClazz", entitlement_clazz)
        if platform is not None:
            builder = builder.with_query_param("platform", platform)
        builder = builder.with_query_param("sku", sku)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, EntitlementInfo.from_dict)

    async def check_ownership_any(
        self,
        *,
        user_id: str,
        app_ids: list[str] | None = None,
        item_ids: list[str] | None = None,
        platform: str | None = None,
        skus: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[Ownership]:
        """Exists any user active entitlement

        Exists any user active entitlement of specified itemIds, skus and appIds

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            app_ids: Application identifier filter.
            item_ids: Item identifier filter.
            platform: Platform filter.
            skus: Item SKU filter.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/entitlements/ownership/any"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if app_ids is not None:
            for item in app_ids:
                builder = builder.with_query_param("appIds", item)
        if item_ids is not None:
            for item in item_ids:
                builder = builder.with_query_param("itemIds", item)
        if platform is not None:
            builder = builder.with_query_param("platform", platform)
        if skus is not None:
            for item in skus:
                builder = builder.with_query_param("skus", item)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, Ownership.from_dict)

    async def check_ownership_any_item(
        self,
        *,
        user_id: str,
        item_ids: list[str],
        platform: str | None = None,
        namespace: str | None = None,
    ) -> Result[Ownership]:
        """Exists any user active entitlement

        Exists any user active entitlement of specified items.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            platform: Platform filter.
            item_ids: Item identifier filter.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/entitlements/ownership/anyOf"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if platform is not None:
            builder = builder.with_query_param("platform", platform)
        for item in item_ids:
            builder = builder.with_query_param("itemIds", item)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, Ownership.from_dict)

    async def check_ownership_by_app_id(
        self,
        *,
        user_id: str,
        app_id: str,
        namespace: str | None = None,
    ) -> Result[Ownership]:
        """Retrieves user app entitlement ownership by app ID

        Get user app entitlement ownership by appId.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            app_id: Application identifier.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/entitlements/ownership/byAppId"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        builder = builder.with_query_param("appId", app_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, Ownership.from_dict)

    async def check_ownership_by_item_id(
        self,
        *,
        user_id: str,
        item_id: str,
        entitlement_clazz: str | None = None,
        platform: str | None = None,
        namespace: str | None = None,
    ) -> Result[TimedOwnership]:
        """Retrieves user entitlement ownership by item ID

        Get user entitlement ownership by itemId.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            entitlement_clazz: Entitlement class filter.
            platform: Platform filter.
            item_id: Item identifier.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/entitlements/ownership/byItemId"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if entitlement_clazz is not None:
            builder = builder.with_query_param("entitlementClazz", entitlement_clazz)
        if platform is not None:
            builder = builder.with_query_param("platform", platform)
        builder = builder.with_query_param("itemId", item_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TimedOwnership.from_dict)

    async def check_ownership_by_item_ids(
        self,
        *,
        user_id: str,
        ids: list[str] | None = None,
        platform: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[EntitlementOwnership]]:
        """Retrieves user entitlement ownership by item IDs

        Get user entitlement ownership by itemIds.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT[READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            ids: Comma-separated list of item identifiers.
            platform: Platform filter.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/entitlements/ownership/byItemIds"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if ids is not None:
            for item in ids:
                builder = builder.with_query_param("ids", item)
        if platform is not None:
            builder = builder.with_query_param("platform", platform)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [EntitlementOwnership.from_dict(x) for x in d]
        )

    async def check_ownership_by_sku(
        self,
        *,
        user_id: str,
        sku: str,
        entitlement_clazz: str | None = None,
        platform: str | None = None,
        namespace: str | None = None,
    ) -> Result[TimedOwnership]:
        """Retrieves user entitlement ownership by SKU

        Get user entitlement ownership by sku.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            entitlement_clazz: Entitlement class filter.
            platform: Platform filter.
            sku: Item SKU filter.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/entitlements/ownership/bySku"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if entitlement_clazz is not None:
            builder = builder.with_query_param("entitlementClazz", entitlement_clazz)
        if platform is not None:
            builder = builder.with_query_param("platform", platform)
        builder = builder.with_query_param("sku", sku)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TimedOwnership.from_dict)

    async def revoke_all(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[BulkOperationResult]:
        """Revokes all entitlements for a user

        Revoke all entitlements of a user (This API is for testing purpose only) Other detail info: Returns: revoked entitlements count

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/entitlements/revoke"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, BulkOperationResult.from_dict)

    async def revoke_by_ids(
        self,
        *,
        user_id: str,
        entitlement_ids: str,
        namespace: str | None = None,
    ) -> Result[BulkOperationResult]:
        """Revokes user entitlements by IDs

        Revoke user's entitlements by ids. Other detail info: Returns: revoke entitlements count

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            entitlement_ids: Comma-separated list of entitlement identifiers to revoke.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/entitlements/revoke/byIds"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        builder = builder.with_query_param("entitlementIds", entitlement_ids)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, BulkOperationResult.from_dict)

    async def get(
        self,
        *,
        entitlement_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[EntitlementInfo]:
        """Retrieves a user entitlement

        Get user entitlement. Other detail info: Returns: entitlement

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [READ]

        Args:
            entitlement_id: Entitlement identifier to retrieve.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/entitlements/{entitlementId}"
            )
            .with_bearer_token()
            .with_path_param("entitlementId", entitlement_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, EntitlementInfo.from_dict)

    async def update(
        self,
        *,
        entitlement_id: str,
        user_id: str,
        body: EntitlementUpdate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[EntitlementInfo]:
        """Updates a user entitlement

        Updates a user entitlement. Setting the use count of a CONSUMABLE entitlement to 0 changes its status to CONSUMED.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [UPDATE]

        Args:
            entitlement_id: Entitlement identifier to update.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/entitlements/{entitlementId}"
            )
            .with_bearer_token()
            .with_path_param("entitlementId", entitlement_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, EntitlementInfo.from_dict)

    async def consume(
        self,
        *,
        entitlement_id: str,
        user_id: str,
        body: AdminEntitlementDecrement | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[EntitlementDecrementResult]:
        """Consumes a user entitlement

        Consumes a user entitlement. If the use count reaches 0, the entitlement status changes to CONSUMED.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [UPDATE]

        Args:
            entitlement_id: Entitlement identifier to consume.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/entitlements/{entitlementId}/decrement"
            )
            .with_bearer_token()
            .with_path_param("entitlementId", entitlement_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, EntitlementDecrementResult.from_dict)

    async def disable(
        self,
        *,
        entitlement_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[EntitlementInfo]:
        """Disables a user entitlement

        Disable user entitlement if entitlement, only active entitlement can be disable, disabled entitlement can't consume. Like revoke, it will lose the entitlement ownership, except disabled entitlement can enable. Other detail info: Returns: disable entitlement

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [UPDATE]

        Args:
            entitlement_id: Entitlement identifier to disable.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/entitlements/{entitlementId}/disable"
            )
            .with_bearer_token()
            .with_path_param("entitlementId", entitlement_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, EntitlementInfo.from_dict)

    async def enable(
        self,
        *,
        entitlement_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[EntitlementInfo]:
        """Enables a user entitlement

        Enable user entitlement. Other detail info: Returns: enable entitlement

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [UPDATE]

        Args:
            entitlement_id: Entitlement identifier to enable.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/entitlements/{entitlementId}/enable"
            )
            .with_bearer_token()
            .with_path_param("entitlementId", entitlement_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, EntitlementInfo.from_dict)

    async def get_history(
        self,
        *,
        entitlement_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[list[EntitlementHistoryInfo]]:
        """Retrieves user entitlement history

        Get user entitlement histories. Other detail info: Returns: list of entitlement history

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [READ]

        Args:
            entitlement_id: Entitlement identifier to retrieve history for.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/entitlements/{entitlementId}/history"
            )
            .with_bearer_token()
            .with_path_param("entitlementId", entitlement_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [EntitlementHistoryInfo.from_dict(x) for x in d]
        )

    async def revoke(
        self,
        *,
        entitlement_id: str,
        user_id: str,
        body: EntitlementRevokeRequest | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[EntitlementInfo]:
        """Revokes a user entitlement

        Revoke user entitlement. Other detail info: Returns: revoke entitlement

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [UPDATE]

        Args:
            entitlement_id: Entitlement identifier to revoke.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/entitlements/{entitlementId}/revoke"
            )
            .with_bearer_token()
            .with_path_param("entitlementId", entitlement_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, EntitlementInfo.from_dict)

    async def revoke_by_use_count(
        self,
        *,
        entitlement_id: str,
        user_id: str,
        body: RevokeUseCountRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[EntitlementIfc]:
        """Revokes a specified use count of a user entitlement

        Revoke specified count of user entitlement. Other detail info: Returns: The revoked entitlement

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [UPDATE]

        Args:
            entitlement_id: Entitlement identifier to revoke use count from.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/entitlements/{entitlementId}/revoke/byUseCount"
            )
            .with_bearer_token()
            .with_path_param("entitlementId", entitlement_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, EntitlementIfc.from_dict)

    async def check_revocation(
        self,
        *,
        entitlement_id: str,
        user_id: str,
        quantity: int,
        namespace: str | None = None,
    ) -> Result[EntitlementPrechekResult]:
        """Checks if a user entitlement is eligible for use-count revocation

        Checks whether a specified use count of a user entitlement is eligible for revocation without performing it.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT [CREATE]

        Args:
            entitlement_id: Entitlement identifier to check revocability for.
            namespace: Game namespace
            user_id: AccelByte user ID
            quantity: Number of use counts to check for revocability.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/entitlements/{entitlementId}/revoke/byUseCount/preCheck"
            )
            .with_bearer_token()
            .with_path_param("entitlementId", entitlement_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        builder = builder.with_query_param("quantity", quantity)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, EntitlementPrechekResult.from_dict)

    async def sell(
        self,
        *,
        entitlement_id: str,
        user_id: str,
        body: AdminEntitlementSoldRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[EntitlementSoldResult]:
        """Sells a user entitlement

        Sells a user entitlement. For consumable entitlements with useCount 0, the status transitions to CONSUMED. For durable entitlements, the status transitions to SOLD.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:ENTITLEMENT[UPDATE]

        Args:
            entitlement_id: Entitlement identifier to sell.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/entitlements/{entitlementId}/sell"
            )
            .with_bearer_token()
            .with_path_param("entitlementId", entitlement_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, EntitlementSoldResult.from_dict)
