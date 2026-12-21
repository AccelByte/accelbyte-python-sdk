# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelsCreateIntegrationConfigurationReq,
    ApimodelsIntegrationConfigurationResp,
    ApimodelsListIntegrationConfigurationsResp,
    ApimodelsUpdateIntegrationConfigurationReq,
    ApimodelsUpdateStatusIntegrationConfigurationReq,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminIntegrationsResource:
    """Admin integrations endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsListIntegrationConfigurationsResp]:
        """Lists integration configurations

        Lists integration configurations in the namespace. Results use standard offset-based pagination. You can filter them with `limit`, `offset`, and `sortBy`.

        Required permission: ADMIN:NAMESPACE:{namespace}:INVENTORY:INTEGRATIONCONFIGURATION [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Sort order for the results. Valid values are `createdAt`, `createdAt:asc`, and `createdAt:desc`. Defaults to `createdAt`.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/integrationConfigurations"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsListIntegrationConfigurationsResp.from_dict)

    async def create(
        self,
        *,
        body: ApimodelsCreateIntegrationConfigurationReq | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsIntegrationConfigurationResp]:
        """Creates an integration configuration

        Creates an integration configuration in the namespace. Each namespace can have only one configuration for a given `serviceName`.

        Required permission: ADMIN:NAMESPACE:{namespace}:INVENTORY:INTEGRATIONCONFIGURATION [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/integrationConfigurations"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsIntegrationConfigurationResp.from_dict)

    async def update(
        self,
        *,
        integration_configuration_id: str,
        body: ApimodelsUpdateIntegrationConfigurationReq | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsIntegrationConfigurationResp]:
        """Updates an integration configuration

        Updates an integration configuration in the namespace. Each namespace can have only one configuration for a given `serviceName`.

        Required permission: ADMIN:NAMESPACE:{namespace}:INVENTORY:INTEGRATIONCONFIGURATION [UPDATE]

        Args:
            integration_configuration_id: Unique identifier for the integration configuration to update.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/integrationConfigurations/{integrationConfigurationId}"
            )
            .with_bearer_token()
            .with_path_param("integrationConfigurationId", integration_configuration_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsIntegrationConfigurationResp.from_dict)

    async def update_status(
        self,
        *,
        integration_configuration_id: str,
        body: ApimodelsUpdateStatusIntegrationConfigurationReq | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsIntegrationConfigurationResp]:
        """Updates integration configuration status

        Updates the status of an integration configuration in the namespace. Each namespace can have only one configuration for a given `serviceName`.

        Required permission: ADMIN:NAMESPACE:{namespace}:INVENTORY:INTEGRATIONCONFIGURATION [UPDATE]

        Args:
            integration_configuration_id: Unique identifier for the integration configuration to update.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/inventory/v1/admin/namespaces/{namespace}/integrationConfigurations/{integrationConfigurationId}/status"
            )
            .with_bearer_token()
            .with_path_param("integrationConfigurationId", integration_configuration_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsIntegrationConfigurationResp.from_dict)
