# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    TradeActionPagingSlicedResult,
    TradeChainActionHistoryInfo,
    TradeChainedActionCommitRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminTradesResource:
    """Admin trades endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def commit(
        self,
        *,
        body: TradeChainedActionCommitRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[TradeChainActionHistoryInfo]:
        """Commits a chain of trade operations

        Commits a chain of trade operations atomically. Supports FULFILL_ITEM actions.

        Required permission: ADMIN:NAMESPACE:{namespace}:TRADE [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/trade/commit"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TradeChainActionHistoryInfo.from_dict)

    async def get_history_by_criteria(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        status: str | None = None,
        type_: str | None = None,
        user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[TradeActionPagingSlicedResult]:
        """Retrieves trade history by criteria

        Retrieves trade history based on the provided criteria. Returns paginated results using offset and limit.

        Required permission: ADMIN:NAMESPACE:{namespace}:TRADE [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            status: Status of the trade (SUCCESS/FAIL)
            type_: Trade type filter.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/trade/history/byCriteria"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if status is not None:
            builder = builder.with_query_param("status", status)
        if type_ is not None:
            builder = builder.with_query_param("type", type_)
        if user_id is not None:
            builder = builder.with_query_param("userId", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TradeActionPagingSlicedResult.from_dict)

    async def get_history_by_transaction_id(
        self,
        *,
        transaction_id: str,
        namespace: str | None = None,
    ) -> Result[TradeChainActionHistoryInfo]:
        """Retrieves trade history by transaction ID

        Retrieves the trade history entry for the specified transaction.

        Required permission: ADMIN:NAMESPACE:{namespace}:TRADE [READ]

        Args:
            namespace: Game namespace
            transaction_id: Transaction ID to query the trade history
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/trade/{transactionId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("transactionId", transaction_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TradeChainActionHistoryInfo.from_dict)
