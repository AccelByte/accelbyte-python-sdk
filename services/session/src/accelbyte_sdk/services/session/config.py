# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelsEnvironmentVariableListResponse,
    ApimodelsGlobalConfigurationResponse,
    ApimodelsPutGlobalConfigurationRequest,
    LogconfigConfiguration,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminConfigResource:
    """Admin config endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_log(self) -> Result[LogconfigConfiguration]:
        """Retrieves the log configuration

        Returns the current log level and configuration for the session service.

        Required permission: ADMIN:CONFIG:LOG [READ]
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/session/v1/admin/config/log")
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

        Updates the log level and configuration for the session service.

        Required permission: ADMIN:CONFIG:LOG [UPDATE]
        """
        builder = (
            self._sdk.raw()
            .patch(self._sdk.config.base_url() + "/session/v1/admin/config/log")
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, LogconfigConfiguration.from_dict)

    async def list_environment_variables(
        self,
    ) -> Result[ApimodelsEnvironmentVariableListResponse]:
        """Lists environment variables for the session service

        List of environment variables.

        Required permission: ADMIN:SESSION:CONFIGURATION:ENVIRONMENTVARIABLE [READ]
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url() + "/session/v1/admin/environment-variables"
            )
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsEnvironmentVariableListResponse.from_dict)

    async def list(self) -> Result[ApimodelsGlobalConfigurationResponse]:
        """Retrieves global configuration data

        Record of global configuration data.

        Required permission: ADMIN:NAMESPACE:SESSION:CONFIGURATION [READ]
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url() + "/session/v1/admin/global-configurations"
            )
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsGlobalConfigurationResponse.from_dict)

    async def update(
        self,
        *,
        body: ApimodelsPutGlobalConfigurationRequest | dict[str, Any],
    ) -> Result[ApimodelsGlobalConfigurationResponse]:
        """Creates or updates global configuration data

        Creates a new global configuration or replaces the existing one if it already exists.

        Required permission: ADMIN:NAMESPACE:SESSION:CONFIGURATION [UPDATE]
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url() + "/session/v1/admin/global-configurations"
            )
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsGlobalConfigurationResponse.from_dict)

    async def delete(self) -> Result[str]:
        """Deletes global configuration data

        Delete of global configuration data.

        Required permission: ADMIN:NAMESPACE:SESSION:CONFIGURATION [DELETE]
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url() + "/session/v1/admin/global-configurations"
            )
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)
