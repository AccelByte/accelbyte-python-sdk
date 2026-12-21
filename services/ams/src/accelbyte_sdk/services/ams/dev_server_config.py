# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    APIDevelopmentServerConfigurationCreateRequest,
    APIDevelopmentServerConfigurationCreateResponse,
    APIDevelopmentServerConfigurationGetResponse,
    APIDevelopmentServerConfigurationListResponse,
    APIDevelopmentServerConfigurationUpdateRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminDevServerConfigResource:
    """Admin dev-server-config endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        count: int | None = None,
        image_id: str | None = None,
        name: str | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        sort_direction: str | None = None,
        namespace: str | None = None,
    ) -> Result[APIDevelopmentServerConfigurationListResponse]:
        """Lists development server configurations with pagination

        Lists development server configurations for the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:ARMADA:FLEET [READ]

        Args:
            namespace: Game namespace
            count: Defines the largest number of records returned in one page.
            image_id: Filter by image ID
            name: Filter by config name
            offset: Number of results to skip for pagination
            sort_by: Sort records by the given field
            sort_direction: Sort direction (ascending or descending)
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/development/server-configurations"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if count is not None:
            builder = builder.with_query_param("count", count)
        if image_id is not None:
            builder = builder.with_query_param("imageId", image_id)
        if name is not None:
            builder = builder.with_query_param("name", name)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if sort_direction is not None:
            builder = builder.with_query_param("sortDirection", sort_direction)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, APIDevelopmentServerConfigurationListResponse.from_dict
        )

    async def create(
        self,
        *,
        body: APIDevelopmentServerConfigurationCreateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[APIDevelopmentServerConfigurationCreateResponse]:
        """Creates a new development server configuration

        Creates a development server configuration for the namespace. Configuration names can be up to 128 characters and must match `^[.a-zA-Z0-9_-]+$`.

        Required permission: ADMIN:NAMESPACE:{namespace}:ARMADA:FLEET [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/development/server-configurations"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, APIDevelopmentServerConfigurationCreateResponse.from_dict
        )

    async def get(
        self,
        *,
        development_server_config_id: str,
        namespace: str | None = None,
    ) -> Result[APIDevelopmentServerConfigurationGetResponse]:
        """Retrieves a development server configuration

        Retrieves the specified development server configuration.

        Required permission: ADMIN:NAMESPACE:{namespace}:ARMADA:FLEET [READ]

        Args:
            development_server_config_id: The name of the development server configuration
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/development/server-configurations/{developmentServerConfigID}"
            )
            .with_bearer_token()
            .with_path_param("developmentServerConfigID", development_server_config_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, APIDevelopmentServerConfigurationGetResponse.from_dict
        )

    async def delete(
        self,
        *,
        development_server_config_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a development server configuration

        Deletes the specified development server configuration.

        Required permission: ADMIN:NAMESPACE:{namespace}:ARMADA:FLEET [DELETE]

        Args:
            development_server_config_id: The name of the development server configuration
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/development/server-configurations/{developmentServerConfigID}"
            )
            .with_bearer_token()
            .with_path_param("developmentServerConfigID", development_server_config_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update(
        self,
        *,
        development_server_config_id: str,
        body: APIDevelopmentServerConfigurationUpdateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates a development server configuration

        Updates the specified development server configuration.

        Required permission: ADMIN:NAMESPACE:{namespace}:ARMADA:FLEET [UPDATE]

        Args:
            development_server_config_id: The name of the development server configuration
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/development/server-configurations/{developmentServerConfigID}"
            )
            .with_bearer_token()
            .with_path_param("developmentServerConfigID", development_server_config_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
