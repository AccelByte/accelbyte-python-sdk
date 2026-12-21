# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    PlayStationIAPConfigInfo,
    PlaystationIAPConfigRequest,
    PlayStationMultiServiceLabelsReconcileRequest,
    PlayStationReconcileRequest,
    PlayStationReconcileResult,
    TestResult,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class IapPlaystationResource:
    """Public iap-playstation endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def sync_store_entitlements(
        self,
        *,
        user_id: str,
        body: PlayStationReconcileRequest | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[list[PlayStationReconcileResult]]:
        """Syncs a user's PSN Store entitlements

        Syncs entitlements from the PlayStation Store and fulfills any unmapped items.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:IAP [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/iap/psn/sync"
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
            response.ok, lambda d: [PlayStationReconcileResult.from_dict(x) for x in d]
        )

    async def sync_store_entitlements_multi(
        self,
        *,
        user_id: str,
        body: PlayStationMultiServiceLabelsReconcileRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[list[PlayStationReconcileResult]]:
        """Syncs PSN Store entitlements across multiple service labels

        Syncs entitlements from the PlayStation Store across multiple service labels and fulfills any unmapped items.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:IAP [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/iap/psn/sync/multiServiceLabels"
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
            response.ok, lambda d: [PlayStationReconcileResult.from_dict(x) for x in d]
        )


class AdminIapPlaystationResource:
    """Admin iap-playstation endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_config(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[PlayStationIAPConfigInfo]:
        """Retrieves the PlayStation IAP configuration

        Get playstation iap config. Other detail info: Returns: playstation iap config

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/playstation"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PlayStationIAPConfigInfo.from_dict)

    async def update_config(
        self,
        *,
        body: PlaystationIAPConfigRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[PlayStationIAPConfigInfo]:
        """Updates the PlayStation IAP configuration

        Update playstation iap config. Other detail info: Returns: updated playstation iap config

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/playstation"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PlayStationIAPConfigInfo.from_dict)

    async def delete_config(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes the PlayStation IAP configuration

        Delete playstation iap config.

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG [DELETE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/playstation"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def validate_existing_config(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[TestResult]:
        """Validates the existing PlayStation IAP configuration

        Validates the currently saved PlayStation IAP configuration and returns test results.

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/playstation/validate"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TestResult.from_dict)

    async def validate_config(
        self,
        *,
        body: PlaystationIAPConfigRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[TestResult]:
        """Validates a PlayStation IAP configuration

        Validates the provided PlayStation IAP configuration and returns test results.

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/playstation/validate"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TestResult.from_dict)
