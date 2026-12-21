# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    AccountcommonPermissions,
    AccountcommonRole,
    ModelAssignedUserV4Response,
    ModelAssignUserV4Request,
    ModelGetUsersResponseWithPagination,
    ModelListAssignedUsersV4Response,
    ModelListRoleV4Response,
    ModelRevokeUserV4Request,
    ModelRoleAdminStatusResponse,
    ModelRoleCreateV3Request,
    ModelRoleManagersResponses,
    ModelRoleMembersResponse,
    ModelRoleNamesResponse,
    ModelRoleResponse,
    ModelRoleResponseV1,
    ModelRoleResponseWithManagersAndPagination,
    ModelRoleUpdateRequest,
    ModelRoleV4Request,
    ModelRoleV4Response,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class RolesResource:
    """Public roles endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        after: str | None = None,
        before: str | None = None,
        is_wildcard: bool | None = None,
        limit: int | None = None,
    ) -> Result[ModelRoleNamesResponse]:
        """Retrieves non-admin roles

        Returns all non-admin roles.

        Args:
            after: Cursor for forward pagination
            before: Cursor for backward pagination
            is_wildcard: - true if the expected result should only returns records with wildcard = true - false if the expected result should only returns records with wildcard = false - empty (omitted) if the expected result should returns records with no wildcard filter at all
            limit: Number of results to return
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/iam/v3/public/roles")
            .with_bearer_token()
        )
        if after is not None:
            builder = builder.with_query_param("after", after)
        if before is not None:
            builder = builder.with_query_param("before", before)
        if is_wildcard is not None:
            builder = builder.with_query_param("isWildcard", is_wildcard)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelRoleNamesResponse.from_dict)

    async def get(
        self,
        *,
        role_id: str,
    ) -> Result[ModelRoleResponseV1]:
        """Retrieves a non-admin role by ID

        Returns the non-admin role for the specified role ID.

        Args:
            role_id: IAM role ID
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/iam/v3/public/roles/{roleId}")
            .with_bearer_token()
            .with_path_param("roleId", role_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelRoleResponseV1.from_dict)


class AdminRolesResource:
    """Admin roles endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_assigned_users_v3(
        self,
        *,
        role_id: str,
        after: int | None = None,
        before: int | None = None,
        limit: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelGetUsersResponseWithPagination]:
        """Retrieves admin users assigned to a role

        Retrieves admin users assigned to the specified role.

        Notes: This operation only accepts admin roles. An admin role has admin status and members.
        Use [GET] /roles/{roleId}/admin to check the role status.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER [READ]

        Args:
            namespace: Game namespace
            role_id: IAM role ID
            after: Cursor for forward pagination
            before: Cursor for backward pagination
            limit: Number of results to return
        """
        warnings.warn(
            "list_assigned_users_v3 is deprecated: use list_assigned_users() instead. This is API v3, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/roles/{roleId}/users"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("roleId", role_id)
        )
        if after is not None:
            builder = builder.with_query_param("after", after)
        if before is not None:
            builder = builder.with_query_param("before", before)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelGetUsersResponseWithPagination.from_dict)

    async def list_v3(
        self,
        *,
        after: str | None = None,
        before: str | None = None,
        is_wildcard: bool | None = None,
        limit: int | None = None,
    ) -> Result[ModelRoleResponseWithManagersAndPagination]:
        """Lists available roles

        Returns a paginated list of roles for the namespace.

        Required permission: ADMIN:ROLE [READ]

        Args:
            after: Cursor for forward pagination
            before: Cursor for backward pagination
            is_wildcard: - true if the expected result should only returns records with wildcard = true - false if the expected result should only returns records with wildcard = false - empty (omitted) if the expected result should returns records with no wildcard filter at all
            limit: Number of results to return
        """
        warnings.warn(
            "list_v3 is deprecated: use list() instead. This is API v3, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/iam/v3/admin/roles")
            .with_bearer_token()
        )
        if after is not None:
            builder = builder.with_query_param("after", after)
        if before is not None:
            builder = builder.with_query_param("before", before)
        if is_wildcard is not None:
            builder = builder.with_query_param("isWildcard", is_wildcard)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelRoleResponseWithManagersAndPagination.from_dict)

    async def create_v3(
        self,
        *,
        body: ModelRoleCreateV3Request | dict[str, Any],
    ) -> Result[AccountcommonRole]:
        """Creates a new role

        Creates a new role with the specified name, permissions, and settings.
        - roleName: alphanumeric, no special characters (required).
        - permissions: permissions to assign to the role.
        - managers: users who manage this role.
        - members: users who are members of this role.
        - adminRole: whether the role is for admin users (default false).
        - isWildcard: whether the role can be assigned to a wildcard (*) namespace (default false).
        - `deletable`: whether the role can be deleted (default true).

        Required permission: ADMIN:ROLE [CREATE]
        """
        warnings.warn(
            "create_v3 is deprecated: use create() instead. This is API v3, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v3/admin/roles")
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AccountcommonRole.from_dict)

    async def get_v3(
        self,
        *,
        role_id: str,
    ) -> Result[ModelRoleResponse]:
        """Retrieves a role by ID

        Returns the specified role details.

        Required permission: ADMIN:ROLE [READ]

        Args:
            role_id: IAM role ID
        """
        warnings.warn(
            "get_v3 is deprecated: use get() instead. This is API v3, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/iam/v3/admin/roles/{roleId}")
            .with_bearer_token()
            .with_path_param("roleId", role_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelRoleResponse.from_dict)

    async def delete_v3(
        self,
        *,
        role_id: str,
    ) -> Result[None]:
        """Deletes a role

        Deletes the specified role.

        Required permission: ADMIN:ROLE [DELETE]

        Args:
            role_id: IAM role ID
        """
        warnings.warn(
            "delete_v3 is deprecated: use delete() instead. This is API v3, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .delete(self._sdk.config.base_url() + "/iam/v3/admin/roles/{roleId}")
            .with_bearer_token()
            .with_path_param("roleId", role_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update_v3(
        self,
        *,
        role_id: str,
        body: ModelRoleUpdateRequest | dict[str, Any],
    ) -> Result[ModelRoleResponse]:
        """Updates a role

        Updates the specified role.
        - roleName: alphanumeric, no special characters (required).
        - isWildcard: whether the role can be assigned to a wildcard (*) namespace (default false).
        - `deletable`: whether the role can be deleted (optional).

        Required permission: ADMIN:ROLE [UPDATE]

        Args:
            role_id: IAM role ID
        """
        warnings.warn(
            "update_v3 is deprecated: use update() instead. This is API v3, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .patch(self._sdk.config.base_url() + "/iam/v3/admin/roles/{roleId}")
            .with_bearer_token()
            .with_path_param("roleId", role_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelRoleResponse.from_dict)

    async def get_admin_status(
        self,
        *,
        role_id: str,
    ) -> Result[ModelRoleAdminStatusResponse]:
        """Retrieves the admin status of a role

        Admin roles has its members listed in the role.

        Required permission: ADMIN:ROLE [READ]

        Args:
            role_id: IAM role ID
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/iam/v3/admin/roles/{roleId}/admin")
            .with_bearer_token()
            .with_path_param("roleId", role_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelRoleAdminStatusResponse.from_dict)

    async def update_admin_status(
        self,
        *,
        role_id: str,
    ) -> Result[None]:
        """Marks a role as an admin role

        Marks a role as an admin role. Admin roles list their members within the role.
        A role becomes an admin role only when it has at least one manager.

        Required permission: ADMIN:ROLE [UPDATE]

        Args:
            role_id: IAM role ID
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v3/admin/roles/{roleId}/admin")
            .with_bearer_token()
            .with_path_param("roleId", role_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def remove_admin_status(
        self,
        *,
        role_id: str,
    ) -> Result[None]:
        """Removes the admin status from a role

        Code: 10413

        Required permission: ADMIN:ROLE [UPDATE]

        Args:
            role_id: IAM role ID
        """
        builder = (
            self._sdk.raw()
            .delete(self._sdk.config.base_url() + "/iam/v3/admin/roles/{roleId}/admin")
            .with_bearer_token()
            .with_path_param("roleId", role_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_managers(
        self,
        *,
        role_id: str,
        after: str | None = None,
        before: str | None = None,
        limit: int | None = None,
    ) -> Result[ModelRoleManagersResponses]:
        """Lists the managers of a role

        Lists users who manage this role. Only the role's manager can assign the role to other users.

        Required permission: ADMIN:ROLE [READ]

        Args:
            role_id: IAM role ID
            after: Cursor for forward pagination
            before: Cursor for backward pagination
            limit: Number of results to return
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/iam/v3/admin/roles/{roleId}/managers")
            .with_bearer_token()
            .with_path_param("roleId", role_id)
        )
        if after is not None:
            builder = builder.with_query_param("after", after)
        if before is not None:
            builder = builder.with_query_param("before", before)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelRoleManagersResponses.from_dict)

    async def list_members(
        self,
        *,
        role_id: str,
        after: str | None = None,
        before: str | None = None,
        limit: int | None = None,
    ) -> Result[ModelRoleMembersResponse]:
        """Lists the members of a role

        Admin roles has its members listed in the role.

        Required permission: ADMIN:ROLE [READ]

        Args:
            role_id: IAM role ID
            after: Cursor for forward pagination
            before: Cursor for backward pagination
            limit: Number of results to return
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/iam/v3/admin/roles/{roleId}/members")
            .with_bearer_token()
            .with_path_param("roleId", role_id)
        )
        if after is not None:
            builder = builder.with_query_param("after", after)
        if before is not None:
            builder = builder.with_query_param("before", before)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelRoleMembersResponse.from_dict)

    async def update_permissions_v3(
        self,
        *,
        role_id: str,
        body: AccountcommonPermissions | dict[str, Any],
    ) -> Result[None]:
        """Replaces a role's permissions

        Replaces the role's permissions with those specified.

        Special characters:
        1. *: all values in the fields, e.g. * in seconds fields indicates every second
        1. /: increments of ranges, e.g. 3-59/15 in the minute field indicate the third minute of the hour and every 15 minutes thereafter
        1. ,: separate items of a list, e.g. MON,WED,FRI in day of week
        1. -: range, e.g. 2010-2018 indicates every year between 2010 and 2018, inclusive
        1. L: last, e.g. When used in the day-of-week field, it allows you to specify constructs such as 'the last Friday' (5L) of a given month. In the day-of-month field, it specifies the last day of the month.
        1. W: business day, e.g. if you were to specify 15W as the value for the day-of-month field, the meaning is: 'the nearest business day to the 15th of the month.'
        1. #: requires a number between one and five. It allows you to specify constructs such as 'the second Friday' of a given month.

        Required permission: ADMIN:ROLE [UPDATE]

        Args:
            role_id: IAM role ID
        """
        warnings.warn(
            "update_permissions_v3 is deprecated: use update_permissions() instead. This is API v3, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url() + "/iam/v3/admin/roles/{roleId}/permissions"
            )
            .with_bearer_token()
            .with_path_param("roleId", role_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def add_permissions_v3(
        self,
        *,
        role_id: str,
        body: AccountcommonPermissions | dict[str, Any],
    ) -> Result[None]:
        """Adds permissions to the role

        Adds the specified permissions to the role.

        Special characters:
        1. *: all values in the fields, e.g. * in seconds fields indicates every second
        1. /: increments of ranges, e.g. 3-59/15 in the minute field indicate the third minute of the hour and every 15 minutes thereafter
        1. ,: separate items of a list, e.g. MON,WED,FRI in day of week
        1. -: range, e.g. 2010-2018 indicates every year between 2010 and 2018, inclusive
        1. L: last, e.g. When used in the day-of-week field, it allows you to specify constructs such as 'the last Friday' (5L) of a given month. In the day-of-month field, it specifies the last day of the month.
        1. W: business day, e.g. if you were to specify 15W as the value for the day-of-month field, the meaning is: 'the nearest business day to the 15th of the month.'
        1. #: requires a number between one and five. It allows you to specify constructs such as 'the second Friday' of a given month.

        Required permission: ADMIN:ROLE [UPDATE]

        Args:
            role_id: IAM role ID
        """
        warnings.warn(
            "add_permissions_v3 is deprecated: use add_permissions() instead. This is API v3, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url() + "/iam/v3/admin/roles/{roleId}/permissions"
            )
            .with_bearer_token()
            .with_path_param("roleId", role_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def remove_permissions_v3(
        self,
        *,
        role_id: str,
        body: list[str],
    ) -> Result[None]:
        """Removes permissions from a role

        Removes the specified permissions from a role.

        Required permission: ADMIN:ROLE [UPDATE]

        Args:
            role_id: IAM role ID
        """
        warnings.warn(
            "remove_permissions_v3 is deprecated: use remove_permissions() instead. This is API v3, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url() + "/iam/v3/admin/roles/{roleId}/permissions"
            )
            .with_bearer_token()
            .with_path_param("roleId", role_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def remove_permission(
        self,
        *,
        action: int,
        resource: str,
        role_id: str,
    ) -> Result[None]:
        """Removes a permission from a role

        Deletes a specific permission from the role.

        Required permission: ADMIN:ROLE [UPDATE]

        Args:
            action: Action, value must be in range 1-15
            resource: Resource Name
            role_id: IAM role ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/iam/v3/admin/roles/{roleId}/permissions/{resource}/{action}"
            )
            .with_bearer_token()
            .with_path_param("action", action)
            .with_path_param("resource", resource)
            .with_path_param("roleId", role_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list(
        self,
        *,
        admin_role: bool | None = None,
        is_wildcard: bool | None = None,
        limit: int | None = None,
        offset: int | None = None,
    ) -> Result[ModelListRoleV4Response]:
        """Lists all roles in the namespace

        Lists admin roles available in the system.

        Required permission: ADMIN:ROLE [READ]

        Args:
            admin_role: - true if the expected result should only returns records with adminRole = true             - false if the expected result should only returns records with adminRole = false             - empty (omitted) if the expected result should returns records with no wildcard filter at all
            is_wildcard: - true if the expected result should only returns records with wildcard = true             - false if the expected result should only returns records with wildcard = false             - empty (omitted) if the expected result should returns records with no wildcard filter at all
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/iam/v4/admin/roles")
            .with_bearer_token()
        )
        if admin_role is not None:
            builder = builder.with_query_param("adminRole", admin_role)
        if is_wildcard is not None:
            builder = builder.with_query_param("isWildcard", is_wildcard)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelListRoleV4Response.from_dict)

    async def create(
        self,
        *,
        body: ModelRoleV4Request | dict[str, Any],
    ) -> Result[ModelRoleV4Response]:
        """Creates a new role

        Creates a role with the specified configuration:
        - `roleName`: role name, alphanumeric, no special characters allowed (required)
        - `adminRole`: whether the role is for admin users (default false)
        - `isWildcard`: whether the role is assignable to a wildcard (*) namespace (default false)
        - `deletable`: whether the role is deletable (default true)

        Required permission: ADMIN:ROLE [CREATE]
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v4/admin/roles")
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelRoleV4Response.from_dict)

    async def get(
        self,
        *,
        role_id: str,
    ) -> Result[ModelRoleV4Response]:
        """Retrieves a role by ID

        Retrieves the specified admin role.

        Required permission: ADMIN:ROLE [READ]

        Args:
            role_id: IAM role ID
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/iam/v4/admin/roles/{roleId}")
            .with_bearer_token()
            .with_path_param("roleId", role_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelRoleV4Response.from_dict)

    async def delete(
        self,
        *,
        role_id: str,
    ) -> Result[None]:
        """Deletes a role

        Removes role ID from user's Roles and NamespaceRoles before deleting the role.

        Required permission: ADMIN:ROLE [DELETE]

        Args:
            role_id: IAM role ID
        """
        builder = (
            self._sdk.raw()
            .delete(self._sdk.config.base_url() + "/iam/v4/admin/roles/{roleId}")
            .with_bearer_token()
            .with_path_param("roleId", role_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update(
        self,
        *,
        role_id: str,
        body: ModelRoleV4Request | dict[str, Any],
    ) -> Result[ModelRoleV4Response]:
        """Updates a role

        Updates a role with the specified configuration:
        - `roleName`: role name, alphanumeric, no special characters allowed (required)
        - `adminRole`: whether the role is for admin users (default false)
        - `isWildcard`: whether the role is assignable to a wildcard (*) namespace (default false)
        - `deletable`: whether the role is deletable (optional)

        Required permission: ADMIN:ROLE [UPDATE]

        Args:
            role_id: IAM role ID
        """
        builder = (
            self._sdk.raw()
            .patch(self._sdk.config.base_url() + "/iam/v4/admin/roles/{roleId}")
            .with_bearer_token()
            .with_path_param("roleId", role_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelRoleV4Response.from_dict)

    async def update_permissions(
        self,
        *,
        role_id: str,
        body: AccountcommonPermissions | dict[str, Any],
    ) -> Result[ModelRoleV4Response]:
        """Replaces all permissions assigned to a role

        Replaces the role's current permissions with the provided list. Permissions can include a schedule using quartz-compatible cron syntax.

        Required permission: ADMIN:ROLE [UPDATE]

        Args:
            role_id: IAM role ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url() + "/iam/v4/admin/roles/{roleId}/permissions"
            )
            .with_bearer_token()
            .with_path_param("roleId", role_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelRoleV4Response.from_dict)

    async def add_permissions(
        self,
        *,
        role_id: str,
        body: AccountcommonPermissions | dict[str, Any],
    ) -> Result[ModelRoleV4Response]:
        """Adds permissions to a role

        Attaches the specified permissions to a role.

        Permissions can include a schedule as a cron string or UTC date range. Both schedule types accept quartz-compatible cron syntax. In a ranged schedule, the first element is the start date and the second is the end date. When a schedule is defined, the action value must be between 1 and 15, inclusive.

        Required permission: ADMIN:ROLE [UPDATE]

        Args:
            role_id: IAM role ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url() + "/iam/v4/admin/roles/{roleId}/permissions"
            )
            .with_bearer_token()
            .with_path_param("roleId", role_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelRoleV4Response.from_dict)

    async def remove_permissions(
        self,
        *,
        role_id: str,
        body: list[str],
    ) -> Result[None]:
        """Removes permissions from a role

        Removes the specified permissions from the role.

        Required permission: ADMIN:ROLE [UPDATE]

        Args:
            role_id: IAM role ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url() + "/iam/v4/admin/roles/{roleId}/permissions"
            )
            .with_bearer_token()
            .with_path_param("roleId", role_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_assigned_users(
        self,
        *,
        role_id: str,
        after: str | None = None,
        before: str | None = None,
        limit: int | None = None,
    ) -> Result[ModelListAssignedUsersV4Response]:
        """Lists users assigned to a role

        Query all users that has the specified role.

        Required permission: ADMIN:ROLE [READ]

        Args:
            role_id: IAM role ID
            after: Cursor for forward pagination
            before: Cursor for backward pagination
            limit: Number of results to return
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/iam/v4/admin/roles/{roleId}/users")
            .with_bearer_token()
            .with_path_param("roleId", role_id)
        )
        if after is not None:
            builder = builder.with_query_param("after", after)
        if before is not None:
            builder = builder.with_query_param("before", before)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelListAssignedUsersV4Response.from_dict)

    async def assign_user(
        self,
        *,
        role_id: str,
        body: ModelAssignUserV4Request | dict[str, Any],
    ) -> Result[ModelAssignedUserV4Response]:
        """Assigns a user to a role

        Assigns a user to the role.

        - **userId** (required): the user's ID
        - **namespace** (required): the user's namespace
        - **assignedNamespaces** (required): namespaces to assign to the user for this role

        Required permission: ADMIN:ROLE [UPDATE]

        Args:
            role_id: IAM role ID
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v4/admin/roles/{roleId}/users")
            .with_bearer_token()
            .with_path_param("roleId", role_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelAssignedUserV4Response.from_dict)

    async def revoke_users(
        self,
        *,
        role_id: str,
        body: ModelRevokeUserV4Request | dict[str, Any],
    ) -> Result[None]:
        """Revokes a user from a role

        Current implementation will revoke user from role in all assigned namespaces.

        Parameters:
        - userId: string  (required)
        - namespace: string (user's namespace)  (required)

        Required permission: ADMIN:ROLE [UPDATE]

        Args:
            role_id: IAM role ID
        """
        builder = (
            self._sdk.raw()
            .delete(self._sdk.config.base_url() + "/iam/v4/admin/roles/{roleId}/users")
            .with_bearer_token()
            .with_path_param("roleId", role_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
