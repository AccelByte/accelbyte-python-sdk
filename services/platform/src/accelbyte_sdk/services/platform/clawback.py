# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ClawbackInfo,
    IAPClawbackPagingSlicedResult,
    StreamEvent,
    XblClawbackEvent,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminClawbackResource:
    """Admin clawback endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_history(
        self,
        *,
        end_time: str | None = None,
        event_type: str | None = None,
        external_order_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        start_time: str | None = None,
        status: str | None = None,
        user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[IAPClawbackPagingSlicedResult]:
        """Queries IAP clawback history

        Query clawback history. Other detail info: Returns: paginated clawback history

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CLAWBACK[READ]

        Args:
            namespace: Game namespace
            end_time: End time is exclusive, using ISO 8601 format e.g. yyyy-MM-dd'T'HH:mm:ssZZ
            event_type: IAP event type to filter clawback history by.
            external_order_id: Third party order id
            limit: Number of results to return
            offset: Number of results to skip for pagination
            start_time: Start time is inclusive, using ISO 8601 format e.g. yyyy-MM-dd'T'HH:mm:ssZZ
            status: Clawback status to filter results by.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/clawback/histories"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if end_time is not None:
            builder = builder.with_query_param("endTime", end_time)
        if event_type is not None:
            builder = builder.with_query_param("eventType", event_type)
        if external_order_id is not None:
            builder = builder.with_query_param("externalOrderId", external_order_id)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if start_time is not None:
            builder = builder.with_query_param("startTime", start_time)
        if status is not None:
            builder = builder.with_query_param("status", status)
        if user_id is not None:
            builder = builder.with_query_param("userId", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, IAPClawbackPagingSlicedResult.from_dict)

    async def mock_playstation_event(
        self,
        *,
        body: StreamEvent | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[ClawbackInfo]:
        """Simulates a PlayStation clawback event for testing

        Mock Sync PlayStation Clawback event..

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CLAWBACK[CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/clawback/playstation/mock"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ClawbackInfo.from_dict)

    async def mock_xbox_event(
        self,
        *,
        body: XblClawbackEvent | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[ClawbackInfo]:
        """Simulates an Xbox clawback event for testing

        Mock Sync XBox Clawback event.

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CLAWBACK[CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/clawback/xbl/mock"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ClawbackInfo.from_dict)
