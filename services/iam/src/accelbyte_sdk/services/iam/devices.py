# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelDeviceBannedResponse,
    ModelDeviceBanRequest,
    ModelDeviceBanResponse,
    ModelDeviceBansResponse,
    ModelDeviceBanUpdateRequest,
    ModelDevicesResponse,
    ModelDeviceTypesResponse,
    ModelDeviceUsersResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminDevicesResource:
    """Admin devices endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelDevicesResponse]:
        """Retrieves devices a user has used to log in

        Returns the devices a user has used to log in.

        Required permission: ADMIN:NAMESPACE:{namespace}:DEVICE [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v4/admin/namespaces/{namespace}/devices"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if user_id is not None:
            builder = builder.with_query_param("userId", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelDevicesResponse.from_dict)

    async def list_banned_all(
        self,
        *,
        device_type: str | None = None,
        end_date: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        start_date: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelDeviceBannedResponse]:
        """Retrieves banned devices with pagination

        Returns banned devices. Supports offset/limit pagination and filtering by device type and date range.

        Required permission: ADMIN:NAMESPACE:{namespace}:DEVICE [READ]

        Args:
            namespace: Game namespace
            device_type: The device type to filter by.
            end_date: Filter bans created on or before this date. Format: ISO 8601.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            start_date: Filter bans created on or after this date. Format: ISO 8601.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v4/admin/namespaces/{namespace}/devices/banned"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if device_type is not None:
            builder = builder.with_query_param("deviceType", device_type)
        if end_date is not None:
            builder = builder.with_query_param("endDate", end_date)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if start_date is not None:
            builder = builder.with_query_param("startDate", start_date)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelDeviceBannedResponse.from_dict)

    async def list_banned_user(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelDeviceBansResponse]:
        """Retrieves device bans for a user

        Returns device bans for the specified user.

        Required permission: ADMIN:NAMESPACE:{namespace}:DEVICE [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v4/admin/namespaces/{namespace}/devices/bans"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("userId", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelDeviceBansResponse.from_dict)

    async def ban(
        self,
        *,
        body: ModelDeviceBanRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Bans a device

        Creates a new device ban.

        Required permission: ADMIN:NAMESPACE:{namespace}:DEVICE [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v4/admin/namespaces/{namespace}/devices/bans"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_banned(
        self,
        *,
        ban_id: str,
        namespace: str | None = None,
    ) -> Result[ModelDeviceBanResponse]:
        """Retrieves a device ban configuration

        Returns the device ban configuration.

        Required permission: ADMIN:NAMESPACE:{namespace}:DEVICE [READ]

        Args:
            ban_id: Identifier of the ban record to retrieve.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v4/admin/namespaces/{namespace}/devices/bans/{banId}"
            )
            .with_bearer_token()
            .with_path_param("banId", ban_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelDeviceBanResponse.from_dict)

    async def update_banned(
        self,
        *,
        ban_id: str,
        body: ModelDeviceBanUpdateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates a device ban configuration

        Updates an existing device ban configuration.

        Required permission: ADMIN:NAMESPACE:{namespace}:DEVICE [UPDATE]

        Args:
            ban_id: Identifier of the ban record to update.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/iam/v4/admin/namespaces/{namespace}/devices/bans/{banId}"
            )
            .with_bearer_token()
            .with_path_param("banId", ban_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def generate_report(
        self,
        *,
        device_type: str,
        end_date: str | None = None,
        start_date: str | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Generates a device activity report

        Generates a report of device activity, filtered by device type and date range.

        Required permission: ADMIN:NAMESPACE:{namespace}:DEVICE [READ]

        Args:
            namespace: Game namespace
            end_date: Filter activity on or before this date. Format: ISO 8601.
            start_date: Filter activity on or after this date. Format: ISO 8601.
            device_type: The device type to filter by.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v4/admin/namespaces/{namespace}/devices/report"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if end_date is not None:
            builder = builder.with_query_param("endDate", end_date)
        if start_date is not None:
            builder = builder.with_query_param("startDate", start_date)
        builder = builder.with_query_param("deviceType", device_type)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_types(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ModelDeviceTypesResponse]:
        """Retrieves available device types

        Returns the list of available device types.

        Required permission: ADMIN:NAMESPACE:{namespace}:DEVICE [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v4/admin/namespaces/{namespace}/devices/types"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelDeviceTypesResponse.from_dict)

    async def list_banned(
        self,
        *,
        device_id: str,
        namespace: str | None = None,
    ) -> Result[ModelDeviceBansResponse]:
        """Retrieves ban records for a device

        Returns ban records for the specified device.

        Required permission: ADMIN:NAMESPACE:{namespace}:DEVICE [READ]

        Args:
            device_id: Unique identifier for the device.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v4/admin/namespaces/{namespace}/devices/{deviceId}/bans"
            )
            .with_bearer_token()
            .with_path_param("deviceId", device_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelDeviceBansResponse.from_dict)

    async def unban(
        self,
        *,
        device_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Unbans a device

        Removes the ban from the specified device.

        Required permission: ADMIN:NAMESPACE:{namespace}:DEVICE [UPDATE]

        Args:
            device_id: Unique identifier for the device.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/iam/v4/admin/namespaces/{namespace}/devices/{deviceId}/unban"
            )
            .with_bearer_token()
            .with_path_param("deviceId", device_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_users(
        self,
        *,
        device_id: str,
        namespace: str | None = None,
    ) -> Result[ModelDeviceUsersResponse]:
        """Retrieves users who have logged in on a device

        Returns users who have logged in on the specified device.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER [READ]

        Args:
            device_id: Unique identifier for the device.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v4/admin/namespaces/{namespace}/devices/{deviceId}/users"
            )
            .with_bearer_token()
            .with_path_param("deviceId", device_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelDeviceUsersResponse.from_dict)
