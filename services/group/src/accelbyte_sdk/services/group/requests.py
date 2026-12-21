# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsCancelInvitationGroupResponse,
    ModelsGetMemberRequestsListResponse,
    ModelsJoinGroupResponse,
    ModelsMemberRequestGroupResponse,
    ModelsUserInvitationResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class RequestsResource:
    """Public requests endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def accept_invitation_v1(
        self,
        *,
        group_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsMemberRequestGroupResponse]:
        """Accepts a group invitation

        Returns an error if the user has no pending invitation to the group or has already joined another group. Accepting the invitation removes all other pending invitations and join requests for the user. Existing members receive a notification when the new member joins.

        Required client scope: social

        Args:
            group_id: Unique identifier for the group whose invitation to accept.
            namespace: Game namespace
        """
        warnings.warn(
            "accept_invitation_v1 is deprecated: use accept_invitation() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/group/v1/public/namespaces/{namespace}/groups/{groupId}/invite/accept"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsMemberRequestGroupResponse.from_dict)

    async def reject_invitation_v1(
        self,
        *,
        group_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsMemberRequestGroupResponse]:
        """Rejects a group invitation

        Returns an error if the user has no pending invitation to the specified group.

        Required client scope: social

        Args:
            group_id: Unique identifier for the group whose invitation to reject.
            namespace: Game namespace
        """
        warnings.warn(
            "reject_invitation_v1 is deprecated: use reject_invitation() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/group/v1/public/namespaces/{namespace}/groups/{groupId}/invite/reject"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsMemberRequestGroupResponse.from_dict)

    async def join_v1(
        self,
        *,
        group_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsJoinGroupResponse]:
        """Joins a group or submits a join request

        Joins a group. The behavior depends on the group type:

        *   OPEN — the user becomes a member immediately
        *   PUBLIC — creates a join request that requires approval from a privileged member
        *   PRIVATE — does not allow joining

        Returns a status of JOINED or REQUESTED.

        Required client scope: social

        Args:
            group_id: Unique identifier for the group to join.
            namespace: Game namespace
        """
        warnings.warn(
            "join_v1 is deprecated: use join() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/group/v1/public/namespaces/{namespace}/groups/{groupId}/join"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsJoinGroupResponse.from_dict)

    async def cancel_invitation_v1(
        self,
        *,
        group_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsMemberRequestGroupResponse]:
        """Cancels a join request

        Cancels a pending request to join a group.

        Required client scope: social

        Args:
            group_id: Unique identifier for the group to cancel the join request for.
            namespace: Game namespace
        """
        warnings.warn(
            "cancel_invitation_v1 is deprecated: use cancel_invitation() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/group/v1/public/namespaces/{namespace}/groups/{groupId}/join/cancel"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsMemberRequestGroupResponse.from_dict)

    async def list_joins_v1(
        self,
        *,
        group_id: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetMemberRequestsListResponse]:
        """Lists join requests for a group

        Lists pending join requests for a group. Requires the GROUP:JOIN [READ] member role permission. The requesting user must also be a member of the group. Supports pagination via the limit and offset query parameters.

        Required client scope: social

        Args:
            group_id: Unique identifier for the group.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        warnings.warn(
            "list_joins_v1 is deprecated: use list_joins() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/group/v1/public/namespaces/{namespace}/groups/{groupId}/join/request"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetMemberRequestsListResponse.from_dict)

    async def list_invitation(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetMemberRequestsListResponse]:
        """Lists group invitations for the current user

        Lists pending group invitations for the current user. Supports pagination via the limit and offset query parameters.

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
                + "/group/v1/public/namespaces/{namespace}/users/me/invite/request"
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
        return parse(response.ok, ModelsGetMemberRequestsListResponse.from_dict)

    async def invite_v1(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsUserInvitationResponse]:
        """Invites a user to a group

        Requires the GROUP:INVITE [CREATE] member role permission. Returns an error if the user already has a pending join request. The invited user receives a lobby notification. Invited users with action 1 on GROUP:INVITE can also invite others.

        Required client scope: social

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        warnings.warn(
            "invite_v1 is deprecated: use invite() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/group/v1/public/namespaces/{namespace}/users/{userId}/invite"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUserInvitationResponse.from_dict)

    async def accept_join_v1(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsMemberRequestGroupResponse]:
        """Accepts a join request from a user

        Requires the GROUP:JOIN [CREATE] member role permission. Returns an error if the user has not requested to join the group or has already joined another group.

        Required client scope: social

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        warnings.warn(
            "accept_join_v1 is deprecated: use accept_join() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/group/v1/public/namespaces/{namespace}/users/{userId}/join/accept"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsMemberRequestGroupResponse.from_dict)

    async def reject_join_v1(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsMemberRequestGroupResponse]:
        """Rejects a join request from a user

        Requires the GROUP:JOIN [CREATE] member role permission. Returns an error if the user has not requested to join the group or has already joined another group.

        Required client scope: social

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        warnings.warn(
            "reject_join_v1 is deprecated: use reject_join() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/group/v1/public/namespaces/{namespace}/users/{userId}/join/reject"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsMemberRequestGroupResponse.from_dict)

    async def accept_invitation(
        self,
        *,
        group_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsMemberRequestGroupResponse]:
        """Accepts a group invitation

        Returns an error if the user has no pending invitation for the group or has already joined another group. Accepting the invitation removes all other pending invitations and join requests for the user. Existing members receive a notification when the new member joins.

        Required client scope: social

        Args:
            group_id: Unique identifier for the group whose invitation to accept.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/group/v2/public/namespaces/{namespace}/groups/{groupId}/invite/accept"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsMemberRequestGroupResponse.from_dict)

    async def reject_invitation(
        self,
        *,
        group_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsMemberRequestGroupResponse]:
        """Rejects a group invitation

        Returns an error if the user has no pending invitation for the specified group.

        Required client scope: social

        Args:
            group_id: Unique identifier for the group whose invitation to reject.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/group/v2/public/namespaces/{namespace}/groups/{groupId}/invite/reject"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsMemberRequestGroupResponse.from_dict)

    async def list_invitations(
        self,
        *,
        group_id: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetMemberRequestsListResponse]:
        """Lists invite requests for a group

        Lists pending invite requests for a group. Requires the GROUP:JOIN [READ] member role permission. The requesting user must also be a member of the group. Supports pagination via the limit and offset query parameters.

        Required client scope: social

        Args:
            group_id: Unique identifier for the group.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/group/v2/public/namespaces/{namespace}/groups/{groupId}/invite/request"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetMemberRequestsListResponse.from_dict)

    async def join(
        self,
        *,
        group_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsJoinGroupResponse]:
        """Joins a group or submits a join request

        Joins a group. The behavior depends on the group type:

        *   OPEN — the user becomes a member immediately
        *   PUBLIC — creates a join request that requires approval from a privileged member
        *   PRIVATE — the group does not allow joining

        Returns a status of JOINED or REQUESTED.

        Required client scope: social

        Args:
            group_id: Unique identifier for the group to join.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/group/v2/public/namespaces/{namespace}/groups/{groupId}/join"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsJoinGroupResponse.from_dict)

    async def list_joins(
        self,
        *,
        group_id: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetMemberRequestsListResponse]:
        """Lists join requests for a group

        Lists pending join requests for a group. Requires the GROUP:JOIN [READ] member role permission. The requesting user must also be a member of the group. Supports pagination via the limit and offset query parameters.

        Required client scope: social

        Args:
            group_id: Unique identifier for the group.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/group/v2/public/namespaces/{namespace}/groups/{groupId}/join/request"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetMemberRequestsListResponse.from_dict)

    async def list_my_join_requests(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetMemberRequestsListResponse]:
        """Lists the current user's join requests

        Lists pending join requests from the current user. Supports pagination via the limit and offset query parameters.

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
                + "/group/v2/public/namespaces/{namespace}/users/me/join/request"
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
        return parse(response.ok, ModelsGetMemberRequestsListResponse.from_dict)

    async def invite(
        self,
        *,
        group_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsUserInvitationResponse]:
        """Invites a user to a group

        Requires the GROUP:INVITE [CREATE] member role permission. Returns an error if the user already has a pending join request. The invited user receives a lobby notification.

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
                + "/group/v2/public/namespaces/{namespace}/users/{userId}/groups/{groupId}/invite"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUserInvitationResponse.from_dict)

    async def cancel_invitation(
        self,
        *,
        group_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsCancelInvitationGroupResponse]:
        """Cancels an invitation to a group member

        Cancels an invitation sent to a user. Requires the GROUP:INVITE [DELETE] member role permission.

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
                + "/group/v2/public/namespaces/{namespace}/users/{userId}/groups/{groupId}/invite/cancel"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCancelInvitationGroupResponse.from_dict)

    async def accept_join(
        self,
        *,
        group_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsMemberRequestGroupResponse]:
        """Accepts a join request from a user

        Requires the GROUP:JOIN [CREATE] member role permission. Returns an error if the user has not requested to join the group or has already joined another group.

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
                + "/group/v2/public/namespaces/{namespace}/users/{userId}/groups/{groupId}/join/accept"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsMemberRequestGroupResponse.from_dict)

    async def reject_join(
        self,
        *,
        group_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsMemberRequestGroupResponse]:
        """Rejects a join request from a user

        Returns an error if the requesting user has not asked to join the group or has already joined another group.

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
                + "/group/v2/public/namespaces/{namespace}/users/{userId}/groups/{groupId}/join/reject"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsMemberRequestGroupResponse.from_dict)
