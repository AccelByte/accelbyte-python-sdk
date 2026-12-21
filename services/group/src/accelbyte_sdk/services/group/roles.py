# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsAssignRoleToMemberRequest,
    ModelsCreateMemberRoleRequest,
    ModelsGetMemberRolesListResponse,
    ModelsGetUserGroupInformationResponse,
    ModelsMemberRoleResponse,
    ModelsRemoveRoleFromMemberRequest,
    ModelsUpdateMemberRolePermissionsRequest,
    ModelsUpdateMemberRoleRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class RolesResource:
    """Public roles endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_v1(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetMemberRolesListResponse]:
        """Lists member roles

        Lists all member roles in the namespace. Requires the GROUP:ROLE [READ] member role permission. Supports pagination via the limit and offset query parameters.

        Required client scope: social

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        warnings.warn(
            "list_v1 is deprecated: use list() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/group/v1/public/namespaces/{namespace}/roles"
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
        return parse(response.ok, ModelsGetMemberRolesListResponse.from_dict)

    async def update_v1(
        self,
        *,
        member_role_id: str,
        body: ModelsAssignRoleToMemberRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGetUserGroupInformationResponse]:
        """Assigns a role to a group member

        Assigns a member role to a group member. Requires the GROUP:ROLE [UPDATE] member role permission.

        Required client scope: social

        Args:
            member_role_id: Unique identifier for the member role to assign.
            namespace: Game namespace
        """
        warnings.warn(
            "update_v1 is deprecated: use update() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/group/v1/public/namespaces/{namespace}/roles/{memberRoleId}/members"
            )
            .with_bearer_token()
            .with_path_param("memberRoleId", member_role_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetUserGroupInformationResponse.from_dict)

    async def delete_v1(
        self,
        *,
        member_role_id: str,
        body: ModelsRemoveRoleFromMemberRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Removes a role from a group member

        Removes a member role from a group member. Requires the GROUP:ROLE [UPDATE] member role permission.

        Required client scope: social

        Args:
            member_role_id: Unique identifier for the member role to remove.
            namespace: Game namespace
        """
        warnings.warn(
            "delete_v1 is deprecated: use delete() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/group/v1/public/namespaces/{namespace}/roles/{memberRoleId}/members"
            )
            .with_bearer_token()
            .with_path_param("memberRoleId", member_role_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetMemberRolesListResponse]:
        """Lists member roles

        Lists all member roles in the namespace. Supports pagination via the limit and offset query parameters.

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
                + "/group/v2/public/namespaces/{namespace}/roles"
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
        return parse(response.ok, ModelsGetMemberRolesListResponse.from_dict)

    async def update(
        self,
        *,
        group_id: str,
        member_role_id: str,
        body: ModelsAssignRoleToMemberRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGetUserGroupInformationResponse]:
        """Assigns a role to a group member

        Assigns a member role to a group member. Requires the GROUP:ROLE [UPDATE] member role permission.

        Required client scope: social

        Args:
            group_id: Unique identifier for the group.
            member_role_id: Unique identifier for the member role to assign.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/group/v2/public/namespaces/{namespace}/roles/{memberRoleId}/groups/{groupId}/members"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("memberRoleId", member_role_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetUserGroupInformationResponse.from_dict)

    async def delete(
        self,
        *,
        group_id: str,
        member_role_id: str,
        body: ModelsRemoveRoleFromMemberRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Removes a role from a group member

        Removes a member role from a group member. Requires the GROUP:ROLE [UPDATE] member role permission.

        Required client scope: social

        Args:
            group_id: Unique identifier for the group.
            member_role_id: Unique identifier for the member role to remove.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/group/v2/public/namespaces/{namespace}/roles/{memberRoleId}/groups/{groupId}/members"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("memberRoleId", member_role_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)


class AdminRolesResource:
    """Admin roles endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetMemberRolesListResponse]:
        """Lists member roles

        Lists all member roles in the namespace. Supports pagination via the limit and offset query parameters.

        Required permission: ADMIN:NAMESPACE:{namespace}:GROUP:ROLE [READ]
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
                + "/group/v1/admin/namespaces/{namespace}/roles"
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
        return parse(response.ok, ModelsGetMemberRolesListResponse.from_dict)

    async def create(
        self,
        *,
        body: ModelsCreateMemberRoleRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsMemberRoleResponse]:
        """Creates a new member role

        With the specified permissions. For example, setting action 1 on GROUP:ROLE grants users with this role permission to create roles for group members.

        Required permission: ADMIN:NAMESPACE:{namespace}:GROUP:ROLE [CREATE]
        Required client scope: social

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/group/v1/admin/namespaces/{namespace}/roles"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsMemberRoleResponse.from_dict)

    async def get(
        self,
        *,
        member_role_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsMemberRoleResponse]:
        """Retrieves a member role

        By its ID.

        Required permission: ADMIN:NAMESPACE:{namespace}:GROUP:ROLE [READ]
        Required client scope: social

        Args:
            member_role_id: Unique identifier for the member role.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/group/v1/admin/namespaces/{namespace}/roles/{memberRoleId}"
            )
            .with_bearer_token()
            .with_path_param("memberRoleId", member_role_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsMemberRoleResponse.from_dict)

    async def delete(
        self,
        *,
        member_role_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a member role

        By its ID. Deletion fails if the role is currently assigned to a configuration as the admin or member role.

        Required permission: ADMIN:NAMESPACE:{namespace}:GROUP:ROLE [DELETE]
        Required client scope: social

        Args:
            member_role_id: Unique identifier for the member role to delete.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/group/v1/admin/namespaces/{namespace}/roles/{memberRoleId}"
            )
            .with_bearer_token()
            .with_path_param("memberRoleId", member_role_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update(
        self,
        *,
        member_role_id: str,
        body: ModelsUpdateMemberRoleRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsMemberRoleResponse]:
        """Updates a member role

        's name by its ID.

        Required permission: ADMIN:NAMESPACE:{namespace}:GROUP:ROLE [UPDATE]
        Required client scope: social

        Args:
            member_role_id: Unique identifier for the member role to update.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/group/v1/admin/namespaces/{namespace}/roles/{memberRoleId}"
            )
            .with_bearer_token()
            .with_path_param("memberRoleId", member_role_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsMemberRoleResponse.from_dict)

    async def update_permissions(
        self,
        *,
        member_role_id: str,
        body: ModelsUpdateMemberRolePermissionsRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsMemberRoleResponse]:
        """Updates permissions for a member role

        Replaces all permissions for a member role. For example, setting action 2 on GROUP:ROLE grants users with this role permission to read the roles of other members.

        Required permission: ADMIN:NAMESPACE:{namespace}:GROUP:ROLE [UPDATE]
        Required client scope: social

        Args:
            member_role_id: Unique identifier for the member role.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/group/v1/admin/namespaces/{namespace}/roles/{memberRoleId}/permissions"
            )
            .with_bearer_token()
            .with_path_param("memberRoleId", member_role_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsMemberRoleResponse.from_dict)
