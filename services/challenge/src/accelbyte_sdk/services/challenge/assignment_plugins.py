# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelPluginAssignmentRequest,
    ModelPluginAssignmentResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminAssignmentPluginsResource:
    """Admin assignment-plugins endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ModelPluginAssignmentResponse]:
        """Retrieves the assignment plugin

        Retrieves the assignment plugin configuration for the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE:PLUGIN [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/plugins/assignment"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelPluginAssignmentResponse.from_dict)

    async def update(
        self,
        *,
        body: ModelPluginAssignmentRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelPluginAssignmentResponse]:
        """Updates the assignment plugin

        Updates the assignment plugin configuration for the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE:PLUGIN [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/plugins/assignment"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelPluginAssignmentResponse.from_dict)

    async def create(
        self,
        *,
        body: ModelPluginAssignmentRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelPluginAssignmentResponse]:
        """Creates an assignment plugin

        Creates an assignment plugin configuration for the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE:PLUGIN [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/plugins/assignment"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelPluginAssignmentResponse.from_dict)

    async def delete(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes the assignment plugin

        Deletes the configured assignment plugin for the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE:PLUGIN [DELETE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/plugins/assignment"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
