# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelsTicketDetailQueryResponse,
    ApimodelsTicketObservabilityDetail,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminTicketsResource:
    """Admin tickets endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        end_date: str | None = None,
        game_mode: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        order: str | None = None,
        party_id: str | None = None,
        region: str | None = None,
        start_date: str | None = None,
        user_i_ds: str | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsTicketDetailQueryResponse]:
        """Get all matchmaking ticket history.

        Get all matchmaking ticket.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:HISTORY [READ]

        Args:
            namespace: Game namespace
            end_date: End Date 2026-10-15T19:11:42Z
            game_mode: Game Mode
            limit: Pagination limit
            offset: Pagination offset
            order: Order of the result. Supported: desc (default), asc
            party_id: Party ID
            region: Region
            start_date: Start Date 2026-10-15T19:11:42Z
            user_i_ds: User IDs
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/sessionhistory/v1/admin/namespaces/{namespace}/tickets"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if end_date is not None:
            builder = builder.with_query_param("endDate", end_date)
        if game_mode is not None:
            builder = builder.with_query_param("gameMode", game_mode)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if order is not None:
            builder = builder.with_query_param("order", order)
        if party_id is not None:
            builder = builder.with_query_param("partyID", party_id)
        if region is not None:
            builder = builder.with_query_param("region", region)
        if start_date is not None:
            builder = builder.with_query_param("startDate", start_date)
        if user_i_ds is not None:
            builder = builder.with_query_param("userIDs", user_i_ds)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsTicketDetailQueryResponse.from_dict)

    async def get(
        self,
        *,
        ticket_id: str,
        namespace: str | None = None,
    ) -> Result[ApimodelsTicketObservabilityDetail]:
        """Get detail matchmaking ticket history by ticket ID.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:HISTORY [READ]

        Args:
            namespace: Game namespace
            ticket_id: ticket ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/sessionhistory/v1/admin/namespaces/{namespace}/tickets/{ticketId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("ticketId", ticket_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsTicketObservabilityDetail.from_dict)
