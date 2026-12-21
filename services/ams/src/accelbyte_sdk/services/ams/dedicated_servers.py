# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    APIDSHistoryList,
    APIFleetClaimByKeysReq,
    APIFleetClaimReq,
    APIFleetClaimResponse,
    APIFleetServerConnectionInfoResponse,
    APIFleetServerHistoryResponse,
    APIFleetServerInfoResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class DedicatedServersResource:
    """Public dedicated-servers endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def claim_by_fleet_id(
        self,
        *,
        fleet_id: str,
        body: APIFleetClaimReq | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[APIFleetClaimResponse]:
        """Claims a dedicated server from a fleet

        Claims a dedicated server from the specified fleet.

        Required permission: NAMESPACE:{namespace}:AMS:SERVER:CLAIM [UPDATE]

        Args:
            fleet_id: Unique identifier for the fleet to claim a dedicated server from.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/ams/v1/namespaces/{namespace}/fleets/{fleetID}/claim"
            )
            .with_bearer_token()
            .with_path_param("fleetID", fleet_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIFleetClaimResponse.from_dict)

    async def claim_by_keys(
        self,
        *,
        body: APIFleetClaimByKeysReq | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[APIFleetClaimResponse]:
        """Claims a dedicated server

        Claims a dedicated server from fleets with matching claim keys. Claims for regular fleets fail immediately when no server is available, while claims for development fleets can wait briefly for a new server to start before returning `404` if none is ready.

        Required permission: NAMESPACE:{namespace}:AMS:SERVER:CLAIM [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/ams/v1/namespaces/{namespace}/servers/claim"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIFleetClaimResponse.from_dict)


class AdminDedicatedServersResource:
    """Admin dedicated-servers endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_history_by_fleet_id(
        self,
        *,
        fleet_id: str,
        count: int | None = None,
        offset: int | None = None,
        reason: str | None = None,
        region: str | None = None,
        server_id: str | None = None,
        sort_direction: str | None = None,
        status: str | None = None,
        namespace: str | None = None,
    ) -> Result[APIDSHistoryList]:
        """Retrieves history records for a dedicated server in a fleet

        Retrieves server history records for the specified fleet.

        Required permission: ADMIN:NAMESPACE:{namespace}:ARMADA:FLEET [READ]

        Args:
            fleet_id: Unique identifier for the fleet whose server history to retrieve.
            namespace: Game namespace
            count: Defines the largest number of records returned in one page. Defaults to 1000 when not provided.
            offset: Number of results to skip for pagination
            reason: Exit reason
            region: Region to filter the dedicated server history by.
            server_id: Dedicated server ID
            sort_direction: Sort direction for the `createdAt` column. Defaults to `asc` when not provided.
            status: Status of the dedicated server
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/fleets/{fleetID}/servers/history"
            )
            .with_bearer_token()
            .with_path_param("fleetID", fleet_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if count is not None:
            builder = builder.with_query_param("count", count)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if reason is not None:
            builder = builder.with_query_param("reason", reason)
        if region is not None:
            builder = builder.with_query_param("region", region)
        if server_id is not None:
            builder = builder.with_query_param("serverId", server_id)
        if sort_direction is not None:
            builder = builder.with_query_param("sortDirection", sort_direction)
        if status is not None:
            builder = builder.with_query_param("status", status)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIDSHistoryList.from_dict)

    async def get_info(
        self,
        *,
        server_id: str,
        namespace: str | None = None,
    ) -> Result[APIFleetServerInfoResponse]:
        """Retrieves dedicated server details

        Retrieves details for the specified dedicated server.

        Required permission: ADMIN:NAMESPACE:{namespace}:ARMADA:FLEET [READ]

        Args:
            namespace: Game namespace
            server_id: The id of the dedicated server
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/servers/{serverID}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("serverID", server_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIFleetServerInfoResponse.from_dict)

    async def get_connection_info(
        self,
        *,
        server_id: str,
        namespace: str | None = None,
    ) -> Result[APIFleetServerConnectionInfoResponse]:
        """Retrieves dedicated server connection info

        Retrieves connection information for the specified dedicated server.

        Required permission: ADMIN:NAMESPACE:{namespace}:AMS:DS:LOGS [READ]

        Args:
            namespace: Game namespace
            server_id: The ID of the dedicated server
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/servers/{serverID}/connectioninfo"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("serverID", server_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIFleetServerConnectionInfoResponse.from_dict)

    async def get_history(
        self,
        *,
        server_id: str,
        namespace: str | None = None,
    ) -> Result[APIFleetServerHistoryResponse]:
        """Retrieves dedicated server history

        Retrieves history records for the specified dedicated server.

        Required permission: ADMIN:NAMESPACE:{namespace}:ARMADA:FLEET [READ]

        Args:
            namespace: Game namespace
            server_id: The id of the dedicated server
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/servers/{serverID}/history"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("serverID", server_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIFleetServerHistoryResponse.from_dict)
