# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelsMatchmakingDetail,
    ApimodelsMatchmakingDetailQueryResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminMatchmakingHistoriesResource:
    """Admin matchmaking-histories endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        game_session_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        order: str | None = None,
        order_by: str | None = None,
        ticket_id: str | None = None,
        user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsMatchmakingDetailQueryResponse]:
        """Get all matchmaking history.

        Get all matchmaking.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:HISTORY [READ]

        Args:
            namespace: Game namespace
            game_session_id: gamesession ID
            limit: Pagination limit
            offset: Pagination offset
            order: Order of the result. Supported: desc (default), asc
            order_by: Order result by specific attribute. Supported: expiredAt (default)
            ticket_id: ticket ID
            user_id: user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/sessionhistory/v1/admin/namespaces/{namespace}/matchmaking"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if game_session_id is not None:
            builder = builder.with_query_param("gameSessionID", game_session_id)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if order is not None:
            builder = builder.with_query_param("order", order)
        if order_by is not None:
            builder = builder.with_query_param("orderBy", order_by)
        if ticket_id is not None:
            builder = builder.with_query_param("ticketID", ticket_id)
        if user_id is not None:
            builder = builder.with_query_param("userID", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsMatchmakingDetailQueryResponse.from_dict)

    async def get_by_session_id(
        self,
        *,
        session_id: str,
        namespace: str | None = None,
    ) -> Result[ApimodelsMatchmakingDetail]:
        """Get detail matchmaking history by session ID.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:HISTORY [READ]

        Args:
            namespace: Game namespace
            session_id: session ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/sessionhistory/v1/admin/namespaces/{namespace}/matchmaking/session/{sessionId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsMatchmakingDetail.from_dict)

    async def get_by_ticket_id(
        self,
        *,
        ticket_id: str,
        namespace: str | None = None,
    ) -> Result[ApimodelsMatchmakingDetail]:
        """Get detail matchmaking history by ticket ID.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:HISTORY [READ]

        Args:
            namespace: Game namespace
            ticket_id: ticket ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/sessionhistory/v1/admin/namespaces/{namespace}/matchmaking/ticket/{ticketId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("ticketId", ticket_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsMatchmakingDetail.from_dict)
