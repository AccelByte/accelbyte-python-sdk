# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelsConfigAlertRequestCreate,
    ApimodelsConfigAlertResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminAlertsResource:
    """Admin alerts endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ApimodelsConfigAlertResponse]:
        """Retrieves the alerts configuration for the namespace

        Returns the current alerts configuration for the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:CONFIGURATION [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/alerts-configuration"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsConfigAlertResponse.from_dict)

    async def update(
        self,
        *,
        body: ApimodelsConfigAlertRequestCreate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsConfigAlertResponse]:
        """Updates the alerts configuration for the namespace

        Updates the alerts configuration for the namespace. Required fields: namespace and durationDays (must be greater than 0).

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:CONFIGURATION [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/alerts-configuration"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsConfigAlertResponse.from_dict)

    async def create(
        self,
        *,
        body: ApimodelsConfigAlertRequestCreate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsConfigAlertResponse]:
        """Creates an alerts configuration for the namespace

        Creates an alerts configuration for the namespace. Required fields: namespace and durationDays (must be greater than 0).

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:CONFIGURATION [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/alerts-configuration"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsConfigAlertResponse.from_dict)

    async def delete(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes the alerts configuration for the namespace

        Permanently removes the alerts configuration for the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:CONFIGURATION [DELETE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/alerts-configuration"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
