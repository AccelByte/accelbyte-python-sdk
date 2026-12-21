# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    PlatformAccountClosureHistoryInfo,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminPlatformClosureResource:
    """Admin platform-closure endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_user_history(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[list[PlatformAccountClosureHistoryInfo]]:
        """Retrieves platform account closure history for a user

        Get user platform account closure history.&lt;br&gt;

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:INTEGRATION [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/platform/closure/history"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [PlatformAccountClosureHistoryInfo.from_dict(x) for x in d],
        )
