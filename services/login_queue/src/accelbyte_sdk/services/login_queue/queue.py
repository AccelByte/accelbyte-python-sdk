# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelsConfigurationRequest,
    ApimodelsConfigurationResponse,
    ApimodelsQueueStatusResponse,
    ApimodelsRefreshTicketResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class QueueResource:
    """Public queue endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def refresh_ticket(
        self,
        *,
        ticket_id: str,
        namespace: str | None = None,
    ) -> Result[ApimodelsRefreshTicketResponse]:
        """Refreshes a login queue ticket

        Refreshes the current login queue ticket for the specified namespace. Supply the ticket in the `Authorization` header using the format `Bearer ticketID`. The operation returns `401 Unauthorized` when the ticket is empty or the service cannot find it.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/login-queue/v1/namespaces/{namespace}/ticket"
            )
            .with_header("Authorization", f"Bearer {ticket_id}")
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsRefreshTicketResponse.from_dict)

    async def cancel_ticket(
        self,
        *,
        ticket_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Cancels a login queue ticket

        Cancels the current login queue ticket for the specified namespace. Supply the ticket in the `Authorization` header using the format `Bearer ticketID`.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/login-queue/v1/namespaces/{namespace}/ticket"
            )
            .with_header("Authorization", f"Bearer {ticket_id}")
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)


class AdminQueueResource:
    """Admin queue endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_config(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ApimodelsConfigurationResponse]:
        """Retrieves login queue configuration

        Gets the login queue configuration for the specified namespace. If the namespace does not have a saved configuration, the operation returns the default configuration values.

        Required permission: ADMIN:NAMESPACE:{namespace}:QUEUE:CONFIG [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/login-queue/v1/admin/namespaces/{namespace}/config"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsConfigurationResponse.from_dict)

    async def update_config(
        self,
        *,
        body: ApimodelsConfigurationRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsConfigurationResponse]:
        """Updates login queue configuration

        Creates or updates the login queue configuration for the specified namespace. When the namespace does not already have a configuration, the operation creates one and applies default values to omitted fields. When a configuration already exists, the operation replaces it and enforces the documented numeric limits for concurrency, rate, grace periods, polling time, and safety margin percentage.

        Required permission: ADMIN:NAMESPACE:{namespace}:QUEUE:CONFIG [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/login-queue/v1/admin/namespaces/{namespace}/config"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsConfigurationResponse.from_dict)

    async def get_status(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ApimodelsQueueStatusResponse]:
        """Retrieves login queue status

        Returns the current status of the login queue for the specified namespace, including queue depth and processing metrics.

        Required permission: ADMIN:NAMESPACE:{namespace}:QUEUE [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/login-queue/v1/admin/namespaces/{namespace}/status"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsQueueStatusResponse.from_dict)
