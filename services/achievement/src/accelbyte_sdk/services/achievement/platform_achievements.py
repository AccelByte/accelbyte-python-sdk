# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsBulkCreatePSNEventResponse,
    ModelsBulkCreatePSNEvents,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminPlatformAchievementsResource:
    """Admin platform-achievements endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def bulk_create_playstation_event(
        self,
        *,
        body: ModelsBulkCreatePSNEvents | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsBulkCreatePSNEventResponse]:
        """Creates PSN UDS events

        Creates PSN UDS events for the namespace. Players must sign in to IAM with a PlayStation token before AccelByte processes these events.

        Required permission: ADMIN:NAMESPACE:{namespace}:ACHIEVEMENT:PLATFORM [CREATE]
        Required client scope: social

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/achievement/v1/admin/namespaces/{namespace}/platforms/psn/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsBulkCreatePSNEventResponse.from_dict)
