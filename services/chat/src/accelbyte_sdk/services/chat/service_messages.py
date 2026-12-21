# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    LogAppMessageDeclaration,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class ServiceMessagesResource:
    """Public service-messages endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get(self) -> Result[list[LogAppMessageDeclaration]]:
        """Retrieves service-level messages

        Get the list of messages.
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/chat/v1/messages")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [LogAppMessageDeclaration.from_dict(x) for x in d]
        )
