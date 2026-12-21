# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    NotificationPagingSlicedResult,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminIapNotificationsResource:
    """Admin iap-notifications endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        end_date: str | None = None,
        external_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        source: str | None = None,
        start_date: str | None = None,
        status: str | None = None,
        type_: str | None = None,
        namespace: str | None = None,
    ) -> Result[NotificationPagingSlicedResult]:
        """Queries third-party IAP notifications

        Lists third-party IAP platform notifications for the namespace. Returns paginated results using offset and limit.

        Required permission: ADMIN:NAMESPACE:{namespace}:INTEGRATION [READ]

        Args:
            namespace: Game namespace
            end_date: Allowed format: \\d{4}-\\d{2}-\\d{2}T\\d{2}:\\d{2}:\\d{2}Z
            external_id: External transaction identifier to filter notifications by.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            source: Platform source to filter notifications by.
            start_date: Allowed format: \\d{4}-\\d{2}-\\d{2}T\\d{2}:\\d{2}:\\d{2}Z
            status: Notification status to filter results by.
            type_: Notification type to filter results by.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/notifications"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if end_date is not None:
            builder = builder.with_query_param("endDate", end_date)
        if external_id is not None:
            builder = builder.with_query_param("externalId", external_id)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if source is not None:
            builder = builder.with_query_param("source", source)
        if start_date is not None:
            builder = builder.with_query_param("startDate", start_date)
        if status is not None:
            builder = builder.with_query_param("status", status)
        if type_ is not None:
            builder = builder.with_query_param("type", type_)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, NotificationPagingSlicedResult.from_dict)
