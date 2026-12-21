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
    ModelsConfigExport,
    ModelsConfigList,
    ModelsConfigResponse,
    ModelsImportConfigResponse,
    ModelsPublicConfigResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class ConfigResource:
    """Public config endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ModelsPublicConfigResponse]:
        """Retrieves the public chat configuration for a namespace

        Get chat config of a namespace.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/chat/v1/public/config/namespaces/{namespace}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPublicConfigResponse.from_dict)


class AdminConfigResource:
    """Admin config endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(self) -> Result[ModelsConfigList]:
        """Retrieves configuration for all namespaces

        Get chat config of all namespaces.

        Required permission: ADMIN:NAMESPACE:*:CHAT:CONFIG [READ]
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/chat/v1/admin/config")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsConfigList.from_dict)

    async def get_log(self) -> Result[LogconfigConfiguration]:
        """Retrieves the log configuration

        Returns the current log configuration for the chat service, including log levels, socket logging, and database query logging settings.

        Required permission: ADMIN:CONFIG:LOG [READ]
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/chat/v1/admin/config/log")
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

        Updates the log configuration for the chat service. Omit fields to perform a partial update.

        Required permission: ADMIN:CONFIG:LOG [UPDATE]
        """
        builder = (
            self._sdk.raw()
            .patch(self._sdk.config.base_url() + "/chat/v1/admin/config/log")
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
    ) -> Result[ModelsConfigResponse]:
        """Retrieves the chat configuration for a namespace

        Get chat config of a namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:CONFIG [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/chat/v1/admin/config/namespaces/{namespace}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsConfigResponse.from_dict)

    async def update(
        self,
        *,
        body: ModelsConfigResponse | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsConfigResponse]:
        """Updates the chat configuration for a namespace

        Update chat config of a namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:CONFIG [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/chat/v1/admin/config/namespaces/{namespace}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsConfigResponse.from_dict)

    async def export(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ModelsConfigExport]:
        """Exports the chat configuration to a JSON file

        Exports the chat configuration for a namespace as a JSON file. The exported file can be re-imported using the import operation.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:CONFIG [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/chat/v1/admin/config/namespaces/{namespace}/export"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsConfigExport.from_dict)

    async def import_(
        self,
        *,
        file: FilePart | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsImportConfigResponse]:
        """Imports chat configuration from a JSON file

        Imports chat configuration from a JSON file, replacing the existing configuration. Use the export operation to download a file in the correct format.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:CONFIG [UPDATE]

        Args:
            namespace: Game namespace
            file: The JSON configuration file to import.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/chat/v1/admin/config/namespaces/{namespace}/import"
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
