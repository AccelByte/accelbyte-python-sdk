# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from typing import Any, Awaitable, Callable, Protocol, runtime_checkable

from accelbyte_sdk.core.types.result import Result
from accelbyte_sdk.core.ws.ws_service_base import WsCodec, WsServiceBase
from accelbyte_sdk.core.ws.jsonrpc import JsonRpcCodec
from accelbyte_sdk.core.ws.jsonrpc import ENVELOPE_HEADERS
from .chat_ws_message_types import ChatMsgTypes
from .chat_ws_models import (
    RefreshTokenRequest,
    GetUserConfigRequest,
    SetUserConfigRequest,
    CreateTopicRequest,
    JoinTopicRequest,
    QuitTopicRequest,
    DeleteTopicRequest,
    QueryGroupTopicRequest,
    QueryPersonalTopicRequest,
    QueryTopicRequest,
    QueryTopicByIDRequest,
    SendChatRequest,
    QueryChatRequest,
    ReadChatRequest,
    BlockUserRequest,
    UnblockUserRequest,
    QuerySystemMessageRequest,
    UpdateSystemMessagesRequest,
    DeleteSystemMessagesRequest,
    GetSystemMessageStatsRequest,
    UpdateTopicRequest,
    AddUserToTopicRequest,
    RemoveUserFromTopicRequest,
    QueryPublicGroupTopicRequest,
    SyncSystemMessageRequest,
    DisconnectRequest,
    RefreshTokenResponse,
    GetUserConfigResponse,
    SetUserConfigResponse,
    CreateTopicResponse,
    JoinTopicResponse,
    QuitTopicResponse,
    DeleteTopicResponse,
    QueryGroupTopicResponse,
    QueryPersonalTopicResponse,
    QueryTopicResponse,
    QueryTopicByIDResponse,
    SendChatResponse,
    QueryChatResponse,
    ReadChatResponse,
    BlockUserResponse,
    UnblockUserResponse,
    QuerySystemMessageResponse,
    UpdateSystemMessagesResponse,
    DeleteSystemMessagesResponse,
    GetSystemMessageStatsResponse,
    UpdateTopicResponse,
    AddUserToTopicResponse,
    RemoveUserFromTopicResponse,
    QueryPublicGroupTopicResponse,
    SyncSystemMessageResponse,
    DisconnectResponse,
    ConnectedNotif,
    DisconnectedNotif,
    AddedToTopicNotif,
    RemovedFromTopicNotif,
    TopicDeletedNotif,
    NewChatNotif,
    ReadChatNotif,
    BanChatNotif,
    UnbanChatNotif,
    TopicBanChatNotif,
    TopicUnbanChatNotif,
    TopicUpdatedNotif,
    UserMutedNotif,
    UserUnmutedNotif,
    NewSystemMessageNotif,
    ServerShutdownNotif,
)


# ── Interface Protocol ────────────────────────────────────────────────────────


@runtime_checkable
class IChatWsService(Protocol):
    async def connect(self, extra_headers: dict[str, str] | None = None) -> None:
        ...

    async def disconnect(self) -> None:
        ...

    # Request methods
    async def refresh_token(self, token: str) -> Result[RefreshTokenResponse]:
        ...

    async def get_user_config(self) -> Result[GetUserConfigResponse]:
        ...

    async def set_user_config(
        self, config: dict[str, Any]
    ) -> Result[SetUserConfigResponse]:
        ...

    async def create_topic(
        self,
        namespace: str,
        type_: str,
        members: list[str],
        name: str | None = None,
        admins: list[str] | None = None,
        is_joinable: bool | None = None,
        is_channel: bool | None = None,
        shard_limit: int | None = None,
    ) -> Result[CreateTopicResponse]:
        ...

    async def join_topic(self, topic_id: str) -> Result[JoinTopicResponse]:
        ...

    async def quit_topic(self, topic_id: str) -> Result[QuitTopicResponse]:
        ...

    async def delete_topic(self, topic_id: str) -> Result[DeleteTopicResponse]:
        ...

    async def query_group_topic(
        self,
        namespace: str,
        keyword: str | None = None,
        offset: int | None = None,
        limit: int | None = None,
    ) -> Result[QueryGroupTopicResponse]:
        ...

    async def query_personal_topic(
        self,
        namespace: str,
        keyword: str | None = None,
        offset: int | None = None,
        limit: int | None = None,
    ) -> Result[QueryPersonalTopicResponse]:
        ...

    async def query_topic(
        self,
        namespace: str,
        keyword: str | None = None,
        offset: int | None = None,
        limit: int | None = None,
    ) -> Result[QueryTopicResponse]:
        ...

    async def query_topic_by_id(self, topic_id: str) -> Result[QueryTopicByIDResponse]:
        ...

    async def send_chat(
        self, topic_id: str, message: str, metadata: dict[str, Any] | None = None
    ) -> Result[SendChatResponse]:
        ...

    async def query_chat(
        self,
        topic_id: str,
        limit: int | None = None,
        last_chat_created_at: int | None = None,
    ) -> Result[QueryChatResponse]:
        ...

    async def read_chat(self, chat_ids: list[str]) -> Result[ReadChatResponse]:
        ...

    async def block_user(self, user_id: str) -> Result[BlockUserResponse]:
        ...

    async def unblock_user(self, user_id: str) -> Result[UnblockUserResponse]:
        ...

    async def query_system_message(
        self,
        unread_only: bool | None = None,
        start_created_at: int | None = None,
        end_created_at: int | None = None,
        category: str | None = None,
        offset: int | None = None,
        limit: int | None = None,
    ) -> Result[QuerySystemMessageResponse]:
        ...

    async def update_system_messages(
        self, data: list[dict[str, Any]]
    ) -> Result[UpdateSystemMessagesResponse]:
        ...

    async def delete_system_messages(
        self, message_ids: list[str]
    ) -> Result[DeleteSystemMessagesResponse]:
        ...

    async def get_system_message_stats(self) -> Result[GetSystemMessageStatsResponse]:
        ...

    async def update_topic(
        self, topic_id: str, name: str | None = None, is_joinable: bool | None = None
    ) -> Result[UpdateTopicResponse]:
        ...

    async def add_user_to_topic(
        self, topic_id: str, user_id: str
    ) -> Result[AddUserToTopicResponse]:
        ...

    async def remove_user_from_topic(
        self, topic_id: str, user_id: str
    ) -> Result[RemoveUserFromTopicResponse]:
        ...

    async def query_public_group_topic(
        self,
        namespace: str | None = None,
        keyword: str | None = None,
        offset: int | None = None,
        limit: int | None = None,
    ) -> Result[QueryPublicGroupTopicResponse]:
        ...

    async def sync_system_message(self) -> Result[SyncSystemMessageResponse]:
        ...

    async def disconnect_request(self) -> Result[DisconnectResponse]:
        ...

    # Notification subscriptions
    def on_connected_notif(
        self, handler: Callable[[ConnectedNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_connected_notif(
        self, handler: Callable[[ConnectedNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_disconnected_notif(
        self, handler: Callable[[DisconnectedNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_disconnected_notif(
        self, handler: Callable[[DisconnectedNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_added_to_topic_notif(
        self, handler: Callable[[AddedToTopicNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_added_to_topic_notif(
        self, handler: Callable[[AddedToTopicNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_removed_from_topic_notif(
        self, handler: Callable[[RemovedFromTopicNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_removed_from_topic_notif(
        self, handler: Callable[[RemovedFromTopicNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_topic_deleted_notif(
        self, handler: Callable[[TopicDeletedNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_topic_deleted_notif(
        self, handler: Callable[[TopicDeletedNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_new_chat_notif(
        self, handler: Callable[[NewChatNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_new_chat_notif(
        self, handler: Callable[[NewChatNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_read_chat_notif(
        self, handler: Callable[[ReadChatNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_read_chat_notif(
        self, handler: Callable[[ReadChatNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_ban_chat_notif(
        self, handler: Callable[[BanChatNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_ban_chat_notif(
        self, handler: Callable[[BanChatNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_unban_chat_notif(
        self, handler: Callable[[UnbanChatNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_unban_chat_notif(
        self, handler: Callable[[UnbanChatNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_topic_ban_chat_notif(
        self, handler: Callable[[TopicBanChatNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_topic_ban_chat_notif(
        self, handler: Callable[[TopicBanChatNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_topic_unban_chat_notif(
        self, handler: Callable[[TopicUnbanChatNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_topic_unban_chat_notif(
        self, handler: Callable[[TopicUnbanChatNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_topic_updated_notif(
        self, handler: Callable[[TopicUpdatedNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_topic_updated_notif(
        self, handler: Callable[[TopicUpdatedNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_user_muted_notif(
        self, handler: Callable[[UserMutedNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_user_muted_notif(
        self, handler: Callable[[UserMutedNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_user_unmuted_notif(
        self, handler: Callable[[UserUnmutedNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_user_unmuted_notif(
        self, handler: Callable[[UserUnmutedNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_new_system_message_notif(
        self, handler: Callable[[NewSystemMessageNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_new_system_message_notif(
        self, handler: Callable[[NewSystemMessageNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_server_shutdown_notif(
        self, handler: Callable[[ServerShutdownNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_server_shutdown_notif(
        self, handler: Callable[[ServerShutdownNotif], Awaitable[None]]
    ) -> None:
        ...


# ── Concrete service ──────────────────────────────────────────────────────────


class ChatWsService(WsServiceBase):
    """Chat WebSocket service (jsonrpc)."""

    _SERVICE_NAME = "chat"
    _WS_PATH = "/chat/"
    _SESSION_HEADER = "X-Ab-ChatSessionID"
    _SEND_AUTH = True
    _CONNECT_HEADERS = dict(ENVELOPE_HEADERS)
    _SESSION_ID_KEYS = {ChatMsgTypes.CONNECTED_NOTIF: ("sessionId",)}
    _DISCONNECTED_TYPE = ChatMsgTypes.DISCONNECTED_NOTIF

    def _new_codec(self) -> WsCodec:
        return JsonRpcCodec()

    # ── Request methods ───────────────────────────────────────────────────────

    async def refresh_token(self, token: str) -> Result[RefreshTokenResponse]:
        _payload = RefreshTokenRequest(token=token).to_dict()
        _r = await self._send_request(ChatMsgTypes.REFRESH_TOKEN_REQUEST, _payload)
        if _r.is_err():
            return Result.failure(_r.err)
        return Result.success(RefreshTokenResponse.from_dict(_r.ok))

    async def get_user_config(self) -> Result[GetUserConfigResponse]:
        _payload = GetUserConfigRequest().to_dict()
        _r = await self._send_request(ChatMsgTypes.GET_USER_CONFIG_REQUEST, _payload)
        if _r.is_err():
            return Result.failure(_r.err)
        return Result.success(GetUserConfigResponse.from_dict(_r.ok))

    async def set_user_config(
        self, config: dict[str, Any]
    ) -> Result[SetUserConfigResponse]:
        _payload = SetUserConfigRequest(config=config).to_dict()
        _r = await self._send_request(ChatMsgTypes.SET_USER_CONFIG_REQUEST, _payload)
        if _r.is_err():
            return Result.failure(_r.err)
        return Result.success(SetUserConfigResponse.from_dict(_r.ok))

    async def create_topic(
        self,
        namespace: str,
        type_: str,
        members: list[str],
        name: str | None = None,
        admins: list[str] | None = None,
        is_joinable: bool | None = None,
        is_channel: bool | None = None,
        shard_limit: int | None = None,
    ) -> Result[CreateTopicResponse]:
        _payload = CreateTopicRequest(
            namespace=namespace,
            type_=type_,
            name=name,
            members=members,
            admins=admins,
            is_joinable=is_joinable,
            is_channel=is_channel,
            shard_limit=shard_limit,
        ).to_dict()
        _r = await self._send_request(ChatMsgTypes.CREATE_TOPIC_REQUEST, _payload)
        if _r.is_err():
            return Result.failure(_r.err)
        return Result.success(CreateTopicResponse.from_dict(_r.ok))

    async def join_topic(self, topic_id: str) -> Result[JoinTopicResponse]:
        _payload = JoinTopicRequest(topic_id=topic_id).to_dict()
        _r = await self._send_request(ChatMsgTypes.JOIN_TOPIC_REQUEST, _payload)
        if _r.is_err():
            return Result.failure(_r.err)
        return Result.success(JoinTopicResponse.from_dict(_r.ok))

    async def quit_topic(self, topic_id: str) -> Result[QuitTopicResponse]:
        _payload = QuitTopicRequest(topic_id=topic_id).to_dict()
        _r = await self._send_request(ChatMsgTypes.QUIT_TOPIC_REQUEST, _payload)
        if _r.is_err():
            return Result.failure(_r.err)
        return Result.success(QuitTopicResponse.from_dict(_r.ok))

    async def delete_topic(self, topic_id: str) -> Result[DeleteTopicResponse]:
        _payload = DeleteTopicRequest(topic_id=topic_id).to_dict()
        _r = await self._send_request(ChatMsgTypes.DELETE_TOPIC_REQUEST, _payload)
        if _r.is_err():
            return Result.failure(_r.err)
        return Result.success(DeleteTopicResponse.from_dict(_r.ok))

    async def query_group_topic(
        self,
        namespace: str,
        keyword: str | None = None,
        offset: int | None = None,
        limit: int | None = None,
    ) -> Result[QueryGroupTopicResponse]:
        _payload = QueryGroupTopicRequest(
            namespace=namespace, keyword=keyword, offset=offset, limit=limit
        ).to_dict()
        _r = await self._send_request(ChatMsgTypes.QUERY_GROUP_TOPIC_REQUEST, _payload)
        if _r.is_err():
            return Result.failure(_r.err)
        return Result.success(QueryGroupTopicResponse.from_dict(_r.ok))

    async def query_personal_topic(
        self,
        namespace: str,
        keyword: str | None = None,
        offset: int | None = None,
        limit: int | None = None,
    ) -> Result[QueryPersonalTopicResponse]:
        _payload = QueryPersonalTopicRequest(
            namespace=namespace, keyword=keyword, offset=offset, limit=limit
        ).to_dict()
        _r = await self._send_request(
            ChatMsgTypes.QUERY_PERSONAL_TOPIC_REQUEST, _payload
        )
        if _r.is_err():
            return Result.failure(_r.err)
        return Result.success(QueryPersonalTopicResponse.from_dict(_r.ok))

    async def query_topic(
        self,
        namespace: str,
        keyword: str | None = None,
        offset: int | None = None,
        limit: int | None = None,
    ) -> Result[QueryTopicResponse]:
        _payload = QueryTopicRequest(
            namespace=namespace, keyword=keyword, offset=offset, limit=limit
        ).to_dict()
        _r = await self._send_request(ChatMsgTypes.QUERY_TOPIC_REQUEST, _payload)
        if _r.is_err():
            return Result.failure(_r.err)
        return Result.success(QueryTopicResponse.from_dict(_r.ok))

    async def query_topic_by_id(self, topic_id: str) -> Result[QueryTopicByIDResponse]:
        _payload = QueryTopicByIDRequest(topic_id=topic_id).to_dict()
        _r = await self._send_request(ChatMsgTypes.QUERY_TOPIC_BY_ID_REQUEST, _payload)
        if _r.is_err():
            return Result.failure(_r.err)
        return Result.success(QueryTopicByIDResponse.from_dict(_r.ok))

    async def send_chat(
        self, topic_id: str, message: str, metadata: dict[str, Any] | None = None
    ) -> Result[SendChatResponse]:
        _payload = SendChatRequest(
            topic_id=topic_id, message=message, metadata=metadata
        ).to_dict()
        _r = await self._send_request(ChatMsgTypes.SEND_CHAT_REQUEST, _payload)
        if _r.is_err():
            return Result.failure(_r.err)
        return Result.success(SendChatResponse.from_dict(_r.ok))

    async def query_chat(
        self,
        topic_id: str,
        limit: int | None = None,
        last_chat_created_at: int | None = None,
    ) -> Result[QueryChatResponse]:
        _payload = QueryChatRequest(
            topic_id=topic_id, limit=limit, last_chat_created_at=last_chat_created_at
        ).to_dict()
        _r = await self._send_request(ChatMsgTypes.QUERY_CHAT_REQUEST, _payload)
        if _r.is_err():
            return Result.failure(_r.err)
        return Result.success(QueryChatResponse.from_dict(_r.ok))

    async def read_chat(self, chat_ids: list[str]) -> Result[ReadChatResponse]:
        _payload = ReadChatRequest(chat_ids=chat_ids).to_dict()
        _r = await self._send_request(ChatMsgTypes.READ_CHAT_REQUEST, _payload)
        if _r.is_err():
            return Result.failure(_r.err)
        return Result.success(ReadChatResponse.from_dict(_r.ok))

    async def block_user(self, user_id: str) -> Result[BlockUserResponse]:
        _payload = BlockUserRequest(user_id=user_id).to_dict()
        _r = await self._send_request(ChatMsgTypes.BLOCK_USER_REQUEST, _payload)
        if _r.is_err():
            return Result.failure(_r.err)
        return Result.success(BlockUserResponse.from_dict(_r.ok))

    async def unblock_user(self, user_id: str) -> Result[UnblockUserResponse]:
        _payload = UnblockUserRequest(user_id=user_id).to_dict()
        _r = await self._send_request(ChatMsgTypes.UNBLOCK_USER_REQUEST, _payload)
        if _r.is_err():
            return Result.failure(_r.err)
        return Result.success(UnblockUserResponse.from_dict(_r.ok))

    async def query_system_message(
        self,
        unread_only: bool | None = None,
        start_created_at: int | None = None,
        end_created_at: int | None = None,
        category: str | None = None,
        offset: int | None = None,
        limit: int | None = None,
    ) -> Result[QuerySystemMessageResponse]:
        _payload = QuerySystemMessageRequest(
            unread_only=unread_only,
            start_created_at=start_created_at,
            end_created_at=end_created_at,
            category=category,
            offset=offset,
            limit=limit,
        ).to_dict()
        _r = await self._send_request(
            ChatMsgTypes.QUERY_SYSTEM_MESSAGE_REQUEST, _payload
        )
        if _r.is_err():
            return Result.failure(_r.err)
        return Result.success(QuerySystemMessageResponse.from_dict(_r.ok))

    async def update_system_messages(
        self, data: list[dict[str, Any]]
    ) -> Result[UpdateSystemMessagesResponse]:
        _payload = UpdateSystemMessagesRequest(data=data).to_dict()
        _r = await self._send_request(
            ChatMsgTypes.UPDATE_SYSTEM_MESSAGES_REQUEST, _payload
        )
        if _r.is_err():
            return Result.failure(_r.err)
        return Result.success(UpdateSystemMessagesResponse.from_dict(_r.ok))

    async def delete_system_messages(
        self, message_ids: list[str]
    ) -> Result[DeleteSystemMessagesResponse]:
        _payload = DeleteSystemMessagesRequest(message_ids=message_ids).to_dict()
        _r = await self._send_request(
            ChatMsgTypes.DELETE_SYSTEM_MESSAGES_REQUEST, _payload
        )
        if _r.is_err():
            return Result.failure(_r.err)
        return Result.success(DeleteSystemMessagesResponse.from_dict(_r.ok))

    async def get_system_message_stats(self) -> Result[GetSystemMessageStatsResponse]:
        _payload = GetSystemMessageStatsRequest().to_dict()
        _r = await self._send_request(
            ChatMsgTypes.GET_SYSTEM_MESSAGE_STATS_REQUEST, _payload
        )
        if _r.is_err():
            return Result.failure(_r.err)
        return Result.success(GetSystemMessageStatsResponse.from_dict(_r.ok))

    async def update_topic(
        self, topic_id: str, name: str | None = None, is_joinable: bool | None = None
    ) -> Result[UpdateTopicResponse]:
        _payload = UpdateTopicRequest(
            topic_id=topic_id, name=name, is_joinable=is_joinable
        ).to_dict()
        _r = await self._send_request(ChatMsgTypes.UPDATE_TOPIC_REQUEST, _payload)
        if _r.is_err():
            return Result.failure(_r.err)
        return Result.success(UpdateTopicResponse.from_dict(_r.ok))

    async def add_user_to_topic(
        self, topic_id: str, user_id: str
    ) -> Result[AddUserToTopicResponse]:
        _payload = AddUserToTopicRequest(topic_id=topic_id, user_id=user_id).to_dict()
        _r = await self._send_request(ChatMsgTypes.ADD_USER_TO_TOPIC_REQUEST, _payload)
        if _r.is_err():
            return Result.failure(_r.err)
        return Result.success(AddUserToTopicResponse.from_dict(_r.ok))

    async def remove_user_from_topic(
        self, topic_id: str, user_id: str
    ) -> Result[RemoveUserFromTopicResponse]:
        _payload = RemoveUserFromTopicRequest(
            topic_id=topic_id, user_id=user_id
        ).to_dict()
        _r = await self._send_request(
            ChatMsgTypes.REMOVE_USER_FROM_TOPIC_REQUEST, _payload
        )
        if _r.is_err():
            return Result.failure(_r.err)
        return Result.success(RemoveUserFromTopicResponse.from_dict(_r.ok))

    async def query_public_group_topic(
        self,
        namespace: str | None = None,
        keyword: str | None = None,
        offset: int | None = None,
        limit: int | None = None,
    ) -> Result[QueryPublicGroupTopicResponse]:
        _payload = QueryPublicGroupTopicRequest(
            namespace=namespace, keyword=keyword, offset=offset, limit=limit
        ).to_dict()
        _r = await self._send_request(
            ChatMsgTypes.QUERY_PUBLIC_GROUP_TOPIC_REQUEST, _payload
        )
        if _r.is_err():
            return Result.failure(_r.err)
        return Result.success(QueryPublicGroupTopicResponse.from_dict(_r.ok))

    async def sync_system_message(self) -> Result[SyncSystemMessageResponse]:
        _payload = SyncSystemMessageRequest().to_dict()
        _r = await self._send_request(
            ChatMsgTypes.SYNC_SYSTEM_MESSAGE_REQUEST, _payload
        )
        if _r.is_err():
            return Result.failure(_r.err)
        return Result.success(SyncSystemMessageResponse.from_dict(_r.ok))

    async def disconnect_request(self) -> Result[DisconnectResponse]:
        _payload = DisconnectRequest().to_dict()
        _r = await self._send_request(ChatMsgTypes.DISCONNECT_REQUEST, _payload)
        if _r.is_err():
            return Result.failure(_r.err)
        return Result.success(DisconnectResponse.from_dict(_r.ok))

    # ── Notification subscriptions ────────────────────────────────────────────

    def on_connected_notif(
        self, handler: Callable[[ConnectedNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(payload: Any) -> None:
            await handler(ConnectedNotif.from_dict(payload))

        _existing = self._notif_wrappers.get("eventConnected", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(ChatMsgTypes.CONNECTED_NOTIF, _existing)
        self._notif_wrappers.setdefault("eventConnected", {})[id(handler)] = _wrap
        self.subscribe(ChatMsgTypes.CONNECTED_NOTIF, _wrap)

    def off_connected_notif(
        self, handler: Callable[[ConnectedNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("eventConnected", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(ChatMsgTypes.CONNECTED_NOTIF, _wrap)

    def on_disconnected_notif(
        self, handler: Callable[[DisconnectedNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(payload: Any) -> None:
            await handler(DisconnectedNotif.from_dict(payload))

        _existing = self._notif_wrappers.get("eventDisconnected", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(ChatMsgTypes.DISCONNECTED_NOTIF, _existing)
        self._notif_wrappers.setdefault("eventDisconnected", {})[id(handler)] = _wrap
        self.subscribe(ChatMsgTypes.DISCONNECTED_NOTIF, _wrap)

    def off_disconnected_notif(
        self, handler: Callable[[DisconnectedNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("eventDisconnected", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(ChatMsgTypes.DISCONNECTED_NOTIF, _wrap)

    def on_added_to_topic_notif(
        self, handler: Callable[[AddedToTopicNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(payload: Any) -> None:
            await handler(AddedToTopicNotif.from_dict(payload))

        _existing = self._notif_wrappers.get("eventAddedToTopic", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(ChatMsgTypes.ADDED_TO_TOPIC_NOTIF, _existing)
        self._notif_wrappers.setdefault("eventAddedToTopic", {})[id(handler)] = _wrap
        self.subscribe(ChatMsgTypes.ADDED_TO_TOPIC_NOTIF, _wrap)

    def off_added_to_topic_notif(
        self, handler: Callable[[AddedToTopicNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("eventAddedToTopic", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(ChatMsgTypes.ADDED_TO_TOPIC_NOTIF, _wrap)

    def on_removed_from_topic_notif(
        self, handler: Callable[[RemovedFromTopicNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(payload: Any) -> None:
            await handler(RemovedFromTopicNotif.from_dict(payload))

        _existing = self._notif_wrappers.get("eventRemovedFromTopic", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(ChatMsgTypes.REMOVED_FROM_TOPIC_NOTIF, _existing)
        self._notif_wrappers.setdefault("eventRemovedFromTopic", {})[
            id(handler)
        ] = _wrap
        self.subscribe(ChatMsgTypes.REMOVED_FROM_TOPIC_NOTIF, _wrap)

    def off_removed_from_topic_notif(
        self, handler: Callable[[RemovedFromTopicNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("eventRemovedFromTopic", {}).pop(
            id(handler), None
        )
        if _wrap:
            self.unsubscribe(ChatMsgTypes.REMOVED_FROM_TOPIC_NOTIF, _wrap)

    def on_topic_deleted_notif(
        self, handler: Callable[[TopicDeletedNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(payload: Any) -> None:
            await handler(TopicDeletedNotif.from_dict(payload))

        _existing = self._notif_wrappers.get("eventTopicDeleted", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(ChatMsgTypes.TOPIC_DELETED_NOTIF, _existing)
        self._notif_wrappers.setdefault("eventTopicDeleted", {})[id(handler)] = _wrap
        self.subscribe(ChatMsgTypes.TOPIC_DELETED_NOTIF, _wrap)

    def off_topic_deleted_notif(
        self, handler: Callable[[TopicDeletedNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("eventTopicDeleted", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(ChatMsgTypes.TOPIC_DELETED_NOTIF, _wrap)

    def on_new_chat_notif(
        self, handler: Callable[[NewChatNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(payload: Any) -> None:
            await handler(NewChatNotif.from_dict(payload))

        _existing = self._notif_wrappers.get("eventNewChat", {}).pop(id(handler), None)
        if _existing:
            self.unsubscribe(ChatMsgTypes.NEW_CHAT_NOTIF, _existing)
        self._notif_wrappers.setdefault("eventNewChat", {})[id(handler)] = _wrap
        self.subscribe(ChatMsgTypes.NEW_CHAT_NOTIF, _wrap)

    def off_new_chat_notif(
        self, handler: Callable[[NewChatNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("eventNewChat", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(ChatMsgTypes.NEW_CHAT_NOTIF, _wrap)

    def on_read_chat_notif(
        self, handler: Callable[[ReadChatNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(payload: Any) -> None:
            await handler(ReadChatNotif.from_dict(payload))

        _existing = self._notif_wrappers.get("eventReadChat", {}).pop(id(handler), None)
        if _existing:
            self.unsubscribe(ChatMsgTypes.READ_CHAT_NOTIF, _existing)
        self._notif_wrappers.setdefault("eventReadChat", {})[id(handler)] = _wrap
        self.subscribe(ChatMsgTypes.READ_CHAT_NOTIF, _wrap)

    def off_read_chat_notif(
        self, handler: Callable[[ReadChatNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("eventReadChat", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(ChatMsgTypes.READ_CHAT_NOTIF, _wrap)

    def on_ban_chat_notif(
        self, handler: Callable[[BanChatNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(payload: Any) -> None:
            await handler(BanChatNotif.from_dict(payload))

        _existing = self._notif_wrappers.get("eventBanChat", {}).pop(id(handler), None)
        if _existing:
            self.unsubscribe(ChatMsgTypes.BAN_CHAT_NOTIF, _existing)
        self._notif_wrappers.setdefault("eventBanChat", {})[id(handler)] = _wrap
        self.subscribe(ChatMsgTypes.BAN_CHAT_NOTIF, _wrap)

    def off_ban_chat_notif(
        self, handler: Callable[[BanChatNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("eventBanChat", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(ChatMsgTypes.BAN_CHAT_NOTIF, _wrap)

    def on_unban_chat_notif(
        self, handler: Callable[[UnbanChatNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(payload: Any) -> None:
            await handler(UnbanChatNotif.from_dict(payload))

        _existing = self._notif_wrappers.get("eventUnbanChat", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(ChatMsgTypes.UNBAN_CHAT_NOTIF, _existing)
        self._notif_wrappers.setdefault("eventUnbanChat", {})[id(handler)] = _wrap
        self.subscribe(ChatMsgTypes.UNBAN_CHAT_NOTIF, _wrap)

    def off_unban_chat_notif(
        self, handler: Callable[[UnbanChatNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("eventUnbanChat", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(ChatMsgTypes.UNBAN_CHAT_NOTIF, _wrap)

    def on_topic_ban_chat_notif(
        self, handler: Callable[[TopicBanChatNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(payload: Any) -> None:
            await handler(TopicBanChatNotif.from_dict(payload))

        _existing = self._notif_wrappers.get("eventTopicBanChat", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(ChatMsgTypes.TOPIC_BAN_CHAT_NOTIF, _existing)
        self._notif_wrappers.setdefault("eventTopicBanChat", {})[id(handler)] = _wrap
        self.subscribe(ChatMsgTypes.TOPIC_BAN_CHAT_NOTIF, _wrap)

    def off_topic_ban_chat_notif(
        self, handler: Callable[[TopicBanChatNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("eventTopicBanChat", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(ChatMsgTypes.TOPIC_BAN_CHAT_NOTIF, _wrap)

    def on_topic_unban_chat_notif(
        self, handler: Callable[[TopicUnbanChatNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(payload: Any) -> None:
            await handler(TopicUnbanChatNotif.from_dict(payload))

        _existing = self._notif_wrappers.get("eventTopicUnbanChat", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(ChatMsgTypes.TOPIC_UNBAN_CHAT_NOTIF, _existing)
        self._notif_wrappers.setdefault("eventTopicUnbanChat", {})[id(handler)] = _wrap
        self.subscribe(ChatMsgTypes.TOPIC_UNBAN_CHAT_NOTIF, _wrap)

    def off_topic_unban_chat_notif(
        self, handler: Callable[[TopicUnbanChatNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("eventTopicUnbanChat", {}).pop(
            id(handler), None
        )
        if _wrap:
            self.unsubscribe(ChatMsgTypes.TOPIC_UNBAN_CHAT_NOTIF, _wrap)

    def on_topic_updated_notif(
        self, handler: Callable[[TopicUpdatedNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(payload: Any) -> None:
            await handler(TopicUpdatedNotif.from_dict(payload))

        _existing = self._notif_wrappers.get("eventTopicUpdated", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(ChatMsgTypes.TOPIC_UPDATED_NOTIF, _existing)
        self._notif_wrappers.setdefault("eventTopicUpdated", {})[id(handler)] = _wrap
        self.subscribe(ChatMsgTypes.TOPIC_UPDATED_NOTIF, _wrap)

    def off_topic_updated_notif(
        self, handler: Callable[[TopicUpdatedNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("eventTopicUpdated", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(ChatMsgTypes.TOPIC_UPDATED_NOTIF, _wrap)

    def on_user_muted_notif(
        self, handler: Callable[[UserMutedNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(payload: Any) -> None:
            await handler(UserMutedNotif.from_dict(payload))

        _existing = self._notif_wrappers.get("eventUserMuted", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(ChatMsgTypes.USER_MUTED_NOTIF, _existing)
        self._notif_wrappers.setdefault("eventUserMuted", {})[id(handler)] = _wrap
        self.subscribe(ChatMsgTypes.USER_MUTED_NOTIF, _wrap)

    def off_user_muted_notif(
        self, handler: Callable[[UserMutedNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("eventUserMuted", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(ChatMsgTypes.USER_MUTED_NOTIF, _wrap)

    def on_user_unmuted_notif(
        self, handler: Callable[[UserUnmutedNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(payload: Any) -> None:
            await handler(UserUnmutedNotif.from_dict(payload))

        _existing = self._notif_wrappers.get("eventUserUnmuted", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(ChatMsgTypes.USER_UNMUTED_NOTIF, _existing)
        self._notif_wrappers.setdefault("eventUserUnmuted", {})[id(handler)] = _wrap
        self.subscribe(ChatMsgTypes.USER_UNMUTED_NOTIF, _wrap)

    def off_user_unmuted_notif(
        self, handler: Callable[[UserUnmutedNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("eventUserUnmuted", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(ChatMsgTypes.USER_UNMUTED_NOTIF, _wrap)

    def on_new_system_message_notif(
        self, handler: Callable[[NewSystemMessageNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(payload: Any) -> None:
            await handler(NewSystemMessageNotif.from_dict(payload))

        _existing = self._notif_wrappers.get("eventNewSystemMessage", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(ChatMsgTypes.NEW_SYSTEM_MESSAGE_NOTIF, _existing)
        self._notif_wrappers.setdefault("eventNewSystemMessage", {})[
            id(handler)
        ] = _wrap
        self.subscribe(ChatMsgTypes.NEW_SYSTEM_MESSAGE_NOTIF, _wrap)

    def off_new_system_message_notif(
        self, handler: Callable[[NewSystemMessageNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("eventNewSystemMessage", {}).pop(
            id(handler), None
        )
        if _wrap:
            self.unsubscribe(ChatMsgTypes.NEW_SYSTEM_MESSAGE_NOTIF, _wrap)

    def on_server_shutdown_notif(
        self, handler: Callable[[ServerShutdownNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(payload: Any) -> None:
            await handler(ServerShutdownNotif.from_dict(payload))

        _existing = self._notif_wrappers.get("eventServerShutdown", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(ChatMsgTypes.SERVER_SHUTDOWN_NOTIF, _existing)
        self._notif_wrappers.setdefault("eventServerShutdown", {})[id(handler)] = _wrap
        self.subscribe(ChatMsgTypes.SERVER_SHUTDOWN_NOTIF, _wrap)

    def off_server_shutdown_notif(
        self, handler: Callable[[ServerShutdownNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("eventServerShutdown", {}).pop(
            id(handler), None
        )
        if _wrap:
            self.unsubscribe(ChatMsgTypes.SERVER_SHUTDOWN_NOTIF, _wrap)
