# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    RestapiReportListResponse,
    RestapiSubmitReportRequest,
    RestapiSubmitReportResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class ReportsResource:
    """Public reports endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def create(
        self,
        *,
        body: RestapiSubmitReportRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[RestapiSubmitReportResponse]:
        """Submits a report

        Submit a report and will return ticket for reported object.
        The system creates a new ticket if no OPEN ticket exists for the reported object (based by `objectId` and `objectType`) in a namespace.

        User can only submit report once for each different user / object reported in the same OPEN ticket.
        Reporting the same user / object in the same OPEN ticket will return HTTP code 409 (conflict).

        Fill the 'reason' field with a 'reason title'
        Supported category: - UGC - USER - CHAT - EXTENSION

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/reporting/v1/public/namespaces/{namespace}/reports"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RestapiSubmitReportResponse.from_dict)


class AdminReportsResource:
    """Admin reports endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        category: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        reported_user_id: str | None = None,
        sort_by: str | None = None,
        namespace: str | None = None,
    ) -> Result[RestapiReportListResponse]:
        """Lists submitted reports for a namespace

        Lists submitted reports for a namespace with offset/limit pagination. Supports sorting by createdAt or updatedAt.

        Required permission: ADMIN:NAMESPACE:{namespace}:TICKET [READ]

        Args:
            namespace: Game namespace
            category: Filter reports by category
            limit: Number of results to return
            offset: Number of results to skip for pagination
            reported_user_id: Filter reports by reportedUserId
            sort_by: Sort field and direction. Valid values: createdAt:asc, createdAt:desc, updatedAt:asc, updatedAt:desc. Defaults to createdAt:desc.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/reporting/v1/admin/namespaces/{namespace}/reports"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if category is not None:
            builder = builder.with_query_param("category", category)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if reported_user_id is not None:
            builder = builder.with_query_param("reportedUserId", reported_user_id)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RestapiReportListResponse.from_dict)

    async def create(
        self,
        *,
        body: RestapiSubmitReportRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[RestapiSubmitReportResponse]:
        """Submits a report as an admin

        Submits a report for the specified user or content object and returns the associated ticket. Creates a new ticket if no open ticket exists for the reported object (matched by object ID and type) in the namespace. An admin can submit only one report per distinct user or object per open ticket; reporting the same target on the same open ticket returns a 409 conflict. Set the reason field to a reason title. Supported categories: UGC, USER, CHAT, EXTENSION.

        Required permission: ADMIN:NAMESPACE:{namespace}:TICKET [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/reporting/v1/admin/namespaces/{namespace}/reports"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RestapiSubmitReportResponse.from_dict)
