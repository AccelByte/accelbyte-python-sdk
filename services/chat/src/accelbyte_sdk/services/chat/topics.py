# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    APIAddMemberParams,
    APICreateNamespaceTopicParams,
    APICreateTopicParams,
    APICreateTopicResponse,
    APIMutedTopicResponse,
    APIMuteUserRequest,
    APISendChatParams,
    APIUnmuteUserRequest,
    APIUpdateTopicParams,
    MessageActionAddUserToTopicResult,
    MessageActionDeleteTopicResult,
    ModelsBanTopicMemberParam,
    ModelsBanTopicMemberResult,
    ModelsChannelTopicResponse,
    ModelsChannelTopicSummaryResponse,
    ModelsChannelTopicWithPaginationResponse,
    ModelsChatMessageResponse,
    ModelsChatMessageWithPaginationResponse,
    ModelsMessageRequest,
    ModelsMessageResultWithAttributes,
    ModelsPublicBanTopicMembersRequest,
    ModelsPublicBanTopicMembersResponse,
    ModelsPublicUnbanTopicMembersRequest,
    ModelsPublicUnbanTopicMembersResponse,
    ModelsTopicInfo,
    ModelsTopicLogWithPaginationResponse,
    ModelsTopicMemberWithPaginationResponse,
    ModelsTopicResponse,
    ModelsUnbanTopicMemberParam,
    ModelsUnbanTopicMemberResult,
    ModelsUsersTopic,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class TopicsResource:
    """Public topics endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_muted(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[list[APIMutedTopicResponse]]:
        """Retrieves topics where the current user is muted

        Get chat muted topics in a namespace.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/chat/public/namespaces/{namespace}/muted"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [APIMutedTopicResponse.from_dict(x) for x in d]
        )

    async def list(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        topic_type: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[ModelsChatMessageResponse]]:
        """Lists chat topics in a namespace

        Lists chat topics in a namespace. Supports offset/limit pagination.

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            topic_type: PERSONAL or GROUP
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/chat/public/namespaces/{namespace}/topic"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if topic_type is not None:
            builder = builder.with_query_param("topicType", topic_type)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [ModelsChatMessageResponse.from_dict(x) for x in d]
        )

    async def ban_members(
        self,
        *,
        topic: str,
        body: ModelsPublicBanTopicMembersRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsPublicBanTopicMembersResponse]:
        """Bans members from a group topic

        Ban topic members in a group topic.

        Args:
            namespace: Game namespace
            topic: Unique identifier of the topic.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/chat/public/namespaces/{namespace}/topic/{topic}/ban-members"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("topic", topic)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPublicBanTopicMembersResponse.from_dict)

    async def get_history(
        self,
        *,
        topic: str,
        limit: int | None = None,
        order: str | None = None,
        start_created_at: int | None = None,
        namespace: str | None = None,
    ) -> Result[list[ModelsChatMessageResponse]]:
        """Retrieves chat message history for a topic

        Get chat history in a namespace.

        Args:
            namespace: Game namespace
            topic: Topic ID that receives the chat
            limit: Number of results to return
            order: Sort order for results. Valid values: createdAt:asc, createdAt:desc.
            start_created_at: Filters results to messages created at or after this Unix timestamp (milliseconds).
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/chat/public/namespaces/{namespace}/topic/{topic}/chats"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("topic", topic)
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if order is not None:
            builder = builder.with_query_param("order", order)
        if start_created_at is not None:
            builder = builder.with_query_param("startCreatedAt", start_created_at)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [ModelsChatMessageResponse.from_dict(x) for x in d]
        )

    async def delete(
        self,
        *,
        chat_id: str,
        topic: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a chat message

        Delete chat.

        Args:
            chat_id: Chat ID od the chat
            namespace: Game namespace
            topic: Topic ID of the chat
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/chat/public/namespaces/{namespace}/topic/{topic}/chats/{chatId}"
            )
            .with_bearer_token()
            .with_path_param("chatId", chat_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("topic", topic)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def mute_member(
        self,
        *,
        topic: str,
        body: APIMuteUserRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Mutes a topic member for the given duration

        Mute user.

        Args:
            namespace: Game namespace
            topic: Unique identifier of the topic.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/chat/public/namespaces/{namespace}/topic/{topic}/mute"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("topic", topic)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def unban_members(
        self,
        *,
        topic: str,
        body: ModelsPublicUnbanTopicMembersRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsPublicUnbanTopicMembersResponse]:
        """Unbans members from a group topic

        Unban topic members in a group topic.

        Args:
            namespace: Game namespace
            topic: Unique identifier of the topic.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/chat/public/namespaces/{namespace}/topic/{topic}/unban-members"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("topic", topic)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPublicUnbanTopicMembersResponse.from_dict)

    async def unmute_member(
        self,
        *,
        topic: str,
        body: APIUnmuteUserRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Removes the mute from a topic member

        Unmute user.

        Args:
            namespace: Game namespace
            topic: Unique identifier of the topic.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/chat/public/namespaces/{namespace}/topic/{topic}/unmute"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("topic", topic)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)


class AdminTopicsResource:
    """Admin topics endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def filter_message(
        self,
        *,
        body: ModelsMessageRequest | dict[str, Any],
        detail: bool | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsMessageResultWithAttributes]:
        """Returns a filtered chat message with profanity analysis

        For testing purpose, doesn't send any message to the topic. Always do filter regardless of enableProfanityFilter configuration.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:TOPIC [READ]

        Args:
            namespace: Game namespace
            detail: Includes filter driver details in the response when set to true.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/chat/admin/namespaces/{namespace}/chat/filter"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        if detail is not None:
            builder = builder.with_query_param("detail", detail)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsMessageResultWithAttributes.from_dict)

    async def get_history(
        self,
        *,
        chat_id: list[str] | None = None,
        end_created_at: int | None = None,
        keyword: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        order: str | None = None,
        sender_user_id: str | None = None,
        shard_id: str | None = None,
        start_created_at: int | None = None,
        topic: list[str] | None = None,
        unfiltered: bool | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsChatMessageWithPaginationResponse]:
        """Retrieves chat message history across all topics in a namespace

        Retrieves the message history across all topics in a namespace. Supports offset/limit pagination; use the `next` and `previous` cursor fields in the response to navigate pages.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:TOPIC [READ]

        Args:
            namespace: Game namespace
            chat_id: Filters results to messages with the specified chat IDs.
            end_created_at: End date
            keyword: Keyword containing in message
            limit: Number of results to return
            offset: Number of results to skip for pagination
            order: Sort order for results. Valid values: createdAt:asc, createdAt:desc.
            sender_user_id: Filters results to messages sent by this user.
            shard_id: Filters results to messages from the specified shard.
            start_created_at: Start date
            topic: Topic ID that receives the chat
            unfiltered: Unfiltered chat messages
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url() + "/chat/admin/namespaces/{namespace}/chats"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if chat_id is not None:
            for item in chat_id:
                builder = builder.with_query_param("chatId", item)
        if end_created_at is not None:
            builder = builder.with_query_param("endCreatedAt", end_created_at)
        if keyword is not None:
            builder = builder.with_query_param("keyword", keyword)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if order is not None:
            builder = builder.with_query_param("order", order)
        if sender_user_id is not None:
            builder = builder.with_query_param("senderUserId", sender_user_id)
        if shard_id is not None:
            builder = builder.with_query_param("shardId", shard_id)
        if start_created_at is not None:
            builder = builder.with_query_param("startCreatedAt", start_created_at)
        if topic is not None:
            for item in topic:
                builder = builder.with_query_param("topic", item)
        if unfiltered is not None:
            builder = builder.with_query_param("unfiltered", unfiltered)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsChatMessageWithPaginationResponse.from_dict)

    async def create_namespace(
        self,
        *,
        body: APICreateNamespaceTopicParams | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[APICreateTopicResponse]:
        """Creates a namespace group topic

        Create new namespace group topic in a namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:TOPIC [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/chat/admin/namespaces/{namespace}/namespace-topic"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APICreateTopicResponse.from_dict)

    async def get(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        topic_type: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[ModelsTopicResponse]]:
        """Lists chat topics in a namespace

        Lists chat topics in a namespace. Supports offset/limit pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:TOPIC [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            topic_type: PERSONAL or GROUP
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url() + "/chat/admin/namespaces/{namespace}/topic"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if topic_type is not None:
            builder = builder.with_query_param("topicType", topic_type)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [ModelsTopicResponse.from_dict(x) for x in d]
        )

    async def create(
        self,
        *,
        body: APICreateTopicParams | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[APICreateTopicResponse]:
        """Creates a group chat topic

        Create new group topic in a namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:TOPIC [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url() + "/chat/admin/namespaces/{namespace}/topic"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APICreateTopicResponse.from_dict)

    async def list_channels(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        topic_name: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsChannelTopicWithPaginationResponse]:
        """Lists channel chat topics in a namespace

        Lists channel-type chat topics in a namespace. Supports offset/limit pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:TOPIC [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            topic_name: Filters results to topics whose name contains this string.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/chat/admin/namespaces/{namespace}/topic/channel"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if topic_name is not None:
            builder = builder.with_query_param("topicName", topic_name)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsChannelTopicWithPaginationResponse.from_dict)

    async def get_channel_summary(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ModelsChannelTopicSummaryResponse]:
        """Retrieves a summary of channel topics in a namespace

        Returns aggregated statistics and metadata for channel topics in the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:TOPIC [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/chat/admin/namespaces/{namespace}/topic/channel/summary"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsChannelTopicSummaryResponse.from_dict)

    async def search_log(
        self,
        *,
        end_created_at: int | None = None,
        limit: int | None = None,
        offset: int | None = None,
        sender_user_id: str | None = None,
        start_created_at: int | None = None,
        topic_id: str | None = None,
        topic_ids: list[str] | None = None,
        user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsTopicLogWithPaginationResponse]:
        """Queries the topic activity log for a namespace

        Queries the topic activity log for a namespace. Supports offset/limit pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:TOPIC [READ]

        Args:
            namespace: Game namespace
            end_created_at: End date
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sender_user_id: User ID of the message sender to filter results by.
            start_created_at: Start date
            topic_id: Filters results to the specified topic.
            topic_ids: Filters results to the specified topics.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/chat/admin/namespaces/{namespace}/topic/log"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if end_created_at is not None:
            builder = builder.with_query_param("endCreatedAt", end_created_at)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sender_user_id is not None:
            builder = builder.with_query_param("senderUserId", sender_user_id)
        if start_created_at is not None:
            builder = builder.with_query_param("startCreatedAt", start_created_at)
        if topic_id is not None:
            builder = builder.with_query_param("topicId", topic_id)
        if topic_ids is not None:
            for item in topic_ids:
                builder = builder.with_query_param("topicIds", item)
        if user_id is not None:
            builder = builder.with_query_param("userId", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsTopicLogWithPaginationResponse.from_dict)

    async def update(
        self,
        *,
        topic: str,
        body: APIUpdateTopicParams | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[APICreateTopicResponse]:
        """Updates group topic information

        Update group topic in a namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:TOPIC [UPDATE]

        Args:
            namespace: Game namespace
            topic: Topic ID that receives the chat
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/chat/admin/namespaces/{namespace}/topic/{topic}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("topic", topic)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APICreateTopicResponse.from_dict)

    async def delete(
        self,
        *,
        topic: str,
        namespace: str | None = None,
    ) -> Result[MessageActionDeleteTopicResult]:
        """Deletes a group chat topic

        Delete topic in a namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:TOPIC [DELETE]

        Args:
            namespace: Game namespace
            topic: Topic ID that receives the chat
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/chat/admin/namespaces/{namespace}/topic/{topic}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("topic", topic)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, MessageActionDeleteTopicResult.from_dict)

    async def ban_members(
        self,
        *,
        topic: str,
        body: ModelsBanTopicMemberParam | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsBanTopicMemberResult]:
        """Bans users from a group topic

        Ban users in some topic. banned user not assigned to shard for channel topic, and cannot send and query chat.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:TOPIC [UPDATE]

        Args:
            namespace: Game namespace
            topic: Topic ID that receives the chat
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/chat/admin/namespaces/{namespace}/topic/{topic}/ban-members"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("topic", topic)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsBanTopicMemberResult.from_dict)

    async def get_channel_info(
        self,
        *,
        topic: str,
        namespace: str | None = None,
    ) -> Result[ModelsChannelTopicResponse]:
        """Retrieves details of a channel topic

        Returns configuration and metadata for the specified channel topic, including its settings and current state.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:TOPIC [READ]

        Args:
            namespace: Game namespace
            topic: Unique identifier of the topic.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/chat/admin/namespaces/{namespace}/topic/{topic}/channel"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("topic", topic)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsChannelTopicResponse.from_dict)

    async def send(
        self,
        *,
        topic: str,
        body: APISendChatParams | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsChatMessageResponse]:
        """Sends a system message to a group topic

        Send message to chat topic as system.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:TOPIC [UPDATE]

        Args:
            namespace: Game namespace
            topic: Topic ID that receives the chat
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/chat/admin/namespaces/{namespace}/topic/{topic}/chats"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("topic", topic)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsChatMessageResponse.from_dict)

    async def delete_message(
        self,
        *,
        chat_id: str,
        topic: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a chat message from a topic

        Delete chat.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:TOPIC [DELETE]

        Args:
            chat_id: Chat ID od the chat
            namespace: Game namespace
            topic: Topic ID of the chat
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/chat/admin/namespaces/{namespace}/topic/{topic}/chats/{chatId}"
            )
            .with_bearer_token()
            .with_path_param("chatId", chat_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("topic", topic)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_members(
        self,
        *,
        topic: str,
        is_banned: bool | None = None,
        is_moderator: bool | None = None,
        limit: int | None = None,
        offset: int | None = None,
        shard_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsTopicMemberWithPaginationResponse]:
        """Lists members of a topic

        Lists members of a topic. Supports offset/limit pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:TOPIC [READ]

        Args:
            namespace: Game namespace
            topic: Unique identifier of the topic.
            is_banned: Only show banned member
            is_moderator: Only show moderator member
            limit: Number of results to return
            offset: Number of results to skip for pagination
            shard_id: Filters results to members on the specified shard.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/chat/admin/namespaces/{namespace}/topic/{topic}/members"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("topic", topic)
        )
        if is_banned is not None:
            builder = builder.with_query_param("isBanned", is_banned)
        if is_moderator is not None:
            builder = builder.with_query_param("isModerator", is_moderator)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if shard_id is not None:
            builder = builder.with_query_param("shardId", shard_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsTopicMemberWithPaginationResponse.from_dict)

    async def list_shards(
        self,
        *,
        topic: str,
        namespace: str | None = None,
    ) -> Result[list[str]]:
        """Lists shards for a topic

        Get shard list from topic.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:TOPIC [READ]

        Args:
            namespace: Game namespace
            topic: Unique identifier of the topic.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/chat/admin/namespaces/{namespace}/topic/{topic}/shards"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("topic", topic)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def unban_members(
        self,
        *,
        topic: str,
        body: ModelsUnbanTopicMemberParam | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsUnbanTopicMemberResult]:
        """Unbans users from a group topic

        Unban users in some topic.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:TOPIC [UPDATE]

        Args:
            namespace: Game namespace
            topic: Topic ID that receives the chat
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/chat/admin/namespaces/{namespace}/topic/{topic}/unban-members"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("topic", topic)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUnbanTopicMemberResult.from_dict)

    async def add_member(
        self,
        *,
        topic: str,
        user_id: str,
        body: APIAddMemberParams | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[MessageActionAddUserToTopicResult]:
        """Adds a user to a topic

        Add new member for topic in a namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:TOPIC [UPDATE]

        Args:
            namespace: Game namespace
            topic: Topic ID that will added user to
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/chat/admin/namespaces/{namespace}/topic/{topic}/user/{userId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("topic", topic)
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, MessageActionAddUserToTopicResult.from_dict)

    async def remove_member(
        self,
        *,
        topic: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[MessageActionAddUserToTopicResult]:
        """Removes a user from a topic

        Remove member from topic in a namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:TOPIC [UPDATE]

        Args:
            namespace: Game namespace
            topic: Topic ID that will removed user from
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/chat/admin/namespaces/{namespace}/topic/{topic}/user/{userId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("topic", topic)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, MessageActionAddUserToTopicResult.from_dict)

    async def list(
        self,
        *,
        include_members: bool | None = None,
        include_past_members: bool | None = None,
        include_past_topics: bool | None = None,
        limit: int | None = None,
        offset: int | None = None,
        topic: list[str] | None = None,
        topic_sub_type: str | None = None,
        topic_type: str | None = None,
        user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[ModelsTopicInfo]]:
        """Lists topics in a namespace

        Lists topics in a namespace. Supports offset/limit pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:TOPIC [READ]

        Args:
            namespace: Game namespace
            include_members: Include topic's members
            include_past_members: Include past members (user that had left topic)
            include_past_topics: Includes soft-deleted topics in the results.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            topic: Filters results to the specified topic ID.
            topic_sub_type: Filters results to topics with the specified sub-type.
            topic_type: Filters results to topics with the specified type.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/chat/admin/namespaces/{namespace}/topics"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if include_members is not None:
            builder = builder.with_query_param("includeMembers", include_members)
        if include_past_members is not None:
            builder = builder.with_query_param(
                "includePastMembers", include_past_members
            )
        if include_past_topics is not None:
            builder = builder.with_query_param("includePastTopics", include_past_topics)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if topic is not None:
            for item in topic:
                builder = builder.with_query_param("topic", item)
        if topic_sub_type is not None:
            builder = builder.with_query_param("topicSubType", topic_sub_type)
        if topic_type is not None:
            builder = builder.with_query_param("topicType", topic_type)
        if user_id is not None:
            builder = builder.with_query_param("userId", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [ModelsTopicInfo.from_dict(x) for x in d])

    async def list_joined(
        self,
        *,
        user_id: str,
        include_past_topics: bool | None = None,
        limit: int | None = None,
        offset: int | None = None,
        topic_sub_type: str | None = None,
        topic_type: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[ModelsUsersTopic]]:
        """Lists topics a user belongs to

        Lists topics a user belongs to in a namespace. Supports offset/limit pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:TOPIC [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            include_past_topics: When true will include topics that user already left
            limit: Number of results to return
            offset: Number of results to skip for pagination
            topic_sub_type: Filters results to topics with the specified sub-type.
            topic_type: Filters results to topics with the specified type.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/chat/admin/namespaces/{namespace}/users/{userId}/topics"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if include_past_topics is not None:
            builder = builder.with_query_param("includePastTopics", include_past_topics)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if topic_sub_type is not None:
            builder = builder.with_query_param("topicSubType", topic_sub_type)
        if topic_type is not None:
            builder = builder.with_query_param("topicType", topic_type)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [ModelsUsersTopic.from_dict(x) for x in d])
