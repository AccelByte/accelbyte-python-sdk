# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelsGameSessionDetail,
    ApimodelsGameSessionDetailQueryResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class GameSessionsResource:
    """Public game-sessions endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_my(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        order: str | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsGameSessionDetailQueryResponse]:
        """Get all game sessions history for current user.

        Required permission: NAMESPACE:{namespace}:SESSION:HISTORY [READ]

        Args:
            namespace: Game namespace
            limit: Pagination limit
            offset: Pagination offset
            order: Order of the result. Supported: desc (default), asc
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/sessionhistory/v1/public/namespaces/{namespace}/users/me/gamesessions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if order is not None:
            builder = builder.with_query_param("order", order)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsGameSessionDetailQueryResponse.from_dict)


class AdminGameSessionsResource:
    """Admin game-sessions endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        completed_only: str | None = None,
        configuration_name: str | None = None,
        ds_pod_name: str | None = None,
        end_date: str | None = None,
        game_session_id: str | None = None,
        is_persistent: str | None = None,
        joinability: str | None = None,
        limit: int | None = None,
        match_pool: str | None = None,
        offset: int | None = None,
        order: str | None = None,
        order_by: str | None = None,
        start_date: str | None = None,
        status_v2: str | None = None,
        user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsGameSessionDetailQueryResponse]:
        """Get all game sessions history.

        Get all game sessions.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:HISTORY [READ]

        Args:
            namespace: Game namespace
            completed_only: only query for session that already ended. supported: TRUE, FALSE
            configuration_name: configuration template name
            ds_pod_name: pod name of a dedicated server
            end_date: End date time in RFC 3339 format: 2026-10-15T19:11:42Z
            game_session_id: gamesession ID
            is_persistent: game session is Persistent. supported: TRUE, FALSE
            joinability: game session joinability to filter. joinability types: OPEN,CLOSED,INVITE_ONLY
            limit: Pagination limit
            match_pool: matchmaking pool
            offset: Pagination offset
            order: Order of the result. Supported: desc (default), asc
            order_by: Order result by specific attribute. Supported: created_at (default), updated_at
            start_date: Start date time in RFC 3339 format: 2026-10-15T19:11:42Z
            status_v2: game session status to filter. supported status: NEED_TO_REQUEST,REQUESTED,AVAILABLE,FAILED_TO_REQUEST,UNKNOWN,ENDED,DS_ERROR,PREPARING
            user_id: user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/sessionhistory/v1/admin/namespaces/{namespace}/gamesessions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if completed_only is not None:
            builder = builder.with_query_param("completedOnly", completed_only)
        if configuration_name is not None:
            builder = builder.with_query_param("configurationName", configuration_name)
        if ds_pod_name is not None:
            builder = builder.with_query_param("dsPodName", ds_pod_name)
        if end_date is not None:
            builder = builder.with_query_param("endDate", end_date)
        if game_session_id is not None:
            builder = builder.with_query_param("gameSessionID", game_session_id)
        if is_persistent is not None:
            builder = builder.with_query_param("isPersistent", is_persistent)
        if joinability is not None:
            builder = builder.with_query_param("joinability", joinability)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if match_pool is not None:
            builder = builder.with_query_param("matchPool", match_pool)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if order is not None:
            builder = builder.with_query_param("order", order)
        if order_by is not None:
            builder = builder.with_query_param("orderBy", order_by)
        if start_date is not None:
            builder = builder.with_query_param("startDate", start_date)
        if status_v2 is not None:
            builder = builder.with_query_param("statusV2", status_v2)
        if user_id is not None:
            builder = builder.with_query_param("userID", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsGameSessionDetailQueryResponse.from_dict)

    async def get(
        self,
        *,
        session_id: str,
        namespace: str | None = None,
    ) -> Result[ApimodelsGameSessionDetail]:
        """Get game session detail.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:HISTORY [READ]

        Args:
            namespace: Game namespace
            session_id: session ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/sessionhistory/v1/admin/namespaces/{namespace}/gamesessions/{sessionId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsGameSessionDetail.from_dict)
