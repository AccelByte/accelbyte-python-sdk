# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsXRayConfigHTTPResponse,
    ModelsXRayConfigHTTPUpdateRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminXrayConfigResource:
    """Admin xray-config endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ModelsXRayConfigHTTPResponse]:
        """Retrieves the X-Ray configuration for the namespace

        Retrieves the X-Ray analytics configuration for the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:MATCHMAKING:XRAY [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/match2/v1/admin/namespaces/{namespace}/xray/config"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsXRayConfigHTTPResponse.from_dict)

    async def update(
        self,
        *,
        body: ModelsXRayConfigHTTPUpdateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates the X-Ray configuration for the namespace

        Updates the X-Ray analytics configuration for the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:MATCHMAKING:XRAY [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/match2/v1/admin/namespaces/{namespace}/xray/config"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
