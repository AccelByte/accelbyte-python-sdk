# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelRoleOverrideResponse,
    ModelRoleOverrideSourceResponse,
    ModelRoleOverrideStatsUpdateRequest,
    ModelRoleOverrideUpdateRequest,
    ModelRolePermissionResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminRoleOverrideResource:
    """Admin role-override endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get(
        self,
        *,
        identity: str,
        namespace: str | None = None,
    ) -> Result[ModelRoleOverrideResponse]:
        """Retrieves role override configuration

        Get role override config.
        This API has upsert behavior, if there is no config yet, it will create a new one with inactive status.

        Required permission: ADMIN:NAMESPACE:{namespace}:ROLE:OVERRIDE [READ]

        Args:
            namespace: Game namespace
            identity: Role identity
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/roleoverride"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("identity", identity)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelRoleOverrideResponse.from_dict)

    async def update(
        self,
        *,
        body: ModelRoleOverrideUpdateRequest | dict[str, Any],
        identity: str,
        namespace: str | None = None,
    ) -> Result[ModelRoleOverrideResponse]:
        """Updates role override configuration

        Is for updating role override config.
        Note:
        This API has upsert behavior, if there is no config yet, it will create a new one first.

        Required permission: ADMIN:NAMESPACE:{namespace}:ROLE:OVERRIDE [UPDATE]

        Args:
            namespace: Game namespace
            identity: Role identity
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/roleoverride"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        builder = builder.with_query_param("identity", identity)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelRoleOverrideResponse.from_dict)

    async def get_source(
        self,
        *,
        identity: str,
        namespace: str | None = None,
    ) -> Result[ModelRoleOverrideSourceResponse]:
        """Retrieves the source permission set for role overrides

        Get role source permission set.

        Required permission: ADMIN:NAMESPACE:{namespace}:ROLE:OVERRIDE [READ]

        Args:
            namespace: Game namespace
            identity: Role identity
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/roleoverride/source"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("identity", identity)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelRoleOverrideSourceResponse.from_dict)

    async def update_status(
        self,
        *,
        body: ModelRoleOverrideStatsUpdateRequest | dict[str, Any],
        identity: str,
        namespace: str | None = None,
    ) -> Result[ModelRoleOverrideResponse]:
        """Updates the active status of role override configuration

        Enable or disable the target role override feature in path namespace.
        Note:
        This API has upsert behavior, if there is no config yet, it will create a new one first.

        Required permission: ADMIN:NAMESPACE:{namespace}:ROLE:OVERRIDE [UPDATE]

        Args:
            namespace: Game namespace
            identity: Role identity
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/roleoverride/status"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        builder = builder.with_query_param("identity", identity)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelRoleOverrideResponse.from_dict)

    async def get_permissions(
        self,
        *,
        role_id: str,
        namespace: str | None = None,
    ) -> Result[ModelRolePermissionResponse]:
        """Retrieves namespace permissions for a role override

        Get role namespace permission set.

        Required permission: ADMIN:ROLE [READ]

        Args:
            namespace: Game namespace
            role_id: IAM role ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/roleoverride/{roleId}/permissions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("roleId", role_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelRolePermissionResponse.from_dict)
