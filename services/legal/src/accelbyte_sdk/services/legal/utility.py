# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    LegalReadinessStatusResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class UtilityResource:
    """Public utility endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def check_readiness(self) -> Result[LegalReadinessStatusResponse]:
        """Checks whether legal data is ready

        Readiness status defined as at least one legal base policy is present and having an active base policy.

        Required permission: NAMESPACE:{namespace}:LEGAL [READ]
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/agreement/public/readiness")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, LegalReadinessStatusResponse.from_dict)
