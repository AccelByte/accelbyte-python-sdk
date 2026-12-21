# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    EpicGamesDLCSyncRequest,
    PlayStationDLCSyncMultiServiceLabelsRequest,
    PlayStationDLCSyncRequest,
    SimpleUserDLCRewardContentsResponse,
    SteamDLCSyncRequest,
    UserDLC,
    UserDLCRecord,
    XblDLCSyncRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class DlcRecordsResource:
    """Public dlc-records endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def sync_epicgames(
        self,
        *,
        user_id: str,
        body: EpicGamesDLCSyncRequest | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Syncs Epic Games DLC entitlements for a user

        Sync epic games dlc items

        Required permission: NAMESPACE:{namespace}:USER:{userId}:DLC[UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/dlc/epicgames/sync"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def sync_dlc(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Syncs Oculus DLC entitlements for a user

        Sync oculus dlc

        Required permission: NAMESPACE:{namespace}:USER:{userId}:DLC[UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/dlc/oculus/sync"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def sync_playstation(
        self,
        *,
        user_id: str,
        body: PlayStationDLCSyncRequest | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Syncs PSN Store DLC entitlements for a user

        Synchronize with dlc entitlements in PSN Store.Other detail info: Returns: result of synchronization

        Required permission: NAMESPACE:{namespace}:USER:{userId}:DLC[UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/dlc/psn/sync"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def sync_playstation_multi_label(
        self,
        *,
        user_id: str,
        body: PlayStationDLCSyncMultiServiceLabelsRequest
        | dict[str, Any]
        | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Syncs PSN Store DLC entitlements across multiple service labels

        Syncs PSN Store DLC entitlements for a user across multiple service labels.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:DLC[UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/dlc/psn/sync/multiServiceLabels"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def sync_steam(
        self,
        *,
        user_id: str,
        body: SteamDLCSyncRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Syncs Steam DLC entitlements for a user

        Sync steam dlc

        Required permission: NAMESPACE:{namespace}:USER:{userId}:DLC[UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/dlc/steam/sync"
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

    async def sync_xbox(
        self,
        *,
        user_id: str,
        body: XblDLCSyncRequest | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Syncs Xbox DLC entitlements for a user

        Sync Xbox inventory's dlc items

        Required permission: NAMESPACE:{namespace}:USER:{userId}:DLC[UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/dlc/xbl/sync"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_content(
        self,
        *,
        type_: str,
        include_all_namespaces: bool | None = None,
    ) -> Result[SimpleUserDLCRewardContentsResponse]:
        """Retrieves DLC reward contents for the current user

        Get user dlc reward contents. If includeAllNamespaces is false, will only return the dlc synced from the current namespace Other detail info: Returns: user dlc

        Args:
            include_all_namespaces: Whether to include DLC synced from all namespaces.
            type_: DLC type to filter by.
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/platform/public/users/me/dlc/content")
            .with_bearer_token()
        )
        if include_all_namespaces is not None:
            builder = builder.with_query_param(
                "includeAllNamespaces", include_all_namespaces
            )
        builder = builder.with_query_param("type", type_)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, SimpleUserDLCRewardContentsResponse.from_dict)


class AdminDlcRecordsResource:
    """Admin dlc-records endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_by_platform(
        self,
        *,
        user_id: str,
        type_: str,
        namespace: str | None = None,
    ) -> Result[UserDLC]:
        """Retrieves user DLC by platform

        Get user dlc by platform. Other detail info: Returns: user dlc

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:IAP [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            type_: Platform type to filter DLC by.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/dlc"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        builder = builder.with_query_param("type", type_)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, UserDLC.from_dict)

    async def list(
        self,
        *,
        user_id: str,
        include_all_namespaces: bool | None = None,
        status: str | None = None,
        type_: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[UserDLCRecord]]:
        """Retrieves user DLC records

        Retrieves DLC records for a user. When includeAllNamespaces is true, returns DLC records across all namespaces, which is useful when checking DLC ownership before unlinking a third-party account.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:IAP [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            include_all_namespaces: When true, returns DLC records from all namespaces.
            status: DLC status filter.
            type_: Platform type filter.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/dlc/records"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if include_all_namespaces is not None:
            builder = builder.with_query_param(
                "includeAllNamespaces", include_all_namespaces
            )
        if status is not None:
            builder = builder.with_query_param("status", status)
        if type_ is not None:
            builder = builder.with_query_param("type", type_)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [UserDLCRecord.from_dict(x) for x in d])
