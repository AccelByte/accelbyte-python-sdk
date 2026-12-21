# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    CampaignBatchNameChange,
    CampaignBatchNameInfo,
    CampaignCreate,
    CampaignDynamicInfo,
    CampaignInfo,
    CampaignPagingSlicedResult,
    CampaignUpdate,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminCampaignsResource:
    """Admin campaigns endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        limit: int | None = None,
        name: str | None = None,
        offset: int | None = None,
        tag: str | None = None,
        namespace: str | None = None,
    ) -> Result[CampaignPagingSlicedResult]:
        """Queries campaigns

        Queries campaigns with optional name (fuzzy match) and tag filters. Supports offset/limit pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:CAMPAIGN [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            name: Campaign name filter. Supports fuzzy match.
            offset: Number of results to skip for pagination
            tag: Campaign tag filter.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/campaigns"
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
        if tag is not None:
            builder = builder.with_query_param("tag", tag)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, CampaignPagingSlicedResult.from_dict)

    async def create(
        self,
        *,
        body: CampaignCreate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[CampaignInfo]:
        """Creates a campaign

        Create campaign. Other detail info: Returns: created campaign

        Required permission: ADMIN:NAMESPACE:{namespace}:CAMPAIGN [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/campaigns"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, CampaignInfo.from_dict)

    async def get(
        self,
        *,
        campaign_id: str,
        namespace: str | None = None,
    ) -> Result[CampaignInfo]:
        """Retrieves a campaign by ID

        Get campaign info. Other detail info: Returns: campaign info

        Required permission: ADMIN:NAMESPACE:{namespace}:CAMPAIGN [READ]

        Args:
            campaign_id: Campaign ID.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/campaigns/{campaignId}"
            )
            .with_bearer_token()
            .with_path_param("campaignId", campaign_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, CampaignInfo.from_dict)

    async def update(
        self,
        *,
        campaign_id: str,
        body: CampaignUpdate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[CampaignInfo]:
        """Updates a campaign

        Update campaign. Other detail info: Returns: updated campaign

        Required permission: ADMIN:NAMESPACE:{namespace}:CAMPAIGN [UPDATE]

        Args:
            campaign_id: Campaign ID.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/campaigns/{campaignId}"
            )
            .with_bearer_token()
            .with_path_param("campaignId", campaign_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, CampaignInfo.from_dict)

    async def rename_batch(
        self,
        *,
        campaign_id: str,
        body: CampaignBatchNameChange | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates the batch name for a campaign

        Change campaign batch name. Other detail info:

        Required permission: ADMIN:NAMESPACE:{namespace}:CAMPAIGN [UPDATE]

        Args:
            campaign_id: Campaign ID.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/campaigns/{campaignId}/batchName"
            )
            .with_bearer_token()
            .with_path_param("campaignId", campaign_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_batch_names(
        self,
        *,
        campaign_id: str,
        batch_name: str | None = None,
        limit: int | None = None,
        namespace: str | None = None,
    ) -> Result[list[CampaignBatchNameInfo]]:
        """Queries campaign batch names

        Query campaign batch name by fuzzy match. Other detail info: Returns: list of campaign batch names

        Required permission: ADMIN:NAMESPACE:{namespace}:CAMPAIGN [READ]

        Args:
            campaign_id: Campaign ID.
            namespace: Game namespace
            batch_name: Batch name filter. Supports fuzzy match.
            limit: Number of results to return
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/campaigns/{campaignId}/batchNames"
            )
            .with_bearer_token()
            .with_path_param("campaignId", campaign_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if batch_name is not None:
            builder = builder.with_query_param("batchName", batch_name)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [CampaignBatchNameInfo.from_dict(x) for x in d]
        )

    async def get_statistics(
        self,
        *,
        campaign_id: str,
        namespace: str | None = None,
    ) -> Result[CampaignDynamicInfo]:
        """Retrieves dynamic campaign statistics

        Get campaign dynamic. Other detail info: Returns: campaign dynamic

        Required permission: ADMIN:NAMESPACE:{namespace}:CAMPAIGN [READ]

        Args:
            campaign_id: Campaign ID.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/campaigns/{campaignId}/dynamic"
            )
            .with_bearer_token()
            .with_path_param("campaignId", campaign_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, CampaignDynamicInfo.from_dict)
