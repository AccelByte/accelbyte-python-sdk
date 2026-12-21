# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    DTOServiceConfigurationUpdateRequest,
    DTOServicesConfigurationResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminConfigResource:
    """Admin config endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_admin_email(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[list[str]]:
        """Retrieves admin email address configurations for the namespace

        Get list of admin email address configuration.
        Scope: account

        Required permission: ADMIN:NAMESPACE:{namespace}:EMAIL:CONFIGURATION [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/gdpr/admin/namespaces/{namespace}/emails/configurations"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def update_admin_email(
        self,
        *,
        body: list[str],
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates admin email addresses in the personal data notification list

        Update admin email address for receiving personal data request notification.
        Scope: account

        Required permission: ADMIN:NAMESPACE:{namespace}:EMAIL:CONFIGURATION [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/gdpr/admin/namespaces/{namespace}/emails/configurations"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def add_admin_email(
        self,
        *,
        body: list[str],
        namespace: str | None = None,
    ) -> Result[None]:
        """Adds admin email addresses to the personal data notification list

        Add admin email address for receiving personal data request notification.
        Scope: account

        Required permission: ADMIN:NAMESPACE:{namespace}:EMAIL:CONFIGURATION [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/gdpr/admin/namespaces/{namespace}/emails/configurations"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def remove_admin_email(
        self,
        *,
        emails: list[str],
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes admin email addresses from the personal data notification list

        Delete a list of admin email addresses to stop receiving personal data request notification.
        Scope: account

        Required permission: ADMIN:NAMESPACE:{namespace}:EMAIL:CONFIGURATION [DELETE]

        Args:
            namespace: Game namespace
            emails: List of admin email to delete
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/gdpr/admin/namespaces/{namespace}/emails/configurations"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("emails", emails)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_services(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[DTOServicesConfigurationResponse]:
        """Retrieves registered service configurations for the namespace

        Get Registered Services Configuration.
        Scope: account

        Required permission: ADMIN:NAMESPACE:{namespace}:GDPR:CONFIGURATION [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/gdpr/admin/namespaces/{namespace}/services/configurations"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, DTOServicesConfigurationResponse.from_dict)

    async def update_services(
        self,
        *,
        body: DTOServiceConfigurationUpdateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[DTOServiceConfigurationUpdateRequest]:
        """Updates registered service configurations for the namespace

        Update Registered Services Configuration.
        Scope: account

        Required permission: ADMIN:NAMESPACE:{namespace}:GDPR:CONFIGURATION [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/gdpr/admin/namespaces/{namespace}/services/configurations"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, DTOServiceConfigurationUpdateRequest.from_dict)

    async def reset_services(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[None]:
        """Resets registered service configurations to defaults

        **[TEST FACILITY ONLY]**
        Reset Registered Services Configuration to use the default configuration.
        Scope: account

        Required permission: ADMIN:NAMESPACE:{namespace}:GDPR:CONFIGURATION [DELETE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/gdpr/admin/namespaces/{namespace}/services/configurations/reset"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
