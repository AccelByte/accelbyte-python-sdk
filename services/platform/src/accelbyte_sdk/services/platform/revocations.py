# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    RevocationConfigInfo,
    RevocationConfigUpdate,
    RevocationHistoryPagingSlicedResult,
    RevocationRequest,
    RevocationResult,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminRevocationsResource:
    """Admin revocations endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_config(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[RevocationConfigInfo]:
        """Retrieves the revocation configuration for a namespace

        Get revocation configuration. Other detail info: Returns: Revocation config

        Required permission: ADMIN:NAMESPACE:{namespace}:REVOCATION[READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/revocation/config"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RevocationConfigInfo.from_dict)

    async def update_config(
        self,
        *,
        body: RevocationConfigUpdate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[RevocationConfigInfo]:
        """Updates the revocation configuration for a namespace

        Update revocation configuration. Other detail info: Returns: Revocation config

        Required permission: ADMIN:NAMESPACE:{namespace}:REVOCATION[UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/revocation/config"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RevocationConfigInfo.from_dict)

    async def delete_config(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes the revocation config for a namespace

        Delete revocation config.

        Required permission: ADMIN:NAMESPACE:{namespace}:REVOCATION[DELETE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/revocation/config"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_history(
        self,
        *,
        end_time: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        source: str | None = None,
        start_time: str | None = None,
        status: str | None = None,
        transaction_id: str | None = None,
        user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[RevocationHistoryPagingSlicedResult]:
        """Queries revocation histories in a namespace

        Queries revocation histories in the namespace. Returns paginated results using offset and limit.

        Required permission: ADMIN:NAMESPACE:{namespace}:REVOCATION[READ]

        Args:
            namespace: Game namespace
            end_time: End time is exclusive, using ISO 8601 format e.g. yyyy-MM-dd'T'HH:mm:ssZ
            limit: Number of results to return
            offset: Number of results to skip for pagination
            source: Revocation source filter.
            start_time: Start time is inclusive, using ISO 8601 format e.g. yyyy-MM-dd'T'HH:mm:ssZ
            status: Revocation status filter.
            transaction_id: Transaction ID to filter by.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/revocation/history"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if end_time is not None:
            builder = builder.with_query_param("endTime", end_time)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if source is not None:
            builder = builder.with_query_param("source", source)
        if start_time is not None:
            builder = builder.with_query_param("startTime", start_time)
        if status is not None:
            builder = builder.with_query_param("status", status)
        if transaction_id is not None:
            builder = builder.with_query_param("transactionId", transaction_id)
        if user_id is not None:
            builder = builder.with_query_param("userId", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RevocationHistoryPagingSlicedResult.from_dict)

    async def execute(
        self,
        *,
        user_id: str,
        body: RevocationRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[RevocationResult]:
        """Performs a revocation for a user

        Performs a revocation for a user.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:REVOCATION[UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/revocation"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RevocationResult.from_dict)
