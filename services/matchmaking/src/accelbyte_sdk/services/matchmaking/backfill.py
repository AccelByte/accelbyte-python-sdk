# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    APIBackFillAcceptRequest,
    APIBackFillCreateRequest,
    APIBackfillCreateResponse,
    APIBackfillGetResponse,
    APIBackfillProposalResponse,
    APIBackFillRejectRequest,
    APIListBackfillQueryResponse,
    ModelsGameSession,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class BackfillResource:
    """Public backfill endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def create(
        self,
        *,
        body: APIBackFillCreateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[APIBackfillCreateResponse]:
        """Creates a backfill ticket

        Creates a backfill ticket for the specified namespace.

        Required permission: NAMESPACE:{namespace}:MATCHMAKING:BACKFILL [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/match2/v1/namespaces/{namespace}/backfill"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIBackfillCreateResponse.from_dict)

    async def get_proposal(
        self,
        *,
        session_id: str,
        namespace: str | None = None,
    ) -> Result[APIBackfillProposalResponse]:
        """Retrieves a backfill proposal for the session

        Returns the current backfill proposal for the specified namespace.

        Required permission: NAMESPACE:{namespace}:MATCHMAKING:BACKFILL [READ]

        Args:
            namespace: Game namespace
            session_id: Unique identifier of the game session to retrieve a backfill proposal for.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/match2/v1/namespaces/{namespace}/backfill/proposal"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("sessionID", session_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIBackfillProposalResponse.from_dict)

    async def get(
        self,
        *,
        backfill_id: str,
        namespace: str | None = None,
    ) -> Result[APIBackfillGetResponse]:
        """Retrieves a backfill ticket by ID

        Returns a backfill ticket by its ID.

        Required permission: NAMESPACE:{namespace}:MATCHMAKING:BACKFILL [READ]

        Args:
            backfill_id: Unique identifier of the backfill ticket to retrieve.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/match2/v1/namespaces/{namespace}/backfill/{backfillID}"
            )
            .with_bearer_token()
            .with_path_param("backfillID", backfill_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIBackfillGetResponse.from_dict)

    async def delete(
        self,
        *,
        backfill_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a backfill ticket

        Deletes an existing backfill ticket.

        Required permission: NAMESPACE:{namespace}:MATCHMAKING:BACKFILL [DELETE]

        Args:
            backfill_id: Unique identifier of the backfill ticket to delete.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/match2/v1/namespaces/{namespace}/backfill/{backfillID}"
            )
            .with_bearer_token()
            .with_path_param("backfillID", backfill_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def accept(
        self,
        *,
        backfill_id: str,
        body: APIBackFillAcceptRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGameSession]:
        """Accepts a backfill proposal

        Accepts a backfill proposal for the specified backfill ticket. Use **acceptedTicketIds** to selectively accept specific tickets; the matchmaker rejects and reactivates any unlisted tickets for future proposals. Omit **acceptedTicketIds** or leave it nil to accept all tickets in the proposal.

        Required permission: NAMESPACE:{namespace}:MATCHMAKING:BACKFILL [UPDATE]

        Args:
            backfill_id: Unique identifier of the backfill ticket whose proposal to accept.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/match2/v1/namespaces/{namespace}/backfill/{backfillID}/proposal/accept"
            )
            .with_bearer_token()
            .with_path_param("backfillID", backfill_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGameSession.from_dict)

    async def reject(
        self,
        *,
        backfill_id: str,
        body: APIBackFillRejectRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Rejects a backfill proposal

        Rejects the current backfill proposal for the specified namespace.

        Required permission: NAMESPACE:{namespace}:MATCHMAKING:BACKFILL [UPDATE]

        Args:
            backfill_id: Unique identifier of the backfill ticket whose proposal to reject.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/match2/v1/namespaces/{namespace}/backfill/{backfillID}/proposal/reject"
            )
            .with_bearer_token()
            .with_path_param("backfillID", backfill_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)


class AdminBackfillResource:
    """Admin backfill endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def search(
        self,
        *,
        from_time: str | None = None,
        is_active: bool | None = None,
        limit: int | None = None,
        match_pool: str | None = None,
        offset: int | None = None,
        player_id: str | None = None,
        region: str | None = None,
        session_id: str | None = None,
        to_time: str | None = None,
        namespace: str | None = None,
    ) -> Result[APIListBackfillQueryResponse]:
        """Queries backfill tickets in the namespace

        Queries backfill tickets in the namespace. Supports filtering by active status, match pool, time range, session ID, player ID, and region. Pagination is offset-based using the limit and offset parameters.

        Required permission: ADMIN:NAMESPACE:{namespace}:MATCHMAKING:BACKFILL [READ]

        Args:
            namespace: Game namespace
            from_time: Beginning of backfill ticket creation time range in RFC 3339 format e.g. 2022-10-21T07:20:50Z
            is_active: Whether to filter to only active backfill tickets. Omit to return both active and inactive.
            limit: Number of results to return
            match_pool: Name of the match pool to filter backfill tickets by.
            offset: Number of results to skip for pagination
            player_id: Player ID of the backfilled session (WARNING: slow)
            region: Preferred region of the backfilled session (WARNING: slow)
            session_id: Unique identifier of the backfill session to filter by.
            to_time: End of backfill ticket creation time range in RFC 3339 format e.g. 2022-10-21T07:20:50Z
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/match2/v1/namespaces/{namespace}/backfill"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if from_time is not None:
            builder = builder.with_query_param("fromTime", from_time)
        if is_active is not None:
            builder = builder.with_query_param("isActive", is_active)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if match_pool is not None:
            builder = builder.with_query_param("matchPool", match_pool)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if player_id is not None:
            builder = builder.with_query_param("playerID", player_id)
        if region is not None:
            builder = builder.with_query_param("region", region)
        if session_id is not None:
            builder = builder.with_query_param("sessionID", session_id)
        if to_time is not None:
            builder = builder.with_query_param("toTime", to_time)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIListBackfillQueryResponse.from_dict)
