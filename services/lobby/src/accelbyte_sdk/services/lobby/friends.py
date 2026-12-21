# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelBulkFriendsRequest,
    ModelBulkFriendsResponse,
    ModelFriendshipConnectionResponse,
    ModelGetFriendsResponse,
    ModelGetUserFriendsResponse,
    ModelGetUserIncomingFriendsResponse,
    ModelGetUserOutgoingFriendsResponse,
    ModelListBulkUserPlatformsResponse,
    ModelLoadIncomingFriendsWithTimeResponse,
    ModelLoadOutgoingFriendsWithTimeResponse,
    ModelNativeFriendRequest,
    ModelNativeFriendSyncResponse,
    ModelUserAcceptFriendRequest,
    ModelUserCancelFriendRequest,
    ModelUserGetFriendshipStatusResponse,
    ModelUserRejectFriendRequest,
    ModelUserRequestFriendRequest,
    ModelUserUnfriendRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class FriendsResource:
    """Public friends endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelGetUserFriendsResponse]:
        """Lists friends in the current user's namespace

        Lists friends in the current user's namespace. Supports offset/limit pagination via the `limit` and `offset` query parameters.

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/friends/namespaces/{namespace}/me")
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
        return parse(response.ok, ModelGetUserFriendsResponse.from_dict)

    async def list_my_incoming_requests(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelGetUserIncomingFriendsResponse]:
        """Lists incoming friend requests for the current user

        Lists pending incoming friend requests for the current user in the namespace. Supports offset/limit pagination via the `limit` and `offset` query parameters.

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/friends/namespaces/{namespace}/me/incoming"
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
        return parse(response.ok, ModelGetUserIncomingFriendsResponse.from_dict)

    async def list_my_incoming_requests_with_time(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelLoadIncomingFriendsWithTimeResponse]:
        """Lists incoming friend requests with timestamp data for the current user

        Lists pending incoming friend requests for the current user, including the timestamp when the sender submitted each request. Supports offset/limit pagination via the `limit` and `offset` query parameters.

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/friends/namespaces/{namespace}/me/incoming-time"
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
        return parse(response.ok, ModelLoadIncomingFriendsWithTimeResponse.from_dict)

    async def list_my_outgoing_requests(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelGetUserOutgoingFriendsResponse]:
        """Lists outgoing friend requests sent by the current user

        Lists pending outgoing friend requests sent by the current user. Supports offset/limit pagination via the `limit` and `offset` query parameters.

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/friends/namespaces/{namespace}/me/outgoing"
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
        return parse(response.ok, ModelGetUserOutgoingFriendsResponse.from_dict)

    async def list_my_outgoing_requests_with_time(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelLoadOutgoingFriendsWithTimeResponse]:
        """Lists outgoing friend requests with timestamp data for the current user

        Lists pending outgoing friend requests the current user sent, including the timestamp when each request was submitted. Supports offset/limit pagination via the `limit` and `offset` query parameters.

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/friends/namespaces/{namespace}/me/outgoing-time"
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
        return parse(response.ok, ModelLoadOutgoingFriendsWithTimeResponse.from_dict)

    async def list_my_platform(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelListBulkUserPlatformsResponse]:
        """Lists friends with linked platform account data for the current user

        Lists the current user's friends along with their linked third-party platform accounts. Supports offset/limit pagination via the `limit` and `offset` query parameters.

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/friends/namespaces/{namespace}/me/platforms"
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
        return parse(response.ok, ModelListBulkUserPlatformsResponse.from_dict)

    async def send_my_request(
        self,
        *,
        body: ModelUserRequestFriendRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Sends a friend request to another user

        Sends a friend request to the specified user. Provide either `friendID` or `friendPublicID`; if both are present, `friendID` takes precedence. The request remains pending until accepted or rejected. Optionally include metadata, which is delivered in the friend request notification.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/friends/namespaces/{namespace}/me/request"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def accept_request(
        self,
        *,
        body: ModelUserAcceptFriendRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Accepts a pending incoming friend request

        Accepts a pending incoming friend request from another user.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/friends/namespaces/{namespace}/me/request/accept"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def cancel_request(
        self,
        *,
        body: ModelUserCancelFriendRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Cancels an outgoing friend request

        Cancels a previously sent outgoing friend request.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/friends/namespaces/{namespace}/me/request/cancel"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def reject_my_request(
        self,
        *,
        body: ModelUserRejectFriendRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Rejects an incoming friend request

        Rejects a pending incoming friend request from another user.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/friends/namespaces/{namespace}/me/request/reject"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_status(
        self,
        *,
        friend_id: str,
        namespace: str | None = None,
    ) -> Result[ModelUserGetFriendshipStatusResponse]:
        """Retrieves the friendship status with a specified user

        Returns the friendship status between the current user and the specified user.

        Status codes:
        - `0` — not friends
        - `1` — outgoing request sent
        - `2` — incoming request received
        - `3` — friends

        Args:
            friend_id: AccelByte user ID of the friend whose relationship status to retrieve.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/friends/namespaces/{namespace}/me/status/{friendId}"
            )
            .with_bearer_token()
            .with_path_param("friendId", friend_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserGetFriendshipStatusResponse.from_dict)

    async def unfriend_my(
        self,
        *,
        body: ModelUserUnfriendRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Removes a user from the current user's friend list

        Removes the specified user from the current user's friend list.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/friends/namespaces/{namespace}/me/unfriend"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def bulk_add(
        self,
        *,
        user_id: str,
        body: ModelBulkFriendsRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Adds users as friends in bulk without requiring confirmation

        Adds one or more users as friends in bulk without requiring confirmation from the target users.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:FRIENDS [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/friends/namespaces/{namespace}/users/{userId}/add/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def bulk_remove(
        self,
        *,
        user_id: str,
        body: ModelBulkFriendsRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelBulkFriendsResponse]:
        """Deletes friends and removes related friend requests in bulk

        Removes one or more users from the friend list and deletes any related pending friend requests in bulk.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:FRIENDS [DELETE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/friends/namespaces/{namespace}/users/{userId}/delete/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelBulkFriendsResponse.from_dict)

    async def sync_my(
        self,
        *,
        body: list[ModelNativeFriendRequest] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[list[ModelNativeFriendSyncResponse]]:
        """Syncs the current user's friend list with linked native first-party platform accounts

        Syncs the current user's friend list with their linked native first-party platform accounts. Supported platforms: steam (uses a binary platform ticket), ps4, ps5, and pspc (use an authorization code from Sony OAuth).

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url() + "/friends/sync/namespaces/{namespace}/me"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ModelNativeFriendSyncResponse.from_dict(x) for x in d],
        )


class AdminFriendsResource:
    """Admin friends endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        user_id: str,
        friend_id: str | None = None,
        friend_ids: list[str] | None = None,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelGetFriendsResponse]:
        """Lists friends for a specified user

        Lists friends for the specified user in the namespace. Supports offset/limit pagination via the `limit` and `offset` query parameters.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:FRIENDS [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            friend_id: Friend userId
            friend_ids: Friend userIds
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/lobby/v1/admin/friend/namespaces/{namespace}/users/{userId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if friend_id is not None:
            builder = builder.with_query_param("friendId", friend_id)
        if friend_ids is not None:
            builder = builder.with_query_param("friendIds", friend_ids)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelGetFriendsResponse.from_dict)

    async def list_incoming_requests(
        self,
        *,
        user_id: str,
        friend_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelLoadIncomingFriendsWithTimeResponse]:
        """Lists incoming friend requests for a specified user

        Lists pending incoming friend requests for the specified user. Supports offset/limit pagination via the `limit` and `offset` query parameters.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:FRIENDS [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            friend_id: Friend userId
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/lobby/v1/admin/friend/namespaces/{namespace}/users/{userId}/incoming"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if friend_id is not None:
            builder = builder.with_query_param("friendId", friend_id)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelLoadIncomingFriendsWithTimeResponse.from_dict)

    async def list_friends_of_friends(
        self,
        *,
        user_id: str,
        friend_id: str | None = None,
        limit: int | None = None,
        nopaging: bool | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelFriendshipConnectionResponse]:
        """Lists friends and friends of friends for a specified user

        Lists the friends and friends-of-friends for the specified user in the namespace. Supports offset/limit pagination. The `subjectId` in the response may differ from the requested `userId` when the user is not a direct friend.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:FRIENDS [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            friend_id: Friend userId to check if the user is friend of friend
            limit: Number of results to return
            nopaging: No paging for faster performance, next will always empty regardless of the data
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/lobby/v1/admin/friend/namespaces/{namespace}/users/{userId}/of-friends"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if friend_id is not None:
            builder = builder.with_query_param("friendId", friend_id)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if nopaging is not None:
            builder = builder.with_query_param("nopaging", nopaging)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelFriendshipConnectionResponse.from_dict)

    async def list_outgoing_requests(
        self,
        *,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelLoadOutgoingFriendsWithTimeResponse]:
        """Lists outgoing friend requests for a specified user

        Lists pending outgoing friend requests for the specified user. Supports offset/limit pagination via the `limit` and `offset` query parameters.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:FRIENDS [READ]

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
                + "/lobby/v1/admin/friend/namespaces/{namespace}/users/{userId}/outgoing"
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
        return parse(response.ok, ModelLoadOutgoingFriendsWithTimeResponse.from_dict)
