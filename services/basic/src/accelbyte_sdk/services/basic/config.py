# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ConfigCreate,
    ConfigInfo,
    ConfigUpdate,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminConfigResource:
    """Admin config endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def create(
        self,
        *,
        body: ConfigCreate | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[ConfigInfo]:
        """Creates a config

        Creates a namespace configuration entry with a key-value pair.

        Required permission: ADMIN:NAMESPACE:{namespace}:BASIC:CONFIG [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/basic/v1/admin/namespaces/{namespace}/configs"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ConfigInfo.from_dict)

    async def get(
        self,
        *,
        config_key: str,
        namespace: str | None = None,
    ) -> Result[ConfigInfo]:
        """Retrieves a config

        Retrieves a configuration entry by key from the specified namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:BASIC:CONFIG [READ]

        Args:
            config_key: Configuration key to retrieve.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/basic/v1/admin/namespaces/{namespace}/configs/{configKey}"
            )
            .with_bearer_token()
            .with_path_param("configKey", config_key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ConfigInfo.from_dict)

    async def delete(
        self,
        *,
        config_key: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a config

        Deletes the specified configuration entry from the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:BASIC:CONFIG [DELETE]

        Args:
            config_key: Configuration key to delete.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/basic/v1/admin/namespaces/{namespace}/configs/{configKey}"
            )
            .with_bearer_token()
            .with_path_param("configKey", config_key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update(
        self,
        *,
        config_key: str,
        body: ConfigUpdate | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[ConfigInfo]:
        """Updates a config

        Updates the value of the specified configuration entry in the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:BASIC:CONFIG [UPDATE]

        Args:
            config_key: Configuration key to update.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/basic/v1/admin/namespaces/{namespace}/configs/{configKey}"
            )
            .with_bearer_token()
            .with_path_param("configKey", config_key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ConfigInfo.from_dict)

    async def get_publisher(
        self,
        *,
        config_key: str,
        namespace: str | None = None,
    ) -> Result[ConfigInfo]:
        """Retrieves a publisher config

        Retrieves a configuration entry from the publisher namespace by key.

        Required permission: ADMIN:NAMESPACE:{namespace}:BASIC:CONFIG [READ]

        Args:
            config_key: Configuration key to retrieve.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/basic/v1/admin/namespaces/{namespace}/publisher/configs/{configKey}"
            )
            .with_bearer_token()
            .with_path_param("configKey", config_key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ConfigInfo.from_dict)
