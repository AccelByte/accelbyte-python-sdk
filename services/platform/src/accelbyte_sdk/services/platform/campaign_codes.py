# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    BulkOperationResult,
    CodeCreate,
    CodeCreateResult,
    CodeInfo,
    CodeInfoPagingSlicedResult,
    RedeemHistoryPagingSlicedResult,
    RedeemRequest,
    RedeemResult,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminCampaignCodesResource:
    """Admin campaign-codes endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        campaign_id: str,
        active_only: bool | None = None,
        batch_name: str | None = None,
        batch_no: list[int] | None = None,
        code: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        with_batch_name: bool | None = None,
        namespace: str | None = None,
    ) -> Result[CodeInfoPagingSlicedResult]:
        """Queries campaign codes

        Queries campaign codes with optional filters. Supports offset/limit pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:CAMPAIGN [READ]

        Args:
            campaign_id: Campaign ID.
            namespace: Game namespace
            active_only: When true, returns only active (non-redeemed, non-disabled) codes.
            batch_name: Filter by batch name.
            batch_no: Batch numbers to filter by.
            code: Filter by code value.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            with_batch_name: When true, includes the batch name in each code result.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/codes/campaigns/{campaignId}"
            )
            .with_bearer_token()
            .with_path_param("campaignId", campaign_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        if batch_name is not None:
            builder = builder.with_query_param("batchName", batch_name)
        if batch_no is not None:
            for item in batch_no:
                builder = builder.with_query_param("batchNo", item)
        if code is not None:
            builder = builder.with_query_param("code", code)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if with_batch_name is not None:
            builder = builder.with_query_param("withBatchName", with_batch_name)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, CodeInfoPagingSlicedResult.from_dict)

    async def create(
        self,
        *,
        campaign_id: str,
        body: CodeCreate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[CodeCreateResult]:
        """Creates campaign codes

        Creates campaign codes in a new batch. The batch number increments automatically based on the last creation.

        Required permission: ADMIN:NAMESPACE:{namespace}:CAMPAIGN [CREATE]

        Args:
            campaign_id: Campaign ID.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/codes/campaigns/{campaignId}"
            )
            .with_bearer_token()
            .with_path_param("campaignId", campaign_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, CodeCreateResult.from_dict)

    async def export(
        self,
        *,
        campaign_id: str,
        batch_name: str | None = None,
        batch_no: list[int] | None = None,
        with_batch_name: bool | None = None,
        namespace: str | None = None,
    ) -> Result[bytes]:
        """Downloads campaign codes as a CSV file

        Downloads all or a filtered batch of campaign codes as a CSV file.

        Required permission: ADMIN:NAMESPACE:{namespace}:CAMPAIGN [READ]

        Args:
            campaign_id: Campaign ID.
            namespace: Game namespace
            batch_name: Filter by batch name.
            batch_no: Filter by batch number.
            with_batch_name: When true, includes batch names in the CSV output.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/codes/campaigns/{campaignId}/codes.csv"
            )
            .with_bearer_token()
            .with_path_param("campaignId", campaign_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if batch_name is not None:
            builder = builder.with_query_param("batchName", batch_name)
        if batch_no is not None:
            for item in batch_no:
                builder = builder.with_query_param("batchNo", item)
        if with_batch_name is not None:
            builder = builder.with_query_param("withBatchName", with_batch_name)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def bulk_disable(
        self,
        *,
        campaign_id: str,
        batch_name: str | None = None,
        batch_no: list[int] | None = None,
        namespace: str | None = None,
    ) -> Result[BulkOperationResult]:
        """Disables campaign codes in bulk

        Disables all campaign codes matching the filter except those already redeemed.

        Required permission: ADMIN:NAMESPACE:{namespace}:CAMPAIGN [UPDATE]

        Args:
            campaign_id: Campaign ID.
            namespace: Game namespace
            batch_name: Filter by batch name. Matches all batches when not specified.
            batch_no: If not present will match all except 0
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/codes/campaigns/{campaignId}/disable/bulk"
            )
            .with_bearer_token()
            .with_path_param("campaignId", campaign_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if batch_name is not None:
            builder = builder.with_query_param("batchName", batch_name)
        if batch_no is not None:
            for item in batch_no:
                builder = builder.with_query_param("batchNo", item)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, BulkOperationResult.from_dict)

    async def bulk_enable(
        self,
        *,
        campaign_id: str,
        batch_name: str | None = None,
        batch_no: list[int] | None = None,
        namespace: str | None = None,
    ) -> Result[BulkOperationResult]:
        """Enables campaign codes in bulk

        Bulk enable campaign codes. Other detail info: Returns: the number of code actually enabled

        Required permission: ADMIN:NAMESPACE:{namespace}:CAMPAIGN [UPDATE]

        Args:
            campaign_id: Campaign ID.
            namespace: Game namespace
            batch_name: Filter by batch name. Matches all batches when not specified.
            batch_no: If not present will match all except 0
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/codes/campaigns/{campaignId}/enable/bulk"
            )
            .with_bearer_token()
            .with_path_param("campaignId", campaign_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if batch_name is not None:
            builder = builder.with_query_param("batchName", batch_name)
        if batch_no is not None:
            for item in batch_no:
                builder = builder.with_query_param("batchNo", item)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, BulkOperationResult.from_dict)

    async def list_redemptions(
        self,
        *,
        campaign_id: str,
        code: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[RedeemHistoryPagingSlicedResult]:
        """Queries campaign code redemption history

        Queries the redemption history for campaign codes with optional filters. Supports offset/limit pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:CAMPAIGN [READ]

        Args:
            campaign_id: Campaign ID.
            namespace: Game namespace
            code: Filter by code value.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/codes/campaigns/{campaignId}/history"
            )
            .with_bearer_token()
            .with_path_param("campaignId", campaign_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if code is not None:
            builder = builder.with_query_param("code", code)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if user_id is not None:
            builder = builder.with_query_param("userId", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RedeemHistoryPagingSlicedResult.from_dict)

    async def get(
        self,
        *,
        code: str,
        redeemable: bool | None = None,
        with_batch_name: bool | None = None,
        namespace: str | None = None,
    ) -> Result[CodeInfo]:
        """Retrieves campaign code information

        Get campaign code, it will check code whether available to redeem if redeemable true. Other detail info: Returns: code info

        Required permission: ADMIN:NAMESPACE:{namespace}:CAMPAIGN [READ]

        Args:
            code: Campaign code value.
            namespace: Game namespace
            redeemable: When true, checks whether the code is available to redeem.
            with_batch_name: When true, includes the batch name in the response.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/codes/{code}"
            )
            .with_bearer_token()
            .with_path_param("code", code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if redeemable is not None:
            builder = builder.with_query_param("redeemable", redeemable)
        if with_batch_name is not None:
            builder = builder.with_query_param("withBatchName", with_batch_name)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, CodeInfo.from_dict)

    async def disable(
        self,
        *,
        code: str,
        namespace: str | None = None,
    ) -> Result[CodeInfo]:
        """Disables a campaign code

        Disables an active code. The service rejects the request if a user already redeemed it.

        Required permission: ADMIN:NAMESPACE:{namespace}:CAMPAIGN [UPDATE]

        Args:
            code: Campaign code value.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/codes/{code}/disable"
            )
            .with_bearer_token()
            .with_path_param("code", code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, CodeInfo.from_dict)

    async def enable(
        self,
        *,
        code: str,
        namespace: str | None = None,
    ) -> Result[CodeInfo]:
        """Enables a campaign code

        Enable code. Other detail info: Returns: enabled code

        Required permission: ADMIN:NAMESPACE:{namespace}:CAMPAIGN [UPDATE]

        Args:
            code: Campaign code value.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/codes/{code}/enable"
            )
            .with_bearer_token()
            .with_path_param("code", code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, CodeInfo.from_dict)

    async def redeem(
        self,
        *,
        user_id: str,
        body: RedeemRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[RedeemResult]:
        """Redeems a campaign code for a user

        [SERVICE COMMUNICATION ONLY] Redeems a campaign code for a user. A code with ACTIVE status is not redeemable if the campaign itself is inactive.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:REDEMPTION [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/redemption"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RedeemResult.from_dict)
