# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    TwitchIAPConfigInfo,
    TwitchIAPConfigRequest,
    TwitchSyncRequest,
    TwitchSyncResult,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class IapTwitchResource:
    """Public iap-twitch endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def sync_my_drops(
        self,
        *,
        body: TwitchSyncRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[list[TwitchSyncResult]]:
        """Syncs Twitch drop entitlements for the current user

        Sync my game twitch drops entitlements.

        Required permission: NAMESPACE:{namespace}:IAP[UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/me/iap/twitch/sync"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [TwitchSyncResult.from_dict(x) for x in d])

    async def sync_drops(
        self,
        *,
        user_id: str,
        body: TwitchSyncRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Syncs Twitch Drops entitlements for a user

        Syncs Twitch Drops entitlements and fulfills any unmapped items.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:IAP [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/iap/twitch/sync"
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


class AdminIapTwitchResource:
    """Admin iap-twitch endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_config(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[TwitchIAPConfigInfo]:
        """Retrieves the Twitch IAP configuration

        Get twitch iap config. Other detail info: Returns: twitch iap config

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/twitch"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TwitchIAPConfigInfo.from_dict)

    async def update_config(
        self,
        *,
        body: TwitchIAPConfigRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[TwitchIAPConfigInfo]:
        """Updates the Twitch IAP configuration

        Update twitch iap config. Other detail info: Returns: updated twitch iap config

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/twitch"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TwitchIAPConfigInfo.from_dict)

    async def delete_config(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes the Twitch IAP configuration

        Delete twitch iap config.

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG [DELETE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/twitch"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def sync_drops(
        self,
        *,
        user_id: str,
        body: TwitchSyncRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Sync twitch drops entitlements with App Token.

        Sync twitch drops entitlements. &lt;b&gt;rate limit: 800 req/minutes. &lt;/b&gt;&lt;p&gt;&lt;li&gt;&lt;i&gt;Returns&lt;/i&gt;: &lt;/li&gt;&lt;/ul&gt;

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:IAP [UPDATE]
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/iap/twitch/sync"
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
