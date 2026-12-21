# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelsXRayBulkTicketObservabilityRequest,
    ApimodelsXRayBulkTicketObservabilityResponse,
    ApimodelsXRayTicketObservabilityRequest,
    ApimodelsXRayTicketObservabilityResponse,
    ApimodelsXRayTicketQueryResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminXrayTicketsResource:
    """Admin xray-tickets endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def create(
        self,
        *,
        body: ApimodelsXRayTicketObservabilityRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsXRayTicketObservabilityResponse]:
        """Creates a ticket observability record

        Submits a matchmaking observability record for a single ticket in the given namespace.

        All body attributes are optional:
        - timestamp: submission time for this record.
        - action: matchmaking result. Valid values: `matchFound`, `matchNotFound`, `flexed`.
        - ticketID: ticket ID.
        - matchID: match ID; populated only when matchmaking finds a match.
        - namespace: current namespace of the ticket.
        - gameMode: current match pool of the ticket.
        - activeAllianceRule: current active alliance rule set.
        - activeMatchingRule: current active matching rule set.
        - function: name of the caller function.
        - iteration: total iterations before matchmaking finds a match.
        - timeToMatchSec: time to match in seconds; populated only when matchmaking finds a match.
        - unmatchReason: reason why matchmaking failed to find a match.
        - remainingTickets: remaining tickets when matchmaking fails to find a match.
        - remainingPlayersPerTicket: remaining players per ticket when matchmaking fails to find a match.
        - unbackfillReason: reason why backfill could not complete.
        - isBackfillMatch: true when this is a backfill match rather than a new match.
        - isRuleSetFlexed: true when matchmaking flexes the rule set.
        - tickID: tick ID for the matchmaking tick.
        - sessionTickID: session tick ID to distinguish sessions when matching.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:HISTORY [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/sessionhistory/v2/admin/namespaces/{namespace}/xray/tickets"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsXRayTicketObservabilityResponse.from_dict)

    async def bulk_create(
        self,
        *,
        body: ApimodelsXRayBulkTicketObservabilityRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsXRayBulkTicketObservabilityResponse]:
        """Creates ticket observability records in bulk

        Submits matchmaking observability records for a batch of tickets in a single call.

        Each entry in `ticketObservabilities` may include the following attributes (all optional):
        - timestamp: submission time for this record.
        - action: matchmaking result. Valid values: `matchFound`, `matchNotFound`, `flexed`.
        - ticketID: ticket ID.
        - matchID: match ID; populated only when matchmaking finds a match.
        - namespace: current namespace of the ticket.
        - gameMode: current match pool of the ticket.
        - activeAllianceRule: current active alliance rule set.
        - activeMatchingRule: current active matching rule set.
        - function: name of the caller function.
        - iteration: total iterations before matchmaking finds a match.
        - timeToMatchSec: time to match in seconds; populated only when matchmaking finds a match.
        - unmatchReason: reason why matchmaking failed to find a match.
        - remainingTickets: remaining tickets when matchmaking fails to find a match.
        - remainingPlayersPerTicket: remaining players per ticket when matchmaking fails to find a match.
        - unbackfillReason: reason why backfill could not complete.
        - isBackfillMatch: true when this is a backfill match rather than a new match.
        - isRuleSetFlexed: true when matchmaking flexes the rule set.
        - tickID: tick ID for the matchmaking tick.
        - sessionTickID: session tick ID to distinguish sessions when matching.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:HISTORY [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/sessionhistory/v2/admin/namespaces/{namespace}/xray/tickets/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, ApimodelsXRayBulkTicketObservabilityResponse.from_dict
        )

    async def get(
        self,
        *,
        ticket_id: str,
        end_date: str,
        start_date: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsXRayTicketQueryResponse]:
        """Query xray timeline

        Query xray timeline by ticketID

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:HISTORY [READ]

        Args:
            namespace: Game namespace
            ticket_id: ticket ID
            limit: Pagination limit
            offset: Pagination offset
            end_date: End date time: 2026-10-15T19:11:42Z
            start_date: Start date time. Format: 2026-10-15T19:11:42Z
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/sessionhistory/v2/admin/namespaces/{namespace}/xray/tickets/{ticketId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("ticketId", ticket_id)
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        builder = builder.with_query_param("endDate", end_date)
        builder = builder.with_query_param("startDate", start_date)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsXRayTicketQueryResponse.from_dict)

    async def list_by_user_id(
        self,
        *,
        user_id: str,
        end_date: str,
        start_date: str,
        limit: int | None = None,
        offset: int | None = None,
        order: str | None = None,
        order_by: str | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsXRayTicketQueryResponse]:
        """Query xray timeline

        Query xray timeline by userID or ticketID

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:HISTORY [READ]

        Args:
            namespace: Game namespace
            user_id: user ID
            limit: Pagination limit
            offset: Pagination offset
            order: Order of the result. Supported: desc (default), asc
            order_by: Order result by specific attribute. only Supported: created_at (timestamp) default
            end_date: End date time: 2026-10-15T19:11:42Z
            start_date: Start date time. Format: 2026-10-15T19:11:42Z
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/sessionhistory/v2/admin/namespaces/{namespace}/xray/users/{userId}/tickets"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if order is not None:
            builder = builder.with_query_param("order", order)
        if order_by is not None:
            builder = builder.with_query_param("orderBy", order_by)
        builder = builder.with_query_param("endDate", end_date)
        builder = builder.with_query_param("startDate", start_date)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsXRayTicketQueryResponse.from_dict)
