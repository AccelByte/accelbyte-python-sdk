# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    APIListEnvironmentVariablesResponse,
    APINamespaceConfigList,
    APIPatchNamespaceConfigRequest,
    ConfigmodelsNamespaceConfig,
    LogconfigConfiguration,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class ConfigResource:
    """Public config endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_version(self) -> Result[None]:
        """Checks the service version

        Returns the current version of the Match2 service.
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/match2/version")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)


class AdminConfigResource:
    """Admin config endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_log(self) -> Result[LogconfigConfiguration]:
        """Retrieves the log configuration

        Returns the log configuration for the service.

        Required permission: ADMIN:CONFIG:LOG [READ]
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/match2/v1/admin/config/log")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, LogconfigConfiguration.from_dict)

    async def update_log(
        self,
        *,
        body: LogconfigConfiguration | dict[str, Any],
    ) -> Result[LogconfigConfiguration]:
        """Updates the log configuration

        Updates the log configuration for the service.

        Required permission: ADMIN:CONFIG:LOG [UPDATE]
        """
        builder = (
            self._sdk.raw()
            .patch(self._sdk.config.base_url() + "/match2/v1/admin/config/log")
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, LogconfigConfiguration.from_dict)

    async def list(self) -> Result[APINamespaceConfigList]:
        """Lists matchmaking configurations for all namespaces

        Lists matchmaking configurations across all namespaces. Only includes namespaces with a custom configuration applied.

        Required permission: ADMIN:NAMESPACE:*:MATCHMAKING:CONFIG [READ]
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/match2/v1/config")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APINamespaceConfigList.from_dict)

    async def get(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ConfigmodelsNamespaceConfig]:
        """Retrieves the matchmaking configuration for the namespace

        Returns the matchmaking configuration for the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:MATCHMAKING:CONFIG [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url() + "/match2/v1/config/namespaces/{namespace}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ConfigmodelsNamespaceConfig.from_dict)

    async def update(
        self,
        *,
        body: APIPatchNamespaceConfigRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ConfigmodelsNamespaceConfig]:
        """Updates the matchmaking configuration for the namespace

        Partially updates the matchmaking configuration for the namespace. Only fields included in the update take effect; omitted fields are left unchanged.

        Required permission: ADMIN:NAMESPACE:{namespace}:MATCHMAKING:CONFIG [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url() + "/match2/v1/config/namespaces/{namespace}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ConfigmodelsNamespaceConfig.from_dict)

    async def list_environment_variables(
        self,
    ) -> Result[APIListEnvironmentVariablesResponse]:
        """Lists environment variables

        Lists all environment variables available to the service.

        Required permission: ADMIN:MATCHMAKING:CONFIGURATION:ENVIRONMENTVARIABLE [READ]
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/match2/v1/environment-variables")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIListEnvironmentVariablesResponse.from_dict)
