# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelLoginAllowlistRequest,
    ModelLoginAllowlistResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminAllowListResource:
    """Admin allow-list endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ModelLoginAllowlistResponse]:
        """Retrieves the login allowlist configuration

        Returns the login allowlist configuration for the specified namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:LOGINALLOWLIST [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/loginAllowlist"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelLoginAllowlistResponse.from_dict)

    async def update(
        self,
        *,
        body: ModelLoginAllowlistRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates the login allowlist configuration

        Updates the login allowlist configuration for the specified game namespace.
        roleIds: list of role IDs allowed to log in.
        Note: Only accepts game namespaces.

        Required permission: ADMIN:NAMESPACE:{namespace}:LOGINALLOWLIST [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/loginAllowlist"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
