# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class FleetCommanderResource:
    """Public fleet-commander endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def check_auth(self) -> Result[None]:
        """Checks if fleet commander can auth with AMS

        Checks whether Fleet Commander can communicate with AMS using the current IAM credentials.
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/ams/auth")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_version(self) -> Result[None]:
        """Retrieves version info

        Returns version information for the AMS service.
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/ams/version")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
