# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    EpicGamesIAPConfigInfo,
    EpicGamesIAPConfigRequest,
    EpicGamesReconcileRequest,
    EpicGamesReconcileResult,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class IapEpicgamesResource:
    """Public iap-epicgames endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def sync_inventory(
        self,
        *,
        user_id: str,
        body: EpicGamesReconcileRequest | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[list[EpicGamesReconcileResult]]:
        """Syncs Epic Games inventory items for a user

        Syncs Epic Games inventory items and fulfills any unmapped entitlements.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:IAP [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/iap/epicgames/sync"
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
            response.ok, lambda d: [EpicGamesReconcileResult.from_dict(x) for x in d]
        )


class AdminIapEpicgamesResource:
    """Admin iap-epicgames endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_config(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[EpicGamesIAPConfigInfo]:
        """Retrieves the Epic Games IAP configuration

        Get epic games iap config. Other detail info: Returns: epic games iap config

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG[READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/epicgames"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, EpicGamesIAPConfigInfo.from_dict)

    async def update_config(
        self,
        *,
        body: EpicGamesIAPConfigRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[EpicGamesIAPConfigInfo]:
        """Updates the Epic Games IAP configuration

        Update epic games iap config. Other detail info: Returns: updated epic games iap config

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/epicgames"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, EpicGamesIAPConfigInfo.from_dict)

    async def delete_config(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes the Epic Games IAP configuration

        Delete epic games iap config.

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG [DELETE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/epicgames"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
