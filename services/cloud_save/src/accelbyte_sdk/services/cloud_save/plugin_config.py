# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsPluginRequest,
    ModelsPluginResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminPluginConfigResource:
    """Admin plugin-config endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ModelsPluginResponse]:
        """Retrieves the plugin configuration

        Returns the gRPC plugin configuration for the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLOUDSAVE:PLUGINS [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/plugins"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPluginResponse.from_dict)

    async def create(
        self,
        *,
        body: ModelsPluginRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsPluginResponse]:
        """Creates the plugin configuration

        Creates a new gRPC plugin configuration for the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLOUDSAVE:PLUGINS [CREATE]
        Required client scope: social

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/plugins"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPluginResponse.from_dict)

    async def delete(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes the plugin configuration

        Removes the gRPC plugin configuration for the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLOUDSAVE:PLUGINS [DELETE]
        Required client scope: social

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/plugins"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update(
        self,
        *,
        body: ModelsPluginRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsPluginResponse]:
        """Updates the plugin configuration

        Updates the gRPC plugin configuration for the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLOUDSAVE:PLUGINS [UPDATE]
        Required client scope: social

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/plugins"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPluginResponse.from_dict)
