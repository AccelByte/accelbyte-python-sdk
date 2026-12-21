# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelsXRayMatchPoolPodTickMatchResponse,
    ApimodelsXRayMatchPoolPodTickQueryResponse,
    ApimodelsXRayMatchPoolPodTickTicketResponse,
    ApimodelsXRayMatchPoolQueryResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminXrayMatchPoolsResource:
    """Admin xray-match-pools endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get(
        self,
        *,
        pool_name: list[str],
        end_date: str,
        start_date: str,
        namespace: str | None = None,
    ) -> Result[ApimodelsXRayMatchPoolQueryResponse]:
        """Query xray match pool

        Query xray match pool.
        query can using matchpool array with separate &#34;,&#34;

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:HISTORY [READ]

        Args:
            namespace: Game namespace
            pool_name: match pool names
            end_date: End date time: 2026-10-15T19:11:42Z
            start_date: Start date time. Format: 2026-10-15T19:11:42Z
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/sessionhistory/v2/admin/namespaces/{namespace}/xray/match-pools/{poolName}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("poolName", pool_name)
        )
        builder = builder.with_query_param("endDate", end_date)
        builder = builder.with_query_param("startDate", start_date)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsXRayMatchPoolQueryResponse.from_dict)

    async def list_ticks(
        self,
        *,
        pod_name: str,
        pool_name: str,
        end_date: str,
        start_date: str,
        all: bool | None = None,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsXRayMatchPoolPodTickQueryResponse]:
        """Query xray match pool ticks

        Query xray match pool ticks.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:HISTORY [READ]

        Args:
            namespace: Game namespace
            pod_name: pod name
            pool_name: match pool name
            all: Set value to 'true' to get all record, included with 0 value
            limit: Pagination limit
            offset: Pagination offset
            end_date: End date time: 2026-10-15T19:11:42Z
            start_date: Start date time. Format: 2026-10-15T19:11:42Z
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/sessionhistory/v2/admin/namespaces/{namespace}/xray/match-pools/{poolName}/pods/{podName}/ticks"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("podName", pod_name)
            .with_path_param("poolName", pool_name)
        )
        if all is not None:
            builder = builder.with_query_param("all", all)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        builder = builder.with_query_param("endDate", end_date)
        builder = builder.with_query_param("startDate", start_date)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsXRayMatchPoolPodTickQueryResponse.from_dict)

    async def list_tick_matches(
        self,
        *,
        pod_name: str,
        pool_name: str,
        tick_id: str,
        namespace: str | None = None,
    ) -> Result[ApimodelsXRayMatchPoolPodTickMatchResponse]:
        """Query xray match pool tick matches by tick id

        Query xray match pool tick matches by tick id.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:HISTORY [READ]

        Args:
            namespace: Game namespace
            pod_name: pod name
            pool_name: match pool name
            tick_id: tick id
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/sessionhistory/v2/admin/namespaces/{namespace}/xray/match-pools/{poolName}/pods/{podName}/ticks/{tickId}/matches"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("podName", pod_name)
            .with_path_param("poolName", pool_name)
            .with_path_param("tickId", tick_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsXRayMatchPoolPodTickMatchResponse.from_dict)

    async def list_tick_tickets(
        self,
        *,
        pod_name: str,
        pool_name: str,
        tick_id: str,
        namespace: str | None = None,
    ) -> Result[ApimodelsXRayMatchPoolPodTickTicketResponse]:
        """Query xray match pool tick tickets by tick id

        Query xray match pool tick tickets detail by tick id.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:HISTORY [READ]

        Args:
            namespace: Game namespace
            pod_name: pod name
            pool_name: match pool name
            tick_id: tick id
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/sessionhistory/v2/admin/namespaces/{namespace}/xray/match-pools/{poolName}/pods/{podName}/ticks/{tickId}/tickets"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("podName", pod_name)
            .with_path_param("poolName", pool_name)
            .with_path_param("tickId", tick_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsXRayMatchPoolPodTickTicketResponse.from_dict)
