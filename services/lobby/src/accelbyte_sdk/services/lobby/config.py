# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.file_part import FilePart
from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    LogconfigConfiguration,
    ModelsConfigList,
    ModelsConfigReq,
    ModelsImportConfigResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminConfigResource:
    """Admin config endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(self) -> Result[ModelsConfigList]:
        """Retrieves configuration for all namespaces

        Get lobby config of all namespaces. default MaxDSWaitTime is 120 (second)

        Required permission: ADMIN:NAMESPACE:*:LOBBY:CONFIG [READ]
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/lobby/v1/admin/config")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsConfigList.from_dict)

    async def get_log(self) -> Result[LogconfigConfiguration]:
        """Retrieves the current log configuration

        Get Log Configuration
                                logLevel use for logging in service, the value can use is trace|debug|info|warning|error|fatal|panic
                                socketLogEnabled is use for enable socket log
                                logLevelDB use for logging in DB, the value can use is trace|debug|info|warning|error|fatal|panic
                                slowQueryThreshold use for logging slow threshold in time measure is nano second

        Required permission: ADMIN:CONFIG:LOG [READ]
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/lobby/v1/admin/config/log")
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

        Update Log Configuration
                                        logLevel use for logging in service, the value can use is trace|debug|info|warning|error|fatal|panic
                                        socketLogEnabled is use for enable socket log
                                        logLevelDB use for logging in DB, the value can use is trace|debug|info|warning|error|fatal|panic
                                        slowQueryThreshold use for logging slow threshold in time measure is nano second

        Required permission: ADMIN:CONFIG:LOG [UPDATE]
        """
        builder = (
            self._sdk.raw()
            .patch(self._sdk.config.base_url() + "/lobby/v1/admin/config/log")
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, LogconfigConfiguration.from_dict)

    async def get(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ModelsConfigReq]:
        """Retrieves the configuration for a specified namespace

        Get lobby config of a namespace. default MaxDSWaitTime is 120 (second)

        Required permission: ADMIN:NAMESPACE:{namespace}:LOBBY:CONFIG [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/lobby/v1/admin/config/namespaces/{namespace}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsConfigReq.from_dict)

    async def update(
        self,
        *,
        body: ModelsConfigReq | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsConfigReq]:
        """Updates the configuration for a specified namespace

        Updates the lobby configuration for a namespace. MaxDSWaitTime must not be less than 1; if null, it defaults to 120 seconds.

        Required permission: ADMIN:NAMESPACE:{namespace}:LOBBY:CONFIG [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/lobby/v1/admin/config/namespaces/{namespace}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsConfigReq.from_dict)

    async def export(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[bytes]:
        """Exports the lobby configuration to a JSON file

        Exports the lobby configuration for the namespace to a JSON file. The exported file can be re-imported using the import operation.

        Required permission: ADMIN:NAMESPACE:{namespace}:LOBBY:CONFIG [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/lobby/v1/admin/config/namespaces/{namespace}/export"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def import_(
        self,
        *,
        file: FilePart | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsImportConfigResponse]:
        """Imports lobby configuration from a JSON file

        Imports lobby configuration from a JSON file, replacing the existing configuration. Use the export operation to generate the import file. The `MaxDSWaitTime` value must be at least 1; if omitted, it defaults to 120 seconds.

        Required permission: ADMIN:NAMESPACE:{namespace}:LOBBY:CONFIG [UPDATE]

        Args:
            namespace: Game namespace
            file: Configuration JSON file to import.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/lobby/v1/admin/config/namespaces/{namespace}/import"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if file is not None:
            builder = builder.with_multipart_file("file", file)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsImportConfigResponse.from_dict)
