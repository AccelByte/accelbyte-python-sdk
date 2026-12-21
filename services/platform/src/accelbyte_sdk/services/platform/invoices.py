# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    InvoiceSummary,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminInvoicesResource:
    """Admin invoices endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def download(
        self,
        *,
        end_time: str,
        feature: str,
        item_id: str,
        item_type: str,
        start_time: str,
        namespace: str | None = None,
    ) -> Result[bytes]:
        """Downloads invoice details as a CSV file

        Download invoice details as a csv file. Other detail info: Returns: invoice details csv file

        Required permission: ADMIN:NAMESPACE:{namespace}:ORDER [READ]

        Args:
            namespace: Game namespace
            end_time: End time is exclusive, using ISO 8601 format e.g. yyyy-MM-dd'T'HH:mm:ssZZ
            feature: Feature to filter invoice details by.
            item_id: Item identifier to filter invoice details by.
            item_type: Item type to filter invoice details by.
            start_time: Start time is inclusive, using ISO 8601 format e.g. yyyy-MM-dd'T'HH:mm:ssZZ
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/invoice/details.csv"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("endTime", end_time)
        builder = builder.with_query_param("feature", feature)
        builder = builder.with_query_param("itemId", item_id)
        builder = builder.with_query_param("itemType", item_type)
        builder = builder.with_query_param("startTime", start_time)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def generate_summary(
        self,
        *,
        end_time: str,
        feature: str,
        item_id: str,
        item_type: str,
        start_time: str,
        namespace: str | None = None,
    ) -> Result[InvoiceSummary]:
        """Generates an invoice summary

        Generate invoice summary. Other detail info: Returns: query orders

        Required permission: ADMIN:NAMESPACE:{namespace}:ORDER [READ]

        Args:
            namespace: Game namespace
            end_time: End time is exclusive, using ISO 8601 format e.g. yyyy-MM-dd'T'HH:mm:ssZZ
            feature: Feature to include in the summary.
            item_id: Item identifier to filter the summary by.
            item_type: Item type to filter the summary by.
            start_time: Start time is inclusive, using ISO 8601 format e.g. yyyy-MM-dd'T'HH:mm:ssZZ
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/invoice/summary"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("endTime", end_time)
        builder = builder.with_query_param("feature", feature)
        builder = builder.with_query_param("itemId", item_id)
        builder = builder.with_query_param("itemType", item_type)
        builder = builder.with_query_param("startTime", start_time)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, InvoiceSummary.from_dict)
