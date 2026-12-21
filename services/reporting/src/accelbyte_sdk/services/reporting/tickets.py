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
    RestapiTicketListResponse,
    RestapiTicketResponse,
    RestapiTicketStatisticResponse,
    RestapiUpdateTicketResolutionsRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminTicketsResource:
    """Admin tickets endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        category: str | None = None,
        extension_category: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        order: str | None = None,
        reported_user_id: str | None = None,
        sort_by: str | None = None,
        status: str | None = None,
        namespace: str | None = None,
    ) -> Result[RestapiTicketListResponse]:
        """Lists report tickets for a namespace

        Lists report tickets for a namespace with offset/limit pagination. Supports sorting by createdAt, reportsCount, or status.

        Required permission: ADMIN:NAMESPACE:{namespace}:TICKET [READ]

        Args:
            namespace: Game namespace
            category: Filter tickets by category
            extension_category: Filter tickets by extension category
            limit: Number of results to return
            offset: Number of results to skip for pagination
            order: Sort order for results. Valid values: asc or desc. Defaults to desc.
            reported_user_id: Filter reports by reportedUserId
            sort_by: Sort key for results. Valid values: createdAt, reportsCount, status. Defaults to createdAt.
            status: Filter tickets by status. Valid values: OPEN, AUTO_MODERATED, CLOSED.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/reporting/v1/admin/namespaces/{namespace}/tickets"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if category is not None:
            builder = builder.with_query_param("category", category)
        if extension_category is not None:
            builder = builder.with_query_param("extensionCategory", extension_category)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if order is not None:
            builder = builder.with_query_param("order", order)
        if reported_user_id is not None:
            builder = builder.with_query_param("reportedUserId", reported_user_id)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if status is not None:
            builder = builder.with_query_param("status", status)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RestapiTicketListResponse.from_dict)

    async def get_statistics(
        self,
        *,
        category: str,
        extension_category: str | None = None,
        namespace: str | None = None,
    ) -> Result[RestapiTicketStatisticResponse]:
        """Retrieves ticket statistics

        Retrieves ticket statistics for the namespace, filterable by category and extension category.

        Required permission: ADMIN:NAMESPACE:{namespace}:TICKET [READ]

        Args:
            namespace: Game namespace
            extension_category: Filter statistic by extension category
            category: Filter statistic by category
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/reporting/v1/admin/namespaces/{namespace}/tickets/statistic"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if extension_category is not None:
            builder = builder.with_query_param("extensionCategory", extension_category)
        builder = builder.with_query_param("category", category)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RestapiTicketStatisticResponse.from_dict)

    async def get(
        self,
        *,
        ticket_id: str,
        namespace: str | None = None,
    ) -> Result[RestapiTicketResponse]:
        """Retrieves a single report ticket

        Retrieves the ticket details for the specified ticket ID.

        Required permission: ADMIN:NAMESPACE:{namespace}:TICKET [READ]

        Args:
            namespace: Game namespace
            ticket_id: Ticket ID.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/reporting/v1/admin/namespaces/{namespace}/tickets/{ticketId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("ticketId", ticket_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RestapiTicketResponse.from_dict)

    async def delete(
        self,
        *,
        ticket_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a report ticket

        Deletes the ticket and all its associated reports.

        Required permission: ADMIN:NAMESPACE:{namespace}:TICKET [DELETE]

        Args:
            namespace: Game namespace
            ticket_id: Ticket ID.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/reporting/v1/admin/namespaces/{namespace}/tickets/{ticketId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("ticketId", ticket_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_reports(
        self,
        *,
        ticket_id: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[RestapiReportListResponse]:
        """Lists reports for a ticket

        Lists reports for the specified ticket, ordered by createdAt descending. Supports offset/limit pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:TICKET [READ]

        Args:
            namespace: Game namespace
            ticket_id: Ticket ID.
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/reporting/v1/admin/namespaces/{namespace}/tickets/{ticketId}/reports"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("ticketId", ticket_id)
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RestapiReportListResponse.from_dict)

    async def update_resolution(
        self,
        *,
        ticket_id: str,
        body: RestapiUpdateTicketResolutionsRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[RestapiTicketResponse]:
        """Updates a ticket's resolution status

        Updates the resolution status of the specified ticket to OPEN or CLOSED. You must include notes.

        Required permission: ADMIN:NAMESPACE:{namespace}:TICKET [UPDATE]

        Args:
            namespace: Game namespace
            ticket_id: Ticket ID.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/reporting/v1/admin/namespaces/{namespace}/tickets/{ticketId}/resolutions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("ticketId", ticket_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RestapiTicketResponse.from_dict)
