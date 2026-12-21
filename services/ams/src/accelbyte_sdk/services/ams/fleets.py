# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    APIFleetBulkDeleteRequest,
    APIFleetBulkDeleteResponse,
    APIFleetCreateResponse,
    APIFleetGetResponse,
    APIFleetListResponse,
    APIFleetParameters,
    APIFleetServersResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminFleetsResource:
    """Admin fleets endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        active: bool | None = None,
        count: int | None = None,
        include_inactive_regions: bool | None = None,
        name: str | None = None,
        offset: int | None = None,
        region: str | None = None,
        sort_by: str | None = None,
        sort_direction: str | None = None,
        namespace: str | None = None,
    ) -> Result[APIFleetListResponse]:
        """Lists all fleets in a namespace

        Lists fleets in the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:ARMADA:FLEET [READ]

        Args:
            namespace: Game namespace
            active: Filter fleets by active status
            count: The number of fleets to return
            include_inactive_regions: include inactive regions in the response
            name: Filter fleets by name
            offset: Number of results to skip for pagination
            region: Filter fleets by region
            sort_by: Sort fleets by column name
            sort_direction: Sort direction (ascending or descending)
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/fleets"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if active is not None:
            builder = builder.with_query_param("active", active)
        if count is not None:
            builder = builder.with_query_param("count", count)
        if include_inactive_regions is not None:
            builder = builder.with_query_param(
                "includeInactiveRegions", include_inactive_regions
            )
        if name is not None:
            builder = builder.with_query_param("name", name)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if region is not None:
            builder = builder.with_query_param("region", region)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if sort_direction is not None:
            builder = builder.with_query_param("sortDirection", sort_direction)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIFleetListResponse.from_dict)

    async def create(
        self,
        *,
        body: APIFleetParameters | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[APIFleetCreateResponse]:
        """Creates a fleet

        Creates a fleet for the namespace using the provided fleet configuration. You can also include sampling rules for fleet artifacts.

        Required permission: ADMIN:NAMESPACE:{namespace}:ARMADA:FLEET [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/fleets"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIFleetCreateResponse.from_dict)

    async def bulk_delete(
        self,
        *,
        body: APIFleetBulkDeleteRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[APIFleetBulkDeleteResponse]:
        """Deletes one or more fleets

        Deletes up to 1000 fleets in a single request using the fleet IDs sent with the request.

        Required permission: ADMIN:NAMESPACE:{namespace}:ARMADA:FLEET [DELETE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/fleets"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIFleetBulkDeleteResponse.from_dict)

    async def get(
        self,
        *,
        fleet_id: str,
        include_inactive_regions: bool | None = None,
        namespace: str | None = None,
    ) -> Result[APIFleetGetResponse]:
        """Retrieves a fleet

        Retrieves the specified fleet.

        Required permission: ADMIN:NAMESPACE:{namespace}:ARMADA:FLEET [READ]

        Args:
            fleet_id: Unique identifier for the fleet to retrieve.
            namespace: Game namespace
            include_inactive_regions: include inactive regions in the response
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/fleets/{fleetID}"
            )
            .with_bearer_token()
            .with_path_param("fleetID", fleet_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if include_inactive_regions is not None:
            builder = builder.with_query_param(
                "includeInactiveRegions", include_inactive_regions
            )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIFleetGetResponse.from_dict)

    async def update(
        self,
        *,
        fleet_id: str,
        body: APIFleetParameters | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates a fleet

        Updates the fleet configuration and replaces the current fleet settings with the values in the request. You can also update the fleet artifact sampling rules.

        Required permission: ADMIN:NAMESPACE:{namespace}:ARMADA:FLEET [UPDATE]

        Args:
            fleet_id: Unique identifier for the fleet to update.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/fleets/{fleetID}"
            )
            .with_bearer_token()
            .with_path_param("fleetID", fleet_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def delete(
        self,
        *,
        fleet_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a fleet

        Deletes the specified fleet.

        Required permission: ADMIN:NAMESPACE:{namespace}:ARMADA:FLEET [DELETE]

        Args:
            fleet_id: Unique identifier for the fleet to delete.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/fleets/{fleetID}"
            )
            .with_bearer_token()
            .with_path_param("fleetID", fleet_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_dedicated_server(
        self,
        *,
        fleet_id: str,
        count: int | None = None,
        offset: int | None = None,
        region: str | None = None,
        server_id: str | None = None,
        sort_by: str | None = None,
        sort_direction: str | None = None,
        status: str | None = None,
        namespace: str | None = None,
    ) -> Result[APIFleetServersResponse]:
        """Retrieves server details and counts for a fleet

        Retrieves server details and counts for the specified fleet.

        Required permission: ADMIN:NAMESPACE:{namespace}:ARMADA:FLEET [READ]

        Args:
            fleet_id: Unique identifier for the fleet whose servers to retrieve.
            namespace: Game namespace
            count: The data limit
            offset: Number of results to skip for pagination
            region: The servers region
            server_id: Unique identifier for the server to filter by.
            sort_by: The field by which to order the data
            sort_direction: The data ordering direction
            status: The servers status
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/fleets/{fleetID}/servers"
            )
            .with_bearer_token()
            .with_path_param("fleetID", fleet_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if count is not None:
            builder = builder.with_query_param("count", count)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if region is not None:
            builder = builder.with_query_param("region", region)
        if server_id is not None:
            builder = builder.with_query_param("serverId", server_id)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if sort_direction is not None:
            builder = builder.with_query_param("sortDirection", sort_direction)
        if status is not None:
            builder = builder.with_query_param("status", status)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIFleetServersResponse.from_dict)
