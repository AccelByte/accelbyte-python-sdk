# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    IAPOrderShortInfo,
    ResetJobRequest,
    SteamAbnormalTransactionPagingSlicedResult,
    SteamIAPConfig,
    SteamIAPConfigInfo,
    SteamIAPConfigRequest,
    SteamReportInfoPagingSlicedResult,
    SteamReportJobInfo,
    SteamSyncByTransactionRequest,
    SteamSyncRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class IapSteamResource:
    """Public iap-steam endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def sync_inventory(
        self,
        *,
        user_id: str,
        body: SteamSyncRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Syncs Steam inventory items for a user

        Syncs Steam inventory items and fulfills any unmapped entitlements.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:IAP [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/iap/steam/sync"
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

    async def sync_abnormal_transactions(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[IAPOrderShortInfo]:
        """Syncs abnormal Steam transactions when sync mode is TRANSACTION

        Syncs Steam orders that have abnormal transaction states. This operation only functions when the Steam IAP configuration uses TRANSACTION sync mode.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:IAP [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/iap/steam/syncAbnormalTransaction"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, IAPOrderShortInfo.from_dict)

    async def sync_transaction(
        self,
        *,
        user_id: str,
        body: SteamSyncByTransactionRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[IAPOrderShortInfo]:
        """Syncs a Steam in-app purchase by transaction ID

        Syncs a Steam in-app purchase by transaction ID and fulfills the corresponding item.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:IAP [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/iap/steam/syncByTransaction"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, IAPOrderShortInfo.from_dict)


class AdminIapSteamResource:
    """Admin iap-steam endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_config(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[SteamIAPConfig]:
        """Retrieves the Steam IAP configuration

        Get steam iap config. Other detail info: Returns: steam iap config

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/steam"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, SteamIAPConfig.from_dict)

    async def update_config(
        self,
        *,
        body: SteamIAPConfigRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[SteamIAPConfigInfo]:
        """Updates the Steam IAP configuration

        Update steam iap config. Other detail info: Returns: updated steam iap config

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/steam"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, SteamIAPConfigInfo.from_dict)

    async def delete_config(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes the Steam IAP configuration

        Delete steam iap config.

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG [DELETE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/steam"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_abnormal_transactions(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        order_id: str | None = None,
        steam_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[SteamAbnormalTransactionPagingSlicedResult]:
        """Queries Steam IAP transactions flagged as abnormal

        Lists Steam IAP transactions that Steam flagged as abnormal. Returns paginated results using offset and limit.

        Required permission: ADMIN:NAMESPACE:{namespace}:INTEGRATION [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            order_id: Steam order identifier to filter results by.
            steam_id: Steam user identifier to filter results by.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/steam/abnormal_transactions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if order_id is not None:
            builder = builder.with_query_param("orderId", order_id)
        if steam_id is not None:
            builder = builder.with_query_param("steamId", steam_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, SteamAbnormalTransactionPagingSlicedResult.from_dict)

    async def get_job(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[list[SteamReportJobInfo]]:
        """Retrieves Steam report job information

        Query steam report info

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:IAP [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/steam/job"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [SteamReportJobInfo.from_dict(x) for x in d]
        )

    async def reset_job(
        self,
        *,
        body: ResetJobRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[SteamReportJobInfo]:
        """Resets the Steam report job to a specified time

        Resets the Steam IAP report processing job to start from a specified timestamp.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:IAP [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/steam/job/reset"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, SteamReportJobInfo.from_dict)

    async def get_history(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        order_id: str | None = None,
        process_status: str | None = None,
        steam_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[SteamReportInfoPagingSlicedResult]:
        """Retrieves Steam IAP report processing histories

        Lists Steam IAP report processing histories, sorted by creation time. Returns paginated results using offset and limit.

        Required permission: ADMIN:NAMESPACE:{namespace}:INTEGRATION [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            order_id: Steam order identifier to filter results by.
            process_status: Processing status to filter results by.
            steam_id: Steam user identifier to filter results by.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/steam/report/histories"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if order_id is not None:
            builder = builder.with_query_param("orderId", order_id)
        if process_status is not None:
            builder = builder.with_query_param("processStatus", process_status)
        if steam_id is not None:
            builder = builder.with_query_param("steamId", steam_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, SteamReportInfoPagingSlicedResult.from_dict)

    async def sync_abnormal_transactions(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[IAPOrderShortInfo]:
        """Syncs abnormal Steam transactions by transaction ID

        Syncs abnormal Steam orders by transaction ID. Only works when Steam sync mode is TRANSACTION.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:IAP [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/iap/steam/syncAbnormalTransaction"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, IAPOrderShortInfo.from_dict)

    async def sync_transaction(
        self,
        *,
        user_id: str,
        body: SteamSyncByTransactionRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[IAPOrderShortInfo]:
        """Manually syncs a Steam transaction by ID

        Manually syncs a Steam order by transaction ID. Only works when Steam sync mode is TRANSACTION.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:IAP [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/iap/steam/syncByTransaction"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, IAPOrderShortInfo.from_dict)
