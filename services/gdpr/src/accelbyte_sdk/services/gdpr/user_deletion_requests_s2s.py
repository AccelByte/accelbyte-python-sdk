# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    DTOListFinishedDataDeletion,
    ModelsS2SRequestDeleteResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminUserDeletionRequestsS2sResource:
    """Admin user-deletion-requests-s2s endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_finished(
        self,
        *,
        end: str,
        start: str,
        namespace: str | None = None,
    ) -> Result[DTOListFinishedDataDeletion]:
        """Lists finished account deletion requests within a time range

        Lists finished account deletion requests based on the specified time interval. The response excludes requests with status Request, Pending, or In-Progress.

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
                + "/gdpr/s2s/namespaces/{namespace}/deletions/finished"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("end", end)
        builder = builder.with_query_param("start", start)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, DTOListFinishedDataDeletion.from_dict)

    async def submit(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsS2SRequestDeleteResponse]:
        """Submits a user's account deletion request via server-to-server

        Submits an account deletion request for the specified user. The service accepts only publisher user IDs, not game user IDs.

        Required permission: ADMIN:NAMESPACE:{namespace}:S2S:INFORMATION:USER [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/gdpr/s2s/namespaces/{namespace}/users/{userId}/deletions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsS2SRequestDeleteResponse.from_dict)
