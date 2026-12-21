# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelsPartyDetail,
    ApimodelsPartyDetailQueryResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminPartiesResource:
    """Admin parties endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        configuration_name: str | None = None,
        end_date: str | None = None,
        joinability: str | None = None,
        leader_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        order: str | None = None,
        order_by: str | None = None,
        party_id: str | None = None,
        start_date: str | None = None,
        user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsPartyDetailQueryResponse]:
        """Get all parties history.

        Get all parties.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:HISTORY [READ]

        Args:
            namespace: Game namespace
            configuration_name: Configuration Name
            end_date: End date time in RFC 3339 format: 2026-10-15T19:11:42Z
            joinability: joinability of the party
            leader_id: leader ID
            limit: Pagination limit
            offset: Pagination offset
            order: Order of the result. Supported: desc (default), asc
            order_by: Order result by specific attribute. Supported: created_at (default), updated_at
            party_id: party ID
            start_date: Start date time in RFC 3339 format: 2026-10-15T19:11:42Z
            user_id: user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/sessionhistory/v1/admin/namespaces/{namespace}/parties"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if configuration_name is not None:
            builder = builder.with_query_param("configurationName", configuration_name)
        if end_date is not None:
            builder = builder.with_query_param("endDate", end_date)
        if joinability is not None:
            builder = builder.with_query_param("joinability", joinability)
        if leader_id is not None:
            builder = builder.with_query_param("leaderID", leader_id)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if order is not None:
            builder = builder.with_query_param("order", order)
        if order_by is not None:
            builder = builder.with_query_param("orderBy", order_by)
        if party_id is not None:
            builder = builder.with_query_param("partyID", party_id)
        if start_date is not None:
            builder = builder.with_query_param("startDate", start_date)
        if user_id is not None:
            builder = builder.with_query_param("userID", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsPartyDetailQueryResponse.from_dict)

    async def get(
        self,
        *,
        session_id: str,
        namespace: str | None = None,
    ) -> Result[ApimodelsPartyDetail]:
        """Get party detail.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:HISTORY [READ]

        Args:
            namespace: Game namespace
            session_id: session ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/sessionhistory/v1/admin/namespaces/{namespace}/parties/{sessionId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsPartyDetail.from_dict)
