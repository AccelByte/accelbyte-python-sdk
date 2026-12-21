# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    APIMatchTicketRequest,
    APIMatchTicketResponse,
    APIMatchTicketStatus,
    APIMatchTicketStatuses,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class MatchTicketsResource:
    """Public match-tickets endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def create(
        self,
        *,
        body: APIMatchTicketRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[APIMatchTicketResponse]:
        """Creates a matchmaking ticket

        Creates a new request for matchmaking.

        Cross Platform: Allow player to play game with 'all' registered platforms.
        1. You can enable Cross Platform through session service or create match ticket.
        a. via ticket: specify several cross_platform on create match ticket attributes. **[DEPRECATED]** client should not send from attribute; the backend populates `cross_platform` automatically.
        This value will override player attributes in session service. e.g. cross_platform:[xbox,psn,steam]
        b. via session service: set player/party cross_platform attributes.
        c. Enable match options ruleset with name cross_platform and type 'all'.
        ```
        {
        'name': 'co-op',
        'data': {
        'alliance': {
        'min_number': 1,
        'max_number': 1,
        'player_min_number': 1,
        'player_max_number': 4
        },
        'match_options': {
        'options': [
        {'name': 'cross_platform', 'type': 'all'}
        ]
        }
        }
        }
        ```
        2. Cross Platform can be disabled from the matchpool configuration `crossplay_disabled=true`
        3. When matchpool `crossplay_disabled=false`
        * request attribute cross_platform is empty **[Recommended]**:
        * Matchmaking will consider Party leader `crossplayEnabled` preference or Session attribute `crossplayEnabled` preference.
        * When `crossplayEnabled=true` matchmaking populates `cross_platforms` attributes from [active login methods](/iam/apidocs/#/Third%20Party%20Credential/RetrieveAllActiveThirdPartyLoginPlatformCredentialPublicV3), otherwise it sets them to the leader's current platform.
        * When `crossplayEnabled=false` matchmaking sets `cross_platforms` attributes to the user's currentPlatform.
        * request attribute cross_platform is not empty **[Not Recommended]**:
        * Cross Platform can be disabled with specify only ONE cross_platform. Current matchmaking use this behavior. e.g. cross_platform:[xbox]
        * Multiple cross_platform values is considered to be crossplay enabled
        4. This behavior only works for Default Matchmaker. Custom matchmaker (custom gRPC matchmaker) need to consider this on its own implementation.

        ExcludedSessions: allow player to list out game sessions that they want to avoid matching, for example a match that they've recently left or get kicked out from.

        Required permission: NAMESPACE:{namespace}:MATCHMAKING:TICKET [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/match2/v1/namespaces/{namespace}/match-tickets"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIMatchTicketResponse.from_dict)

    async def get_my(
        self,
        *,
        limit: int | None = None,
        match_pool: str | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[APIMatchTicketStatuses]:
        """Retrieves match tickets for the current user

        Retrieves matchmaking tickets belonging to the current user. Pagination is offset-based using the limit and offset query parameters.

        Required permission: NAMESPACE:{namespace}:MATCHMAKING:TICKET [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            match_pool: Name of the match pool to filter tickets by.
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/match2/v1/namespaces/{namespace}/match-tickets/me"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if match_pool is not None:
            builder = builder.with_query_param("matchPool", match_pool)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIMatchTicketStatuses.from_dict)

    async def get(
        self,
        *,
        ticketid: str,
        namespace: str | None = None,
    ) -> Result[APIMatchTicketStatus]:
        """Retrieves details for a match ticket

        Returns the details of the specified matchmaking ticket.

        Required permission: NAMESPACE:{namespace}:MATCHMAKING:TICKET [READ]

        Args:
            namespace: Game namespace
            ticketid: Id of the ticket to get the status of
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/match2/v1/namespaces/{namespace}/match-tickets/{ticketid}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("ticketid", ticketid)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIMatchTicketStatus.from_dict)

    async def delete(
        self,
        *,
        ticketid: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a matchmaking ticket

        Deletes an existing matchmaking ticket.

        Required permission: NAMESPACE:{namespace}:MATCHMAKING:TICKET [DELETE]

        Args:
            namespace: Game namespace
            ticketid: ID of the match ticket
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/match2/v1/namespaces/{namespace}/match-tickets/{ticketid}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("ticketid", ticketid)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
