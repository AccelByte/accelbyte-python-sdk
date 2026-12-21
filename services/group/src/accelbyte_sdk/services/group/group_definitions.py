# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsCreateGroupConfigurationRequest,
    ModelsCreateGroupConfigurationResponse,
    ModelsGetGroupConfigurationResponse,
    ModelsListConfigurationResponse,
    ModelsUpdateGroupConfigurationGlobalRulesRequest,
    ModelsUpdateGroupConfigurationRequest,
    ModelsUpdateGroupConfigurationResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminGroupDefinitionsResource:
    """Admin group-definitions endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsListConfigurationResponse]:
        """Lists group configurations

        Retrieves the group service configuration for the namespace. This configuration defines the main rules of the service, and each namespace has its own configuration. Supports pagination via the limit and offset query parameters.

        Required permission: ADMIN:NAMESPACE:{namespace}:GROUP:CONFIGURATION [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/group/v1/admin/namespaces/{namespace}/configuration"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsListConfigurationResponse.from_dict)

    async def create(
        self,
        *,
        body: ModelsCreateGroupConfigurationRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsCreateGroupConfigurationResponse]:
        """Creates a new group configuration

        Creates a new group service configuration for the namespace. Before creating the configuration, ensure that the member roles for admin and group member already exist.

        For each global rule, specify the rule detail with these fields:

        * **ruleAttribute**: attribute of the player to check
        * **ruleCriteria**: criteria for the value. Valid values: EQUAL, MINIMUM, MAXIMUM
        * **ruleValue**: value to check against

        Set allowedAction to any valid action in the Group Service. For this configuration, the only valid value is `createGroup`.

        Required permission: ADMIN:NAMESPACE:{namespace}:GROUP:CONFIGURATION [CREATE]
        Required client scope: social

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/group/v1/admin/namespaces/{namespace}/configuration"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreateGroupConfigurationResponse.from_dict)

    async def set_default(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ModelsCreateGroupConfigurationResponse]:
        """Initiates the default group service configuration for the namespace

        Initiates a default group service configuration for the namespace. Automatically creates default configuration and member roles with default permissions.

        Default permissions for the admin role include:
        - Permission to invite users to a group
        - Permission to accept or reject join requests
        - Permission to kick group members

        The default maximum member count is 50 with no global rules configured.

        Required permission: ADMIN:NAMESPACE:{namespace}:GROUP:CONFIGURATION [CREATE]
        Required client scope: social

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/group/v1/admin/namespaces/{namespace}/configuration/initiate"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreateGroupConfigurationResponse.from_dict)

    async def get(
        self,
        *,
        configuration_code: str,
        namespace: str | None = None,
    ) -> Result[ModelsGetGroupConfigurationResponse]:
        """Retrieves a group configuration

        By its configuration code. This configuration defines the main rules of the service, and each namespace has its own configuration.

        Required permission: ADMIN:NAMESPACE:{namespace}:GROUP:CONFIGURATION [READ]
        Required client scope: social

        Args:
            configuration_code: Group Configuration Code
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/group/v1/admin/namespaces/{namespace}/configuration/{configurationCode}"
            )
            .with_bearer_token()
            .with_path_param("configurationCode", configuration_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetGroupConfigurationResponse.from_dict)

    async def delete(
        self,
        *,
        configuration_code: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a group configuration

        By its configuration code. This configuration defines the main rules of the service, and each namespace has its own configuration.

        Required permission: ADMIN:NAMESPACE:{namespace}:GROUP:CONFIGURATION [DELETE]
        Required client scope: social

        Args:
            configuration_code: Group Configuration Code
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/group/v1/admin/namespaces/{namespace}/configuration/{configurationCode}"
            )
            .with_bearer_token()
            .with_path_param("configurationCode", configuration_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update(
        self,
        *,
        configuration_code: str,
        body: ModelsUpdateGroupConfigurationRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsUpdateGroupConfigurationResponse]:
        """Updates an existing group configuration

        By its configuration code. The groupAdminRoleId and groupMemberRoleId fields are read-only; update the member role to change permissions instead.

        Args:
            configuration_code: Group Configuration Code
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/group/v1/admin/namespaces/{namespace}/configuration/{configurationCode}"
            )
            .with_bearer_token()
            .with_path_param("configurationCode", configuration_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUpdateGroupConfigurationResponse.from_dict)

    async def update_global_rule(
        self,
        *,
        allowed_action: str,
        configuration_code: str,
        body: ModelsUpdateGroupConfigurationGlobalRulesRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsUpdateGroupConfigurationResponse]:
        """Updates a global rule in a group configuration

        Based on the allowed action. Replaces the existing rule permissions with those provided in the request.

        Required permission: ADMIN:NAMESPACE:{namespace}:GROUP:CONFIGURATION [UPDATE]
        Required client scope: social

        Args:
            allowed_action: Allowed Action. The value should be any actions in the service
            configuration_code: Group Configuration Code
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/group/v1/admin/namespaces/{namespace}/configuration/{configurationCode}/rules/{allowedAction}"
            )
            .with_bearer_token()
            .with_path_param("allowedAction", allowed_action)
            .with_path_param("configurationCode", configuration_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUpdateGroupConfigurationResponse.from_dict)

    async def delete_global_rule(
        self,
        *,
        allowed_action: str,
        configuration_code: str,
        namespace: str | None = None,
    ) -> Result[ModelsUpdateGroupConfigurationResponse]:
        """Deletes a global rule from a group configuration

        Based on the allowed action. Returns success even if the specified allowed action does not exist in the global rules.

        Required permission: ADMIN:NAMESPACE:{namespace}:GROUP:CONFIGURATION [UPDATE]
        Required client scope: social

        Args:
            allowed_action: Allowed Action. The value should be any actions in the service
            configuration_code: Group Configuration Code
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/group/v1/admin/namespaces/{namespace}/configuration/{configurationCode}/rules/{allowedAction}"
            )
            .with_bearer_token()
            .with_path_param("allowedAction", allowed_action)
            .with_path_param("configurationCode", configuration_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUpdateGroupConfigurationResponse.from_dict)
