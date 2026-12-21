# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelConfigValueResponse,
    ModelInternalConfigResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class ConfigResource:
    """Public config endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_public(self) -> Result[ModelInternalConfigResponse]:
        """Retrieves public system configuration values

        Retrieves publicly accessible system configuration values.
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/iam/v3/config/public")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelInternalConfigResponse.from_dict)

    async def get(
        self,
        *,
        config_key: str,
        namespace: str | None = None,
    ) -> Result[ModelConfigValueResponse]:
        """Retrieves a namespace configuration value

        Returns the value for the specified configuration key. The namespace must be a publisher or studio namespace.

        **Supported config keys:**
         * uniqueDisplayNameEnabled
         * usernameDisabled
         * mandatoryEmailVerificationEnabled
         * verificationCodeType

        If the key is verificationCodeType, the value format is '{collection}:{N}'; example: 'ABCDEFGHI:6', 'ABCDEFGHI1234:8', '01234567894:7'

        Args:
            config_key: The configuration key to retrieve.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/config/{configKey}"
            )
            .with_bearer_token()
            .with_path_param("configKey", config_key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelConfigValueResponse.from_dict)


class AdminConfigResource:
    """Admin config endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get(
        self,
        *,
        config_key: str,
        namespace: str | None = None,
    ) -> Result[ModelConfigValueResponse]:
        """Retrieves a configuration value by key

        Returns the value of a configuration key. The namespace must be a publisher or studio namespace.

        **Supported config keys:**
         * uniqueDisplayNameEnabled
         * usernameDisabled
         * mandatoryEmailVerificationEnabled

        Args:
            config_key: Configuration key to retrieve.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/config/{configKey}"
            )
            .with_bearer_token()
            .with_path_param("configKey", config_key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelConfigValueResponse.from_dict)
