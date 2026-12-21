# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelsXRayAcquiringDsQueryResponse,
    ApimodelsXRayAcquiringDsWaitTimeQueryResponse,
    ApimodelsXRayCanceledMatchmakingTicketQueryResponse,
    ApimodelsXRayCreatedMatchmakingTicketQueryResponse,
    ApimodelsXRayExpiredMatchmakingTicketQueryResponse,
    ApimodelsXRayMatchLengthDurationQueryResponse,
    ApimodelsXRayMatchMatchmakingQueryResponse,
    ApimodelsXRayMatchMatchmakingTicketQueryResponse,
    ApimodelsXRayTotalActiveSessionQueryResponse,
    ApimodelsXRayTotalPlayerPersessionAVGQueryResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminXrayMetricsResource:
    """Admin xray-metrics endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_acquiring_ds(
        self,
        *,
        end_date: str,
        start_date: str,
        match_pool: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsXRayAcquiringDsQueryResponse]:
        """Query total success and failed claim DS

        Query total success and failed claim DS.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:HISTORY [READ]

        Args:
            namespace: Game namespace
            match_pool: match pool name
            end_date: End date time: 2026-10-15T19:11:42Z
            start_date: Start date time. Format: 2026-10-15T19:11:42Z
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/sessionhistory/v2/admin/namespaces/{namespace}/xray/metrics/acquiring-ds"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if match_pool is not None:
            builder = builder.with_query_param("matchPool", match_pool)
        builder = builder.with_query_param("endDate", end_date)
        builder = builder.with_query_param("startDate", start_date)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsXRayAcquiringDsQueryResponse.from_dict)

    async def get_acquiring_ds_wait_time_avg(
        self,
        *,
        end_date: str,
        start_date: str,
        match_pool: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsXRayAcquiringDsWaitTimeQueryResponse]:
        """Query acquiring ds wait time average

        Query acquiring ds wait time average. time in seconds

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:HISTORY [READ]

        Args:
            namespace: Game namespace
            match_pool: match pool name
            end_date: End date time: 2026-10-15T19:11:42Z
            start_date: Start date time. Format: 2026-10-15T19:11:42Z
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/sessionhistory/v2/admin/namespaces/{namespace}/xray/metrics/acquiring-ds-wait-time-avg"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if match_pool is not None:
            builder = builder.with_query_param("matchPool", match_pool)
        builder = builder.with_query_param("endDate", end_date)
        builder = builder.with_query_param("startDate", start_date)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, ApimodelsXRayAcquiringDsWaitTimeQueryResponse.from_dict
        )

    async def get_match_length_duration_avg(
        self,
        *,
        end_date: str,
        start_date: str,
        match_pool: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsXRayMatchLengthDurationQueryResponse]:
        """Query match length duration avg

        Query match length duration avg. time in seconds

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:HISTORY [READ]

        Args:
            namespace: Game namespace
            match_pool: match pool name
            end_date: End date time: 2026-10-15T19:11:42Z
            start_date: Start date time. Format: 2026-10-15T19:11:42Z
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/sessionhistory/v2/admin/namespaces/{namespace}/xray/metrics/match-length-duration-avg"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if match_pool is not None:
            builder = builder.with_query_param("matchPool", match_pool)
        builder = builder.with_query_param("endDate", end_date)
        builder = builder.with_query_param("startDate", start_date)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, ApimodelsXRayMatchLengthDurationQueryResponse.from_dict
        )

    async def get_match_length_duration_p99(
        self,
        *,
        end_date: str,
        start_date: str,
        match_pool: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsXRayMatchLengthDurationQueryResponse]:
        """Query match length duration p99

        Query match length duration p99. time in seconds

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:HISTORY [READ]

        Args:
            namespace: Game namespace
            match_pool: match pool name
            end_date: End date time: 2026-10-15T19:11:42Z
            start_date: Start date time. Format: 2026-10-15T19:11:42Z
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/sessionhistory/v2/admin/namespaces/{namespace}/xray/metrics/match-length-duration-p99"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if match_pool is not None:
            builder = builder.with_query_param("matchPool", match_pool)
        builder = builder.with_query_param("endDate", end_date)
        builder = builder.with_query_param("startDate", start_date)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, ApimodelsXRayMatchLengthDurationQueryResponse.from_dict
        )

    async def get_total_active_sessions(
        self,
        *,
        end_date: str,
        start_date: str,
        match_pool: list[str] | None = None,
        region: str | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsXRayTotalActiveSessionQueryResponse]:
        """Query total active session

        Query total active session.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:HISTORY [READ]

        Args:
            namespace: Game namespace
            match_pool: match pool name
            region: region name
            end_date: End date time: 2026-10-15T19:11:42Z
            start_date: Start date time. Format: 2026-10-15T19:11:42Z
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/sessionhistory/v2/admin/namespaces/{namespace}/xray/metrics/total-active-session"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if match_pool is not None:
            builder = builder.with_query_param("matchPool", match_pool)
        if region is not None:
            builder = builder.with_query_param("region", region)
        builder = builder.with_query_param("endDate", end_date)
        builder = builder.with_query_param("startDate", start_date)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, ApimodelsXRayTotalActiveSessionQueryResponse.from_dict
        )

    async def get_total_matches(
        self,
        *,
        end_date: str,
        start_date: str,
        match_pool: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsXRayMatchMatchmakingQueryResponse]:
        """Query total match

        Query total match.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:HISTORY [READ]

        Args:
            namespace: Game namespace
            match_pool: match pool name
            end_date: End date time: 2026-10-15T19:11:42Z
            start_date: Start date time. Format: 2026-10-15T19:11:42Z
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/sessionhistory/v2/admin/namespaces/{namespace}/xray/metrics/total-match"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if match_pool is not None:
            builder = builder.with_query_param("matchPool", match_pool)
        builder = builder.with_query_param("endDate", end_date)
        builder = builder.with_query_param("startDate", start_date)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsXRayMatchMatchmakingQueryResponse.from_dict)

    async def get_total_players_per_session_avg(
        self,
        *,
        end_date: str,
        start_date: str,
        match_pool: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsXRayTotalPlayerPersessionAVGQueryResponse]:
        """Query total player persession average

        Query total player persession average.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:HISTORY [READ]

        Args:
            namespace: Game namespace
            match_pool: match pool name
            end_date: End date time: 2026-10-15T19:11:42Z
            start_date: Start date time. Format: 2026-10-15T19:11:42Z
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/sessionhistory/v2/admin/namespaces/{namespace}/xray/metrics/total-player-persession-avg"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if match_pool is not None:
            builder = builder.with_query_param("matchPool", match_pool)
        builder = builder.with_query_param("endDate", end_date)
        builder = builder.with_query_param("startDate", start_date)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, ApimodelsXRayTotalPlayerPersessionAVGQueryResponse.from_dict
        )

    async def get_total_tickets_canceled(
        self,
        *,
        end_date: str,
        start_date: str,
        match_pool: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsXRayCanceledMatchmakingTicketQueryResponse]:
        """Query total ticket canceled

        Query total ticket canceled.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:HISTORY [READ]

        Args:
            namespace: Game namespace
            match_pool: match pool name
            end_date: End date time: 2026-10-15T19:11:42Z
            start_date: Start date time. Format: 2026-10-15T19:11:42Z
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/sessionhistory/v2/admin/namespaces/{namespace}/xray/metrics/total-ticket-canceled"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if match_pool is not None:
            builder = builder.with_query_param("matchPool", match_pool)
        builder = builder.with_query_param("endDate", end_date)
        builder = builder.with_query_param("startDate", start_date)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, ApimodelsXRayCanceledMatchmakingTicketQueryResponse.from_dict
        )

    async def get_total_tickets_created(
        self,
        *,
        end_date: str,
        start_date: str,
        match_pool: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsXRayCreatedMatchmakingTicketQueryResponse]:
        """Query total ticket created

        Query total ticket created.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:HISTORY [READ]

        Args:
            namespace: Game namespace
            match_pool: match pool name
            end_date: End date time: 2026-10-15T19:11:42Z
            start_date: Start date time. Format: 2026-10-15T19:11:42Z
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/sessionhistory/v2/admin/namespaces/{namespace}/xray/metrics/total-ticket-created"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if match_pool is not None:
            builder = builder.with_query_param("matchPool", match_pool)
        builder = builder.with_query_param("endDate", end_date)
        builder = builder.with_query_param("startDate", start_date)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, ApimodelsXRayCreatedMatchmakingTicketQueryResponse.from_dict
        )

    async def get_total_tickets_expired(
        self,
        *,
        end_date: str,
        start_date: str,
        match_pool: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsXRayExpiredMatchmakingTicketQueryResponse]:
        """Query total ticket expired

        Query total ticket expired.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:HISTORY [READ]

        Args:
            namespace: Game namespace
            match_pool: match pool name
            end_date: End date time: 2026-10-15T19:11:42Z
            start_date: Start date time. Format: 2026-10-15T19:11:42Z
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/sessionhistory/v2/admin/namespaces/{namespace}/xray/metrics/total-ticket-expired"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if match_pool is not None:
            builder = builder.with_query_param("matchPool", match_pool)
        builder = builder.with_query_param("endDate", end_date)
        builder = builder.with_query_param("startDate", start_date)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, ApimodelsXRayExpiredMatchmakingTicketQueryResponse.from_dict
        )

    async def get_total_tickets_matched(
        self,
        *,
        end_date: str,
        start_date: str,
        match_pool: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsXRayMatchMatchmakingTicketQueryResponse]:
        """Query total ticket match

        Query total ticket match.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:HISTORY [READ]

        Args:
            namespace: Game namespace
            match_pool: match pool name
            end_date: End date time: 2026-10-15T19:11:42Z
            start_date: Start date time. Format: 2026-10-15T19:11:42Z
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/sessionhistory/v2/admin/namespaces/{namespace}/xray/metrics/total-ticket-match"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if match_pool is not None:
            builder = builder.with_query_param("matchPool", match_pool)
        builder = builder.with_query_param("endDate", end_date)
        builder = builder.with_query_param("startDate", start_date)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, ApimodelsXRayMatchMatchmakingTicketQueryResponse.from_dict
        )
