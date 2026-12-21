# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ListBaseResponseStr,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminNamespacesResource:
    """Admin namespaces endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(self) -> Result[ListBaseResponseStr]:
        """Retrieves all game telemetry namespaces available to the caller

        Retrieves the list of game telemetry namespaces available to the caller.

        Required permission: ADMIN:NAMESPACE:*:TELEMETRY [READ]
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/game-telemetry/v1/admin/namespaces")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ListBaseResponseStr.from_dict)
