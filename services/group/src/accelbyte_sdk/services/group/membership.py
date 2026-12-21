# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsGetGroupMemberListResponse,
    ModelsGetUserGroupInformationResponse,
    ModelsKickGroupMemberResponse,
    ModelsLeaveGroupResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class MembershipResource:
    """Public membership endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        group_id: str,
        limit: int | None = None,
        offset: int | None = None,
        order: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetGroupMemberListResponse]:
        """Lists members of a group

        Lists all members of a group. Supports pagination via the limit, offset, and order query parameters.

        Required client scope: social

        Args:
            group_id: Unique identifier for the group.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            order: Sort group members list by User ID with ascending as default order. Set it 'desc' for descending order
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/group/v1/public/namespaces/{namespace}/groups/{groupId}/members"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if order is not None:
            builder = builder.with_query_param("order", order)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetGroupMemberListResponse.from_dict)

    async def leave_v1(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ModelsLeaveGroupResponse]:
        """Leaves the current group

        Leaves a group. Group admins cannot leave their group. Returns 404 if the user does not belong to any group.

        Required client scope: social

        Args:
            namespace: Game namespace
        """
        warnings.warn(
            "leave_v1 is deprecated: use leave() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/group/v1/public/namespaces/{namespace}/leave"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsLeaveGroupResponse.from_dict)

    async def get_v1(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsGetUserGroupInformationResponse]:
        """Retrieves group membership information for a user

        Returns 404 if the user does not belong to any group.

        Group member statuses:

        *   JOIN — user has a pending join request
        *   INVITE — user has a pending invitation
        *   JOINED — user is an active member

        Required client scope: social

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        warnings.warn(
            "get_v1 is deprecated: use get() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/group/v1/public/namespaces/{namespace}/users/{userId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetUserGroupInformationResponse.from_dict)

    async def kick_v1(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsKickGroupMemberResponse]:
        """Kicks a member from a group

        Removes a member from a group. Requires the GROUP:KICK [CREATE] member role permission.

        Required client scope: social

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        warnings.warn(
            "kick_v1 is deprecated: use kick() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/group/v1/public/namespaces/{namespace}/users/{userId}/kick"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsKickGroupMemberResponse.from_dict)

    async def leave(
        self,
        *,
        group_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsLeaveGroupResponse]:
        """Leaves the current group

        Leaves a group. Group admins cannot leave their group. Returns 404 if the user does not belong to any group.

        Required client scope: social

        Args:
            group_id: Unique identifier for the group to leave.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/group/v2/public/namespaces/{namespace}/groups/{groupId}/leave"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsLeaveGroupResponse.from_dict)

    async def list_my_joined(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetGroupMemberListResponse]:
        """Lists groups the current user has joined

        Returns a warning status if the user does not belong to any group. Supports pagination via the limit and offset query parameters.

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
                + "/group/v2/public/namespaces/{namespace}/users/me/groups"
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
        return parse(response.ok, ModelsGetGroupMemberListResponse.from_dict)

    async def kick(
        self,
        *,
        group_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsKickGroupMemberResponse]:
        """Kicks a member from the group

        Removes the specified member from the group. Verifies the member's group membership and the caller's role permission before processing.

        Required client scope: social

        Args:
            group_id: Unique identifier for the group.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/group/v2/public/namespaces/{namespace}/users/{userId}/groups/{groupId}/kick"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsKickGroupMemberResponse.from_dict)

    async def get(
        self,
        *,
        group_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsGetUserGroupInformationResponse]:
        """Retrieves the membership status of a user in a group

        Retrieves the current membership status for the specified user in the group. Verifies the member's group membership and the caller's role permission before returning the result.

        Required client scope: social

        Args:
            group_id: Unique identifier for the group.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/group/v2/public/namespaces/{namespace}/users/{userId}/groups/{groupId}/status"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetUserGroupInformationResponse.from_dict)


class AdminMembershipResource:
    """Admin membership endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        group_id: str,
        limit: int | None = None,
        offset: int | None = None,
        order: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetGroupMemberListResponse]:
        """Lists members of a group

        Lists all members of a group. Supports pagination via the limit, offset, and order query parameters.

        Required permission: ADMIN:NAMESPACE:{namespace}:GROUP:MEMBER [READ]
        Required client scope: social

        Args:
            group_id: Unique identifier for the group.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            order: Sort group members list by User ID with ascending as default order. Set it 'desc' for descending order
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/group/v1/admin/namespaces/{namespace}/groups/{groupId}/members"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if order is not None:
            builder = builder.with_query_param("order", order)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetGroupMemberListResponse.from_dict)

    async def list_joined(
        self,
        *,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetGroupMemberListResponse]:
        """Lists groups a user has joined

        Lists groups that a user has joined. Returns a warning status if the user does not belong to any group. Supports pagination via the limit and offset query parameters.

        Required client scope: social

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/group/v2/admin/namespaces/{namespace}/users/{userId}/groups"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetGroupMemberListResponse.from_dict)

    async def get(
        self,
        *,
        group_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsGetUserGroupInformationResponse]:
        """Retrieves a user's group membership status

        Retrieves the group membership status of a user for a specific group.

        Required client scope: social

        Args:
            group_id: Unique identifier for the group.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/group/v2/admin/namespaces/{namespace}/users/{userId}/groups/{groupId}/status"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetUserGroupInformationResponse.from_dict)
