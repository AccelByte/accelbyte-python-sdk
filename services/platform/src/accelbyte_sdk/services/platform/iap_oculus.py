# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    OculusIAPConfigInfo,
    OculusIAPConfigRequest,
    OculusReconcileResult,
    OculusSubscriptionSyncRequest,
    ThirdPartySubscriptionTransactionInfo,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class IapOculusResource:
    """Public iap-oculus endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def sync_subscriptions(
        self,
        *,
        user_id: str,
        body: OculusSubscriptionSyncRequest | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[list[ThirdPartySubscriptionTransactionInfo]]:
        """Syncs a Meta Quest subscription transaction for a user

        Returns existing subscription transaction information for a Meta Quest subscription.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:IAP [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/iap/oculus/subscription/sync"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ThirdPartySubscriptionTransactionInfo.from_dict(x) for x in d],
        )

    async def sync_consumable(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[list[OculusReconcileResult]]:
        """Syncs Oculus entitlements for a user

        Syncs Oculus entitlements and fulfills any unmapped items.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:IAP [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/iap/oculus/sync"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [OculusReconcileResult.from_dict(x) for x in d]
        )


class AdminIapOculusResource:
    """Admin iap-oculus endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_config(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[OculusIAPConfigInfo]:
        """Retrieves the Oculus IAP configuration

        Get oculus iap config. Other detail info: Returns: steam iap config

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/oculus"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OculusIAPConfigInfo.from_dict)

    async def update_config(
        self,
        *,
        body: OculusIAPConfigRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[OculusIAPConfigInfo]:
        """Updates the Oculus IAP configuration

        Update oculus iap config. Other detail info: Returns: updated steam iap config

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/oculus"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OculusIAPConfigInfo.from_dict)

    async def delete_config(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes the Oculus IAP configuration

        Delete oculus iap config.

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG [DELETE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/oculus"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def sync_subscriptions(
        self,
        *,
        user_id: str,
        body: OculusSubscriptionSyncRequest | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[list[ThirdPartySubscriptionTransactionInfo]]:
        """Syncs Meta Quest subscription for a user

        Returns existing subscription transaction information from Meta Quest.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:IAP [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/iap/oculus/subscription/sync"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ThirdPartySubscriptionTransactionInfo.from_dict(x) for x in d],
        )
