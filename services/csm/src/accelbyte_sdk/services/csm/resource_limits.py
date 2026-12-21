# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelCSMAppLimitsV5Response,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminResourceLimitsResource:
    """Admin resource-limits endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ApimodelCSMAppLimitsV5Response]:
        """Get Extend App configurable limits (v5)

        Returns the Extend App configurable limits used by the AB Portal for
        pre-create validation (replica limit, cpu/memory limits, autoscaling
        bounds, max notification subscribers). No permission required — auth
        is valid token + valid audience + validated studio only.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/resources/limits"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelCSMAppLimitsV5Response.from_dict)
