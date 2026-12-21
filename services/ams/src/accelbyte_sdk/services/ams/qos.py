# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    APIQoSEndpointResponse,
    APIUpdateServerRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminQosResource:
    """Admin qos endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_regions(
        self,
        *,
        status: str | None = None,
        namespace: str | None = None,
    ) -> Result[APIQoSEndpointResponse]:
        """Retrieves available AMS QoS regions

        Lists the available AMS QoS services for each region. Game clients can ping the returned IP and port pairs to measure latency, help players choose a region, or send latency results to matchmaking.

        Required permission: ADMIN:NAMESPACE:{namespace}:QOS:SERVER [READ]

        Args:
            namespace: Game namespace
            status: QoS status, available value: ACTIVE, INACTIVE
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url() + "/ams/v1/admin/namespaces/{namespace}/qos"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if status is not None:
            builder = builder.with_query_param("status", status)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIQoSEndpointResponse.from_dict)

    async def update_region(
        self,
        *,
        region: str,
        body: APIUpdateServerRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates a QoS region status

        Updates the configurable status for the QoS service registered in the specified region.

        Required permission: ADMIN:NAMESPACE:{namespace}:QOS:SERVER [UPDATE]

        Args:
            namespace: Game namespace
            region: Region of the QoS
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/qos/{region}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("region", region)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
