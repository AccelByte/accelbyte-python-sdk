# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RefreshTokenRequest:
    token: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "RefreshTokenRequest":
        d = d if isinstance(d, dict) else {}
        return cls(
            token=d.get("token"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.token is not None:
            out["token"] = self.token
        return out


@dataclass(kw_only=True)
class RefreshTokenResponse:
    code: int | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "RefreshTokenResponse":
        d = d if isinstance(d, dict) else {}
        return cls(
            code=d.get("code"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.code is not None:
            out["code"] = self.code
        return out


@dataclass(kw_only=True)
class GetUserConfigRequest:
    pass

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "GetUserConfigRequest":
        return cls()

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        return out


@dataclass(kw_only=True)
class GetUserConfigResponse:
    processed: int | None = None
    config: dict[str, Any] | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "GetUserConfigResponse":
        d = d if isinstance(d, dict) else {}
        return cls(
            processed=d.get("processed"),
            config=d.get("config"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.processed is not None:
            out["processed"] = self.processed
        if self.config is not None:
            out["config"] = self.config
        return out


@dataclass(kw_only=True)
class SetUserConfigRequest:
    config: dict[str, Any] | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "SetUserConfigRequest":
        d = d if isinstance(d, dict) else {}
        return cls(
            config=d.get("config"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.config is not None:
            out["config"] = self.config
        return out


@dataclass(kw_only=True)
class SetUserConfigResponse:
    processed: int | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "SetUserConfigResponse":
        d = d if isinstance(d, dict) else {}
        return cls(
            processed=d.get("processed"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.processed is not None:
            out["processed"] = self.processed
        return out


@dataclass(kw_only=True)
class CreateTopicRequest:
    namespace: str | None = None
    type_: str | None = None
    name: str | None = None
    members: list[str] | None = None
    admins: list[str] | None = None
    is_joinable: bool | None = None
    is_channel: bool | None = None
    shard_limit: int | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "CreateTopicRequest":
        d = d if isinstance(d, dict) else {}
        return cls(
            namespace=d.get("namespace"),
            type_=d.get("type"),
            name=d.get("name"),
            members=d.get("members"),
            admins=d.get("admins"),
            is_joinable=d.get("isJoinable"),
            is_channel=d.get("isChannel"),
            shard_limit=d.get("shardLimit"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.type_ is not None:
            out["type"] = self.type_
        if self.name is not None:
            out["name"] = self.name
        if self.members is not None:
            out["members"] = self.members
        if self.admins is not None:
            out["admins"] = self.admins
        if self.is_joinable is not None:
            out["isJoinable"] = self.is_joinable
        if self.is_channel is not None:
            out["isChannel"] = self.is_channel
        if self.shard_limit is not None:
            out["shardLimit"] = self.shard_limit
        return out


@dataclass(kw_only=True)
class CreateTopicResponse:
    processed: int | None = None
    topic_id: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "CreateTopicResponse":
        d = d if isinstance(d, dict) else {}
        return cls(
            processed=d.get("processed"),
            topic_id=d.get("topicId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.processed is not None:
            out["processed"] = self.processed
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        return out


@dataclass(kw_only=True)
class JoinTopicRequest:
    topic_id: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "JoinTopicRequest":
        d = d if isinstance(d, dict) else {}
        return cls(
            topic_id=d.get("topicId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        return out


@dataclass(kw_only=True)
class JoinTopicResponse:
    processed: int | None = None
    topic_id: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "JoinTopicResponse":
        d = d if isinstance(d, dict) else {}
        return cls(
            processed=d.get("processed"),
            topic_id=d.get("topicId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.processed is not None:
            out["processed"] = self.processed
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        return out


@dataclass(kw_only=True)
class QuitTopicRequest:
    topic_id: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "QuitTopicRequest":
        d = d if isinstance(d, dict) else {}
        return cls(
            topic_id=d.get("topicId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        return out


@dataclass(kw_only=True)
class QuitTopicResponse:
    processed: int | None = None
    topic_id: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "QuitTopicResponse":
        d = d if isinstance(d, dict) else {}
        return cls(
            processed=d.get("processed"),
            topic_id=d.get("topicId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.processed is not None:
            out["processed"] = self.processed
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        return out


@dataclass(kw_only=True)
class DeleteTopicRequest:
    topic_id: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "DeleteTopicRequest":
        d = d if isinstance(d, dict) else {}
        return cls(
            topic_id=d.get("topicId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        return out


@dataclass(kw_only=True)
class DeleteTopicResponse:
    processed: int | None = None
    topic_id: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "DeleteTopicResponse":
        d = d if isinstance(d, dict) else {}
        return cls(
            processed=d.get("processed"),
            topic_id=d.get("topicId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.processed is not None:
            out["processed"] = self.processed
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        return out


@dataclass(kw_only=True)
class QueryGroupTopicRequest:
    namespace: str | None = None
    keyword: str | None = None
    offset: int | None = None
    limit: int | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "QueryGroupTopicRequest":
        d = d if isinstance(d, dict) else {}
        return cls(
            namespace=d.get("namespace"),
            keyword=d.get("keyword"),
            offset=d.get("offset"),
            limit=d.get("limit"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.keyword is not None:
            out["keyword"] = self.keyword
        if self.offset is not None:
            out["offset"] = self.offset
        if self.limit is not None:
            out["limit"] = self.limit
        return out


@dataclass(kw_only=True)
class QueryGroupTopicResponse:
    processed: int | None = None
    data: list[dict[str, Any]] | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "QueryGroupTopicResponse":
        d = d if isinstance(d, dict) else {}
        return cls(
            processed=d.get("processed"),
            data=d.get("data"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.processed is not None:
            out["processed"] = self.processed
        if self.data is not None:
            out["data"] = self.data
        return out


@dataclass(kw_only=True)
class QueryPersonalTopicRequest:
    namespace: str | None = None
    keyword: str | None = None
    offset: int | None = None
    limit: int | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "QueryPersonalTopicRequest":
        d = d if isinstance(d, dict) else {}
        return cls(
            namespace=d.get("namespace"),
            keyword=d.get("keyword"),
            offset=d.get("offset"),
            limit=d.get("limit"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.keyword is not None:
            out["keyword"] = self.keyword
        if self.offset is not None:
            out["offset"] = self.offset
        if self.limit is not None:
            out["limit"] = self.limit
        return out


@dataclass(kw_only=True)
class QueryPersonalTopicResponse:
    processed: int | None = None
    data: list[dict[str, Any]] | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "QueryPersonalTopicResponse":
        d = d if isinstance(d, dict) else {}
        return cls(
            processed=d.get("processed"),
            data=d.get("data"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.processed is not None:
            out["processed"] = self.processed
        if self.data is not None:
            out["data"] = self.data
        return out


@dataclass(kw_only=True)
class QueryTopicRequest:
    namespace: str | None = None
    keyword: str | None = None
    offset: int | None = None
    limit: int | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "QueryTopicRequest":
        d = d if isinstance(d, dict) else {}
        return cls(
            namespace=d.get("namespace"),
            keyword=d.get("keyword"),
            offset=d.get("offset"),
            limit=d.get("limit"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.keyword is not None:
            out["keyword"] = self.keyword
        if self.offset is not None:
            out["offset"] = self.offset
        if self.limit is not None:
            out["limit"] = self.limit
        return out


@dataclass(kw_only=True)
class QueryTopicResponse:
    processed: int | None = None
    data: list[dict[str, Any]] | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "QueryTopicResponse":
        d = d if isinstance(d, dict) else {}
        return cls(
            processed=d.get("processed"),
            data=d.get("data"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.processed is not None:
            out["processed"] = self.processed
        if self.data is not None:
            out["data"] = self.data
        return out


@dataclass(kw_only=True)
class QueryTopicByIDRequest:
    topic_id: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "QueryTopicByIDRequest":
        d = d if isinstance(d, dict) else {}
        return cls(
            topic_id=d.get("topicId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        return out


@dataclass(kw_only=True)
class QueryTopicByIDResponse:
    processed: int | None = None
    data: dict[str, Any] | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "QueryTopicByIDResponse":
        d = d if isinstance(d, dict) else {}
        return cls(
            processed=d.get("processed"),
            data=d.get("data"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.processed is not None:
            out["processed"] = self.processed
        if self.data is not None:
            out["data"] = self.data
        return out


@dataclass(kw_only=True)
class SendChatRequest:
    topic_id: str | None = None
    message: str | None = None
    metadata: dict[str, Any] | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "SendChatRequest":
        d = d if isinstance(d, dict) else {}
        return cls(
            topic_id=d.get("topicId"),
            message=d.get("message"),
            metadata=d.get("metadata"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        if self.message is not None:
            out["message"] = self.message
        if self.metadata is not None:
            out["metadata"] = self.metadata
        return out


@dataclass(kw_only=True)
class SendChatResponse:
    processed: int | None = None
    topic_id: str | None = None
    chat_id: str | None = None
    metadata: dict[str, Any] | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "SendChatResponse":
        d = d if isinstance(d, dict) else {}
        return cls(
            processed=d.get("processed"),
            topic_id=d.get("topicId"),
            chat_id=d.get("chatId"),
            metadata=d.get("metadata"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.processed is not None:
            out["processed"] = self.processed
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        if self.chat_id is not None:
            out["chatId"] = self.chat_id
        if self.metadata is not None:
            out["metadata"] = self.metadata
        return out


@dataclass(kw_only=True)
class QueryChatRequest:
    topic_id: str | None = None
    limit: int | None = None
    last_chat_created_at: int | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "QueryChatRequest":
        d = d if isinstance(d, dict) else {}
        return cls(
            topic_id=d.get("topicId"),
            limit=d.get("limit"),
            last_chat_created_at=d.get("lastChatCreatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        if self.limit is not None:
            out["limit"] = self.limit
        if self.last_chat_created_at is not None:
            out["lastChatCreatedAt"] = self.last_chat_created_at
        return out


@dataclass(kw_only=True)
class QueryChatResponse:
    processed: int | None = None
    data: list[dict[str, Any]] | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "QueryChatResponse":
        d = d if isinstance(d, dict) else {}
        return cls(
            processed=d.get("processed"),
            data=d.get("data"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.processed is not None:
            out["processed"] = self.processed
        if self.data is not None:
            out["data"] = self.data
        return out


@dataclass(kw_only=True)
class ReadChatRequest:
    chat_ids: list[str] | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "ReadChatRequest":
        d = d if isinstance(d, dict) else {}
        return cls(
            chat_ids=d.get("chatIds"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.chat_ids is not None:
            out["chatIds"] = self.chat_ids
        return out


@dataclass(kw_only=True)
class ReadChatResponse:
    processed: int | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "ReadChatResponse":
        d = d if isinstance(d, dict) else {}
        return cls(
            processed=d.get("processed"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.processed is not None:
            out["processed"] = self.processed
        return out


@dataclass(kw_only=True)
class BlockUserRequest:
    user_id: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "BlockUserRequest":
        d = d if isinstance(d, dict) else {}
        return cls(
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out


@dataclass(kw_only=True)
class BlockUserResponse:
    processed: int | None = None
    user_id: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "BlockUserResponse":
        d = d if isinstance(d, dict) else {}
        return cls(
            processed=d.get("processed"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.processed is not None:
            out["processed"] = self.processed
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out


@dataclass(kw_only=True)
class UnblockUserRequest:
    user_id: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "UnblockUserRequest":
        d = d if isinstance(d, dict) else {}
        return cls(
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out


@dataclass(kw_only=True)
class UnblockUserResponse:
    processed: int | None = None
    user_id: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "UnblockUserResponse":
        d = d if isinstance(d, dict) else {}
        return cls(
            processed=d.get("processed"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.processed is not None:
            out["processed"] = self.processed
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out


@dataclass(kw_only=True)
class QuerySystemMessageRequest:
    unread_only: bool | None = None
    start_created_at: int | None = None
    end_created_at: int | None = None
    category: str | None = None
    offset: int | None = None
    limit: int | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "QuerySystemMessageRequest":
        d = d if isinstance(d, dict) else {}
        return cls(
            unread_only=d.get("unreadOnly"),
            start_created_at=d.get("startCreatedAt"),
            end_created_at=d.get("endCreatedAt"),
            category=d.get("category"),
            offset=d.get("offset"),
            limit=d.get("limit"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.unread_only is not None:
            out["unreadOnly"] = self.unread_only
        if self.start_created_at is not None:
            out["startCreatedAt"] = self.start_created_at
        if self.end_created_at is not None:
            out["endCreatedAt"] = self.end_created_at
        if self.category is not None:
            out["category"] = self.category
        if self.offset is not None:
            out["offset"] = self.offset
        if self.limit is not None:
            out["limit"] = self.limit
        return out


@dataclass(kw_only=True)
class QuerySystemMessageResponse:
    data: list[dict[str, Any]] | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "QuerySystemMessageResponse":
        d = d if isinstance(d, dict) else {}
        return cls(
            data=d.get("data"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = self.data
        return out


@dataclass(kw_only=True)
class UpdateSystemMessagesRequest:
    data: list[dict[str, Any]] | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "UpdateSystemMessagesRequest":
        d = d if isinstance(d, dict) else {}
        return cls(
            data=d.get("data"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = self.data
        return out


@dataclass(kw_only=True)
class UpdateSystemMessagesResponse:
    processed: int | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "UpdateSystemMessagesResponse":
        d = d if isinstance(d, dict) else {}
        return cls(
            processed=d.get("processed"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.processed is not None:
            out["processed"] = self.processed
        return out


@dataclass(kw_only=True)
class DeleteSystemMessagesRequest:
    message_ids: list[str] | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "DeleteSystemMessagesRequest":
        d = d if isinstance(d, dict) else {}
        return cls(
            message_ids=d.get("messageIds"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.message_ids is not None:
            out["messageIds"] = self.message_ids
        return out


@dataclass(kw_only=True)
class DeleteSystemMessagesResponse:
    processed: int | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "DeleteSystemMessagesResponse":
        d = d if isinstance(d, dict) else {}
        return cls(
            processed=d.get("processed"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.processed is not None:
            out["processed"] = self.processed
        return out


@dataclass(kw_only=True)
class GetSystemMessageStatsRequest:
    pass

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "GetSystemMessageStatsRequest":
        return cls()

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        return out


@dataclass(kw_only=True)
class GetSystemMessageStatsResponse:
    oldest_unread: int | None = None
    unread: int | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "GetSystemMessageStatsResponse":
        d = d if isinstance(d, dict) else {}
        return cls(
            oldest_unread=d.get("oldestUnread"),
            unread=d.get("unread"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.oldest_unread is not None:
            out["oldestUnread"] = self.oldest_unread
        if self.unread is not None:
            out["unread"] = self.unread
        return out


@dataclass(kw_only=True)
class UpdateTopicRequest:
    topic_id: str | None = None
    name: str | None = None
    is_joinable: bool | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "UpdateTopicRequest":
        d = d if isinstance(d, dict) else {}
        return cls(
            topic_id=d.get("topicId"),
            name=d.get("name"),
            is_joinable=d.get("isJoinable"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        if self.name is not None:
            out["name"] = self.name
        if self.is_joinable is not None:
            out["isJoinable"] = self.is_joinable
        return out


@dataclass(kw_only=True)
class UpdateTopicResponse:
    processed: int | None = None
    topic_id: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "UpdateTopicResponse":
        d = d if isinstance(d, dict) else {}
        return cls(
            processed=d.get("processed"),
            topic_id=d.get("topicId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.processed is not None:
            out["processed"] = self.processed
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        return out


@dataclass(kw_only=True)
class AddUserToTopicRequest:
    topic_id: str | None = None
    user_id: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "AddUserToTopicRequest":
        d = d if isinstance(d, dict) else {}
        return cls(
            topic_id=d.get("topicId"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out


@dataclass(kw_only=True)
class AddUserToTopicResponse:
    processed: int | None = None
    topic_id: str | None = None
    user_id: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "AddUserToTopicResponse":
        d = d if isinstance(d, dict) else {}
        return cls(
            processed=d.get("processed"),
            topic_id=d.get("topicId"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.processed is not None:
            out["processed"] = self.processed
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out


@dataclass(kw_only=True)
class RemoveUserFromTopicRequest:
    topic_id: str | None = None
    user_id: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "RemoveUserFromTopicRequest":
        d = d if isinstance(d, dict) else {}
        return cls(
            topic_id=d.get("topicId"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out


@dataclass(kw_only=True)
class RemoveUserFromTopicResponse:
    processed: int | None = None
    topic_id: str | None = None
    user_id: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "RemoveUserFromTopicResponse":
        d = d if isinstance(d, dict) else {}
        return cls(
            processed=d.get("processed"),
            topic_id=d.get("topicId"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.processed is not None:
            out["processed"] = self.processed
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out


@dataclass(kw_only=True)
class QueryPublicGroupTopicRequest:
    namespace: str | None = None
    keyword: str | None = None
    offset: int | None = None
    limit: int | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "QueryPublicGroupTopicRequest":
        d = d if isinstance(d, dict) else {}
        return cls(
            namespace=d.get("namespace"),
            keyword=d.get("keyword"),
            offset=d.get("offset"),
            limit=d.get("limit"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.keyword is not None:
            out["keyword"] = self.keyword
        if self.offset is not None:
            out["offset"] = self.offset
        if self.limit is not None:
            out["limit"] = self.limit
        return out


@dataclass(kw_only=True)
class QueryPublicGroupTopicResponse:
    processed: int | None = None
    data: list[dict[str, Any]] | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "QueryPublicGroupTopicResponse":
        d = d if isinstance(d, dict) else {}
        return cls(
            processed=d.get("processed"),
            data=d.get("data"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.processed is not None:
            out["processed"] = self.processed
        if self.data is not None:
            out["data"] = self.data
        return out


@dataclass(kw_only=True)
class SyncSystemMessageRequest:
    pass

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "SyncSystemMessageRequest":
        return cls()

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        return out


@dataclass(kw_only=True)
class SyncSystemMessageResponse:
    processed: int | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "SyncSystemMessageResponse":
        d = d if isinstance(d, dict) else {}
        return cls(
            processed=d.get("processed"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.processed is not None:
            out["processed"] = self.processed
        return out


@dataclass(kw_only=True)
class DisconnectRequest:
    pass

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "DisconnectRequest":
        return cls()

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        return out


@dataclass(kw_only=True)
class DisconnectResponse:
    pass

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "DisconnectResponse":
        return cls()

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        return out


@dataclass(kw_only=True)
class ConnectedNotif:
    session_id: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "ConnectedNotif":
        d = d if isinstance(d, dict) else {}
        return cls(
            session_id=d.get("sessionId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.session_id is not None:
            out["sessionId"] = self.session_id
        return out


@dataclass(kw_only=True)
class DisconnectedNotif:
    pass

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "DisconnectedNotif":
        return cls()

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        return out


@dataclass(kw_only=True)
class AddedToTopicNotif:
    type_: str | None = None
    name: str | None = None
    topic_id: str | None = None
    sender_id: str | None = None
    is_channel: bool | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "AddedToTopicNotif":
        d = d if isinstance(d, dict) else {}
        return cls(
            type_=d.get("type"),
            name=d.get("name"),
            topic_id=d.get("topicId"),
            sender_id=d.get("senderId"),
            is_channel=d.get("isChannel"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.type_ is not None:
            out["type"] = self.type_
        if self.name is not None:
            out["name"] = self.name
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        if self.sender_id is not None:
            out["senderId"] = self.sender_id
        if self.is_channel is not None:
            out["isChannel"] = self.is_channel
        return out


@dataclass(kw_only=True)
class RemovedFromTopicNotif:
    type_: str | None = None
    name: str | None = None
    topic_id: str | None = None
    sender_id: str | None = None
    is_channel: bool | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "RemovedFromTopicNotif":
        d = d if isinstance(d, dict) else {}
        return cls(
            type_=d.get("type"),
            name=d.get("name"),
            topic_id=d.get("topicId"),
            sender_id=d.get("senderId"),
            is_channel=d.get("isChannel"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.type_ is not None:
            out["type"] = self.type_
        if self.name is not None:
            out["name"] = self.name
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        if self.sender_id is not None:
            out["senderId"] = self.sender_id
        if self.is_channel is not None:
            out["isChannel"] = self.is_channel
        return out


@dataclass(kw_only=True)
class TopicDeletedNotif:
    name: str | None = None
    topic_id: str | None = None
    sender_id: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "TopicDeletedNotif":
        d = d if isinstance(d, dict) else {}
        return cls(
            name=d.get("name"),
            topic_id=d.get("topicId"),
            sender_id=d.get("senderId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.name is not None:
            out["name"] = self.name
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        if self.sender_id is not None:
            out["senderId"] = self.sender_id
        return out


@dataclass(kw_only=True)
class NewChatNotif:
    chat_id: str | None = None
    message: str | None = None
    topic_id: str | None = None
    from_: str | None = None
    created_at: int | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "NewChatNotif":
        d = d if isinstance(d, dict) else {}
        return cls(
            chat_id=d.get("chatId"),
            message=d.get("message"),
            topic_id=d.get("topicId"),
            from_=d.get("from"),
            created_at=d.get("createdAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.chat_id is not None:
            out["chatId"] = self.chat_id
        if self.message is not None:
            out["message"] = self.message
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        if self.from_ is not None:
            out["from"] = self.from_
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        return out


@dataclass(kw_only=True)
class ReadChatNotif:
    read_chat: list[dict[str, Any]] | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "ReadChatNotif":
        d = d if isinstance(d, dict) else {}
        return cls(
            read_chat=d.get("readChat"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.read_chat is not None:
            out["readChat"] = self.read_chat
        return out


@dataclass(kw_only=True)
class BanChatNotif:
    user_id: str | None = None
    namespace: str | None = None
    ban: str | None = None
    end_date: str | None = None
    reason: str | None = None
    enable: bool | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "BanChatNotif":
        d = d if isinstance(d, dict) else {}
        return cls(
            user_id=d.get("userId"),
            namespace=d.get("namespace"),
            ban=d.get("ban"),
            end_date=d.get("endDate"),
            reason=d.get("reason"),
            enable=d.get("enable"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.user_id is not None:
            out["userId"] = self.user_id
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.ban is not None:
            out["ban"] = self.ban
        if self.end_date is not None:
            out["endDate"] = self.end_date
        if self.reason is not None:
            out["reason"] = self.reason
        if self.enable is not None:
            out["enable"] = self.enable
        return out


@dataclass(kw_only=True)
class UnbanChatNotif:
    user_id: str | None = None
    namespace: str | None = None
    ban: str | None = None
    end_date: str | None = None
    reason: str | None = None
    enable: bool | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "UnbanChatNotif":
        d = d if isinstance(d, dict) else {}
        return cls(
            user_id=d.get("userId"),
            namespace=d.get("namespace"),
            ban=d.get("ban"),
            end_date=d.get("endDate"),
            reason=d.get("reason"),
            enable=d.get("enable"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.user_id is not None:
            out["userId"] = self.user_id
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.ban is not None:
            out["ban"] = self.ban
        if self.end_date is not None:
            out["endDate"] = self.end_date
        if self.reason is not None:
            out["reason"] = self.reason
        if self.enable is not None:
            out["enable"] = self.enable
        return out


@dataclass(kw_only=True)
class TopicBanChatNotif:
    user_id: str | None = None
    topic_id: str | None = None
    enable: bool | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "TopicBanChatNotif":
        d = d if isinstance(d, dict) else {}
        return cls(
            user_id=d.get("userId"),
            topic_id=d.get("topicId"),
            enable=d.get("enable"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.user_id is not None:
            out["userId"] = self.user_id
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        if self.enable is not None:
            out["enable"] = self.enable
        return out


@dataclass(kw_only=True)
class TopicUnbanChatNotif:
    user_id: str | None = None
    topic_id: str | None = None
    enable: bool | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "TopicUnbanChatNotif":
        d = d if isinstance(d, dict) else {}
        return cls(
            user_id=d.get("userId"),
            topic_id=d.get("topicId"),
            enable=d.get("enable"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.user_id is not None:
            out["userId"] = self.user_id
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        if self.enable is not None:
            out["enable"] = self.enable
        return out


@dataclass(kw_only=True)
class TopicUpdatedNotif:
    name: str | None = None
    topic_id: str | None = None
    sender_id: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "TopicUpdatedNotif":
        d = d if isinstance(d, dict) else {}
        return cls(
            name=d.get("name"),
            topic_id=d.get("topicId"),
            sender_id=d.get("senderId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.name is not None:
            out["name"] = self.name
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        if self.sender_id is not None:
            out["senderId"] = self.sender_id
        return out


@dataclass(kw_only=True)
class UserMutedNotif:
    topic_id: str | None = None
    remaining_time: int | None = None
    expired_at: int | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "UserMutedNotif":
        d = d if isinstance(d, dict) else {}
        return cls(
            topic_id=d.get("topicId"),
            remaining_time=d.get("remainingTime"),
            expired_at=d.get("expiredAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        if self.remaining_time is not None:
            out["remainingTime"] = self.remaining_time
        if self.expired_at is not None:
            out["expiredAt"] = self.expired_at
        return out


@dataclass(kw_only=True)
class UserUnmutedNotif:
    topic_id: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "UserUnmutedNotif":
        d = d if isinstance(d, dict) else {}
        return cls(
            topic_id=d.get("topicId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        return out


@dataclass(kw_only=True)
class NewSystemMessageNotif:
    message_id: str | None = None
    category: str | None = None
    message: str | None = None
    created_at: int | None = None
    expired_at: int | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "NewSystemMessageNotif":
        d = d if isinstance(d, dict) else {}
        return cls(
            message_id=d.get("messageId"),
            category=d.get("category"),
            message=d.get("message"),
            created_at=d.get("createdAt"),
            expired_at=d.get("expiredAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.message_id is not None:
            out["messageId"] = self.message_id
        if self.category is not None:
            out["category"] = self.category
        if self.message is not None:
            out["message"] = self.message
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.expired_at is not None:
            out["expiredAt"] = self.expired_at
        return out


@dataclass(kw_only=True)
class ServerShutdownNotif:
    pass

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "ServerShutdownNotif":
        return cls()

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        return out


__all__ = [
    "RefreshTokenRequest",
    "RefreshTokenResponse",
    "GetUserConfigRequest",
    "GetUserConfigResponse",
    "SetUserConfigRequest",
    "SetUserConfigResponse",
    "CreateTopicRequest",
    "CreateTopicResponse",
    "JoinTopicRequest",
    "JoinTopicResponse",
    "QuitTopicRequest",
    "QuitTopicResponse",
    "DeleteTopicRequest",
    "DeleteTopicResponse",
    "QueryGroupTopicRequest",
    "QueryGroupTopicResponse",
    "QueryPersonalTopicRequest",
    "QueryPersonalTopicResponse",
    "QueryTopicRequest",
    "QueryTopicResponse",
    "QueryTopicByIDRequest",
    "QueryTopicByIDResponse",
    "SendChatRequest",
    "SendChatResponse",
    "QueryChatRequest",
    "QueryChatResponse",
    "ReadChatRequest",
    "ReadChatResponse",
    "BlockUserRequest",
    "BlockUserResponse",
    "UnblockUserRequest",
    "UnblockUserResponse",
    "QuerySystemMessageRequest",
    "QuerySystemMessageResponse",
    "UpdateSystemMessagesRequest",
    "UpdateSystemMessagesResponse",
    "DeleteSystemMessagesRequest",
    "DeleteSystemMessagesResponse",
    "GetSystemMessageStatsRequest",
    "GetSystemMessageStatsResponse",
    "UpdateTopicRequest",
    "UpdateTopicResponse",
    "AddUserToTopicRequest",
    "AddUserToTopicResponse",
    "RemoveUserFromTopicRequest",
    "RemoveUserFromTopicResponse",
    "QueryPublicGroupTopicRequest",
    "QueryPublicGroupTopicResponse",
    "SyncSystemMessageRequest",
    "SyncSystemMessageResponse",
    "DisconnectRequest",
    "DisconnectResponse",
    "ConnectedNotif",
    "DisconnectedNotif",
    "AddedToTopicNotif",
    "RemovedFromTopicNotif",
    "TopicDeletedNotif",
    "NewChatNotif",
    "ReadChatNotif",
    "BanChatNotif",
    "UnbanChatNotif",
    "TopicBanChatNotif",
    "TopicUnbanChatNotif",
    "TopicUpdatedNotif",
    "UserMutedNotif",
    "UserUnmutedNotif",
    "NewSystemMessageNotif",
    "ServerShutdownNotif",
]
