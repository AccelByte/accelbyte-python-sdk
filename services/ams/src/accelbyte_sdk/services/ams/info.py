# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    APIAMSRegionsResponse,
    APIInstanceTypesResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class InfoResource:
    """Public info endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_upload_url(self) -> Result[None]:
        """Retrieves an upload URL for an image

        Returns a temporary URL that clients can use to upload an image.
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/ams/v1/upload-url")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)


class AdminInfoResource:
    """Admin info endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_regions(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[APIAMSRegionsResponse]:
        """Retrieves available AMS regions

        Retrieves the AMS regions available to the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:ARMADA [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/regions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIAMSRegionsResponse.from_dict)

    async def list_supported_instances(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[APIInstanceTypesResponse]:
        """Retrieves available instance types for the current account

        Retrieves the supported instance types for the current account in the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:ARMADA [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/supported-instances"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIInstanceTypesResponse.from_dict)
