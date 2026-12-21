# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    APIExternalFailureMetricRecord,
    APIListMatchPoolsResponse,
    APIListMatchPoolTicketsResponse,
    APIMatchPool,
    APIMatchPoolConfig,
    APIPlayerMetricRecord,
    APITicketMetricResultRecord,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class MatchPoolsResource:
    """Public match-pools endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_metric(
        self,
        *,
        pool: str,
        namespace: str | None = None,
    ) -> Result[APITicketMetricResultRecord]:
        """Retrieves metrics for a match pool

        Returns metrics for the specified match pool. The result includes queueTime in seconds.

        Required permission: NAMESPACE:{namespace}:MATCHMAKING:POOL:METRICS [READ]

        Args:
            namespace: Game namespace
            pool: Name of the match pool
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/match2/v1/namespaces/{namespace}/match-pools/{pool}/metrics"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("pool", pool)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APITicketMetricResultRecord.from_dict)

    async def get_user_metric(
        self,
        *,
        pool: str,
        namespace: str | None = None,
    ) -> Result[APIPlayerMetricRecord]:
        """Retrieves player metrics for a match pool

        Returns player metrics for the specified match pool.

        Required permission: NAMESPACE:{namespace}:MATCHMAKING:POOL:METRICS [READ]

        Args:
            namespace: Game namespace
            pool: Name of the match pool
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/match2/v1/public/namespaces/{namespace}/match-pools/{pool}/metrics/player"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("pool", pool)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIPlayerMetricRecord.from_dict)


class AdminMatchPoolsResource:
    """Admin match-pools endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        limit: int | None = None,
        name: str | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[APIListMatchPoolsResponse]:
        """Lists match pools in the namespace

        Lists matchmaking pools in the namespace. Pagination is offset-based using the limit and offset query parameters.

        Required permission: NAMESPACE:{namespace}:MATCHMAKING:POOL [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            name: Match Pool name
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/match2/v1/namespaces/{namespace}/match-pools"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if name is not None:
            builder = builder.with_query_param("name", name)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIListMatchPoolsResponse.from_dict)

    async def create(
        self,
        *,
        body: APIMatchPool | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Creates a match pool

        Creates a new matchmaking pool.

        A pool operates independently of other pools — tickets only match with other tickets in the same pool. Each pool has its own matchmaking rules and logic.

        `ticket_expiration_seconds` and `backfill_ticket_expiration_seconds` default to 300 seconds (5 minutes) if not provided.

        Match Function specifies the name of the match logic server that matchmaking refers to. By default, 'default' and 'basic' are available. Match Function serves as the reference value for Match Function Overrides when not explicitly set.

        To use the matchmaking service default match logic, specify it in match_function_overrides. Example:
        {
        'match_function': 'custom',
        'match_function_overrides': {
        'validation': ['default','custom'],
        'make_matches': 'default'
        }
        }

        Required permission: NAMESPACE:{namespace}:MATCHMAKING:POOL [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/match2/v1/namespaces/{namespace}/match-pools"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get(
        self,
        *,
        pool: str,
        namespace: str | None = None,
    ) -> Result[APIMatchPool]:
        """Retrieves details for a match pool

        Returns configuration and details for the specified match pool.

        Required permission: NAMESPACE:{namespace}:MATCHMAKING:POOL [READ]

        Args:
            namespace: Game namespace
            pool: Name of the match pool
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/match2/v1/namespaces/{namespace}/match-pools/{pool}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("pool", pool)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIMatchPool.from_dict)

    async def update(
        self,
        *,
        pool: str,
        body: APIMatchPoolConfig | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[APIMatchPool]:
        """Updates a match pool

        Updates an existing matchmaking pool.

        ticket_expiration_seconds and backfill_ticket_expiration_seconds default to 300 seconds (5 minutes) if not provided.

        Match Function specifies the name of the match logic server that matchmaking refers to. By default, 'default' and 'basic' are available. Match Function serves as the reference value for Match Function Overrides when not explicitly set.

        To use the matchmaking service default match logic, specify it in match_function_overrides. Example:
        {
        'match_function': 'custom',
        'match_function_overrides': {
        'validation': ['default','custom'],
        'make_matches': 'default'
        }
        }

        Required permission: NAMESPACE:{namespace}:MATCHMAKING:POOL [UPDATE]

        Args:
            namespace: Game namespace
            pool: Name of the match pool
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/match2/v1/namespaces/{namespace}/match-pools/{pool}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("pool", pool)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIMatchPool.from_dict)

    async def delete(
        self,
        *,
        pool: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a match pool

        Deletes an existing matchmaking pool.

        Required permission: NAMESPACE:{namespace}:MATCHMAKING:POOL [DELETE]

        Args:
            namespace: Game namespace
            pool: Name of the match pool
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/match2/v1/namespaces/{namespace}/match-pools/{pool}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("pool", pool)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def create_error_metric(
        self,
        *,
        pool: str,
        body: APIExternalFailureMetricRecord | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Records an external flow failure metric for a match pool

        Records metrics for an external flow failure in the specified match pool.

        Required permission: NAMESPACE:{namespace}:MATCHMAKING:POOL:METRICS [CREATE]

        Args:
            namespace: Game namespace
            pool: Name of the match pool
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/match2/v1/namespaces/{namespace}/match-pools/{pool}/metrics/external-failure"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("pool", pool)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_user_metric(
        self,
        *,
        pool: str,
        namespace: str | None = None,
    ) -> Result[APIPlayerMetricRecord]:
        """Retrieves player metrics for a match pool

        Returns player metrics for the specified match pool.

        Required permission: ADMIN:NAMESPACE:{namespace}:MATCHMAKING:POOL:METRICS [READ]

        Args:
            namespace: Game namespace
            pool: Name of the match pool
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/match2/v1/namespaces/{namespace}/match-pools/{pool}/metrics/player"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("pool", pool)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIPlayerMetricRecord.from_dict)

    async def list_tickets(
        self,
        *,
        pool: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[APIListMatchPoolTicketsResponse]:
        """Retrieves tickets in the queue for a match pool

        Retrieves the current tickets in the matchmaking queue for a match pool. Returns the count and details for each queued ticket. Pagination is offset-based using the limit and offset query parameters.

        Required permission: ADMIN:NAMESPACE:{namespace}:MATCHMAKING:POOL:TICKETS [READ]

        Args:
            namespace: Game namespace
            pool: Name of the match pool
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/match2/v1/namespaces/{namespace}/match-pools/{pool}/tickets"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("pool", pool)
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIListMatchPoolTicketsResponse.from_dict)
