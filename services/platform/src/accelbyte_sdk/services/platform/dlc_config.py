# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    DLCConfigRewardShortInfo,
    DLCItemConfigHistoryResult,
    DLCItemConfigInfo,
    DLCItemConfigUpdate,
    PlatformDLCConfigInfo,
    PlatformDLCConfigUpdate,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class DlcConfigResource:
    """Public dlc-config endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_durable_reward_map(
        self,
        *,
        dlc_type: str,
        namespace: str | None = None,
    ) -> Result[DLCConfigRewardShortInfo]:
        """Retrieves a DLC durable reward mapping

        Get dlc reward simple map, only return the sku of durable item reward.

        Args:
            namespace: Game namespace
            dlc_type: DLC platform type to filter the reward map by.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/dlc/rewards/durable/map"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("dlcType", dlc_type)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, DLCConfigRewardShortInfo.from_dict)


class AdminDlcConfigResource:
    """Admin dlc-config endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_item_history(
        self,
        *,
        dlc_id: str,
        namespace: str | None = None,
    ) -> Result[DLCItemConfigHistoryResult]:
        """Retrieves the DLC item configuration history

        Get DLC item config history.

        Required permission: ADMIN:NAMESPACE:{namespace}:DLC:CONFIG [READ]

        Args:
            namespace: Game namespace
            dlc_id: DLC item identifier to filter the configuration history.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/dlc/config/history"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("dlcId", dlc_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, DLCItemConfigHistoryResult.from_dict)

    async def restore_item(
        self,
        *,
        id_: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Restores a DLC item configuration from a historical snapshot

        Restore DLC item config history.

        Required permission: ADMIN:NAMESPACE:{namespace}:DLC:CONFIG [UPDATE]

        Args:
            id_: Identifier of the historical configuration record to restore.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/dlc/config/history/{id}/restore"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_items(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[DLCItemConfigInfo]:
        """Retrieves the DLC item configuration

        Get DLC item config.

        Required permission: ADMIN:NAMESPACE:{namespace}:DLC:CONFIG [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/dlc/config/item"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, DLCItemConfigInfo.from_dict)

    async def update_item(
        self,
        *,
        body: DLCItemConfigUpdate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[DLCItemConfigInfo]:
        """Updates the DLC item configuration

        Update DLC item config. Other detail info: Returns: updated DLC item config

        Required permission: ADMIN:NAMESPACE:{namespace}:DLC:CONFIG [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/dlc/config/item"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, DLCItemConfigInfo.from_dict)

    async def delete_item(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a DLC item configuration

        Delete a DLC item config.

        Required permission: ADMIN:NAMESPACE:{namespace}:DLC:CONFIG [DELETE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/dlc/config/item"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[PlatformDLCConfigInfo]:
        """Retrieves the platform DLC configuration

        Get Platform DLC config.

        Required permission: ADMIN:NAMESPACE:{namespace}:DLC:CONFIG [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/dlc/config/platformMap"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PlatformDLCConfigInfo.from_dict)

    async def update(
        self,
        *,
        body: PlatformDLCConfigUpdate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[PlatformDLCConfigInfo]:
        """Updates the platform DLC configuration

        Updates the platform DLC configuration. Key names cannot contain '.' (for example, data.2) or start with '$' (for example, $data).

        Required permission: ADMIN:NAMESPACE:{namespace}:DLC:CONFIG [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/dlc/config/platformMap"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PlatformDLCConfigInfo.from_dict)

    async def delete(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a platform DLC configuration

        Delete a Platform DLC config.

        Required permission: ADMIN:NAMESPACE:{namespace}:DLC:CONFIG [DELETE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/dlc/config/platformMap"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
