# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    DTOListFinishedDataRequests,
    DTOS2SDataRequestSummary,
    ModelsS2SDataRetrievalResponse,
    ModelsS2SUserDataURL,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminUserAccessRequestsS2sResource:
    """Admin user-access-requests-s2s endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_finished(
        self,
        *,
        end: str,
        start: str,
        namespace: str | None = None,
    ) -> Result[DTOListFinishedDataRequests]:
        """Lists finished personal data requests within a time range

        Lists finished personal data requests based on the specified time interval. The response excludes requests with status Pending, In-Progress, or Canceled.

        For deleted accounts, the system anonymizes the user ID in the response.

        Required permission: ADMIN:NAMESPACE:{namespace}:S2S:INFORMATION:USER [READ]

        Args:
            namespace: Game namespace
            end: Finished end time (RFC3339 format, example: 2024-01-01T01:30:59.12Z). Cannot exceed current time. End time is exclusive
            start: Finished start time (RFC3339 format, example: 2024-01-01T01:30:59.12Z). Start time is inclusive
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/gdpr/s2s/namespaces/{namespace}/requests/finished"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("end", end)
        builder = builder.with_query_param("start", start)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, DTOListFinishedDataRequests.from_dict)

    async def get(
        self,
        *,
        request_id: str,
        namespace: str | None = None,
    ) -> Result[DTOS2SDataRequestSummary]:
        """Retrieves a personal data request by its ID

        Retrieves a personal data request by its ID. When the request is complete, returns a download URL for the data package.

        Required permission: ADMIN:NAMESPACE:{namespace}:S2S:INFORMATION:USER [READ]

        Args:
            namespace: Game namespace
            request_id: Unique identifier of the personal data request.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/gdpr/s2s/namespaces/{namespace}/requests/{requestId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("requestId", request_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, DTOS2SDataRequestSummary.from_dict)

    async def submit(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsS2SDataRetrievalResponse]:
        """Submits a personal data retrieval request via server-to-server

        Submits a personal data retrieval request for the specified user. The service accepts only publisher user IDs, not game user IDs.

        Required permission: ADMIN:NAMESPACE:{namespace}:S2S:INFORMATION:USER [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/gdpr/s2s/namespaces/{namespace}/users/{userId}/requests"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsS2SDataRetrievalResponse.from_dict)

    async def generate_download_url(
        self,
        *,
        request_date: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsS2SUserDataURL]:
        """Generates a personal data download URL via server-to-server

        Generates a download URL for the requested personal data. The service accepts only publisher user IDs, not game user IDs.

        Required permission: ADMIN:NAMESPACE:{namespace}:S2S:INFORMATION:USER [READ]

        Args:
            namespace: Game namespace
            request_date: Request date in RFC3339 format
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/gdpr/s2s/namespaces/{namespace}/users/{userId}/requests/{requestDate}/generate"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("requestDate", request_date)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsS2SUserDataURL.from_dict)
