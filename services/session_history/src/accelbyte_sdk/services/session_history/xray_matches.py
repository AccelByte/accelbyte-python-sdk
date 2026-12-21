# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelsXRayMatchesQueryResponse,
    ApimodelsXRayMatchHistorQueryResponse,
    ApimodelsXRayMatchTicketHistoryQueryResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminXrayMatchesResource:
    """Admin xray-matches endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_histories(
        self,
        *,
        match_id: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsXRayMatchHistorQueryResponse]:
        """Query xray match histories

        Query xray match histories.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:HISTORY [READ]

        Args:
            match_id: match id
            namespace: Game namespace
            limit: Pagination limit
            offset: Pagination offset
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/sessionhistory/v2/admin/namespaces/{namespace}/xray/matches/{matchId}/histories"
            )
            .with_bearer_token()
            .with_path_param("matchId", match_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsXRayMatchHistorQueryResponse.from_dict)

    async def list_ticket_histories(
        self,
        *,
        match_id: str,
        namespace: str | None = None,
    ) -> Result[ApimodelsXRayMatchTicketHistoryQueryResponse]:
        """Query xray match ticket histories

        Query xray match ticket histories.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:HISTORY [READ]

        Args:
            match_id: match id
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/sessionhistory/v2/admin/namespaces/{namespace}/xray/matches/{matchId}/ticket-histories"
            )
            .with_bearer_token()
            .with_path_param("matchId", match_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, ApimodelsXRayMatchTicketHistoryQueryResponse.from_dict
        )

    async def list_tickets(
        self,
        *,
        match_id: str,
        namespace: str | None = None,
    ) -> Result[ApimodelsXRayMatchesQueryResponse]:
        """Query xray timeline by matchID

        Query xray timeline by matchID.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:HISTORY [READ]

        Args:
            match_id: match ID
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/sessionhistory/v2/admin/namespaces/{namespace}/xray/matches/{matchId}/tickets"
            )
            .with_bearer_token()
            .with_path_param("matchId", match_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsXRayMatchesQueryResponse.from_dict)
