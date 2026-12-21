# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    DTOPlatformAccountClosureClientRequest,
    DTOPlatformAccountClosureClientResponse,
    DTOPlatformAccountClosureClientsResponse,
    DTOPlatformAccountClosureMockRequest,
    DTOServiceConfigurationUpdateRequest,
    DTOServicesConfigurationResponse,
    DTOUserPlatformAccountClosureHistoriesResponse,
    DTOXboxBPCertValidationRequest,
    DTOXboxBPCertValidationResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminPlatformClosureResource:
    """Admin platform-closure endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_clients(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[DTOPlatformAccountClosureClientsResponse]:
        """Retrieves platform account closure client configurations

        Get platform account closure configs.
        ------
        Platform:
                - steamnetwork
                - xbox
                - psn
        Scope: account

        Required permission: ADMIN:NAMESPACE:{namespace}:GDPR:CONFIGURATION [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/gdpr/admin/namespaces/{namespace}/platforms/closure/clients"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, DTOPlatformAccountClosureClientsResponse.from_dict)

    async def validate_xbox_business_partner_certificate(
        self,
        *,
        body: DTOXboxBPCertValidationRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[DTOXboxBPCertValidationResponse]:
        """Validates the Xbox Business Partner certificate file for account closure

        Checks whether the Xbox Business Partner certificate file has expired and returns its expiry date.

        Required permission: ADMIN:NAMESPACE:{namespace}:GDPR:CONFIGURATION [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/gdpr/admin/namespaces/{namespace}/platforms/xbox/closure/cert/validation"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, DTOXboxBPCertValidationResponse.from_dict)

    async def get_client(
        self,
        *,
        platform: str,
        namespace: str | None = None,
    ) -> Result[DTOPlatformAccountClosureClientResponse]:
        """Retrieves the account closure client configuration for the specified platform

        Get platform account closure config.
        The namespace should be **publisher or studio namespace**
        ---
        Platform:
                - steamnetwork
                - xbox
                - psn
        Scope: account

        Required permission: ADMIN:NAMESPACE:{namespace}:GDPR:CONFIGURATION [READ]

        Args:
            namespace: Game namespace
            platform: 3rd party platform
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/gdpr/admin/namespaces/{namespace}/platforms/{platform}/closure/client"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platform", platform)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, DTOPlatformAccountClosureClientResponse.from_dict)

    async def update_client(
        self,
        *,
        platform: str,
        body: DTOPlatformAccountClosureClientRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates the account closure client configuration for the specified platform

        Update platform account closure client.
        The namespace should be the **publisher or studio namespace**.
        ---
        Platform:
                - steamnetwork
                - xbox
                - psn
        Scope: account

        Required permission: ADMIN:NAMESPACE:{namespace}:GDPR:CONFIGURATION [UPDATE]

        Args:
            namespace: Game namespace
            platform: 3rd party platform
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/gdpr/admin/namespaces/{namespace}/platforms/{platform}/closure/client"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platform", platform)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def delete_client(
        self,
        *,
        platform: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes the account closure client configuration for the specified platform

        Delete platform account closure client.
        The namespace should be **publisher or studio namespace**
        ---
        Platform:
                - steamnetwork
                - xbox
                - psn
        Scope: account

        Required permission: ADMIN:NAMESPACE:{namespace}:GDPR:CONFIGURATION [DELETE]

        Args:
            namespace: Game namespace
            platform: 3rd party platform
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/gdpr/admin/namespaces/{namespace}/platforms/{platform}/closure/client"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platform", platform)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def mock_closure_event(
        self,
        *,
        platform: str,
        body: DTOPlatformAccountClosureMockRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Creates a mock account closure event for the specified platform

        Mock platform account closure data.
        -----
        **This is only for testing**
        Platform:
        - steamnetwork
        - xbox
        - psn
        Scope: account

        Required permission: ADMIN:NAMESPACE:{namespace}:GDPR:CONFIGURATION [UPDATE]

        Args:
            namespace: Game namespace
            platform: 3rd party platform
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/gdpr/admin/namespaces/{namespace}/platforms/{platform}/closure/mock"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platform", platform)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_services(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[DTOServicesConfigurationResponse]:
        """Retrieves platform account closure service configurations for the namespace

        Get registered platform account closure services configuration.
        Scope: account

        Required permission: ADMIN:NAMESPACE:{namespace}:GDPR:CONFIGURATION [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/gdpr/admin/namespaces/{namespace}/services/platforms/closure/config"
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
        """Updates platform account closure service configurations for the namespace

        Update registered platform account closure services configuration.
        Scope: account

        Required permission: ADMIN:NAMESPACE:{namespace}:GDPR:CONFIGURATION [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/gdpr/admin/namespaces/{namespace}/services/platforms/closure/config"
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
        """Resets platform account closure service configurations to defaults

        **[TEST FACILITY ONLY]**
        Reset registered platform account closure services configuration to use the default configuration.
        Scope: account

        Required permission: ADMIN:NAMESPACE:{namespace}:GDPR:CONFIGURATION [DELETE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/gdpr/admin/namespaces/{namespace}/services/platforms/closure/config"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_history(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        platform: str | None = None,
        user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[DTOUserPlatformAccountClosureHistoriesResponse]:
        """Retrieves platform account closure histories across users in the namespace

        Lists platform account closure histories across users in the namespace. Supported platforms: psn, steamnetwork, xbox. Supports offset-based pagination using the `limit` and `offset` parameters.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            platform: 3rd party platform
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/gdpr/admin/namespaces/{namespace}/users/platforms/closure/histories"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if platform is not None:
            builder = builder.with_query_param("platform", platform)
        if user_id is not None:
            builder = builder.with_query_param("userId", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, DTOUserPlatformAccountClosureHistoriesResponse.from_dict
        )
