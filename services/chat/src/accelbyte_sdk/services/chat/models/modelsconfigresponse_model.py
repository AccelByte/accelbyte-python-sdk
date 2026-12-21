# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsConfigResponse:
    """Chat service configuration for a namespace."""

    chat_rate_limit_burst: int | None = None
    """Maximum chat messages in a burst before rate limiting applies."""
    chat_rate_limit_duration: int | None = None
    """Duration of the chat rate limit window in milliseconds."""
    concurrent_users_limit: int | None = None
    """Maximum concurrent users in the namespace."""
    enable_clan_chat: bool | None = None
    """Whether clan chat is active for this namespace."""
    enable_manual_topic_creation: bool | None = None
    """Whether users can manually create topics in this namespace."""
    enable_pm_send_platform_id: bool | None = None
    """Whether the platform ID accompanies outgoing private messages."""
    enable_profanity_filter: bool | None = None
    """Whether the profanity filter is active for this namespace."""
    filter_app_name: str | None = None
    """Name of the external profanity filter application."""
    filter_param: str | None = None
    """Configuration parameter passed to the external profanity filter."""
    filter_type: str | None = None
    """Profanity filter type."""
    general_rate_limit_burst: int | None = None
    """Maximum general requests in a burst before rate limiting applies."""
    general_rate_limit_duration: int | None = None
    """Duration of the general rate limit window in milliseconds."""
    max_chat_message_length: int | None = None
    """Maximum characters per chat message."""
    max_chat_metadata_size: int | None = None
    shard_capacity_limit: int | None = None
    """Maximum user capacity per shard."""
    shard_default_limit: int | None = None
    """Default number of shards created per topic."""
    shard_hard_limit: int | None = None
    """Maximum shards per topic."""
    spam_chat_burst: int | None = None
    """Maximum messages a user may send before spam detection triggers."""
    spam_chat_duration: int | None = None
    """Duration of the spam detection window in milliseconds."""
    spam_mute_duration: int | None = None
    """Duration in milliseconds the service mutes a user after detecting spam."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsConfigResponse":
        return cls(
            chat_rate_limit_burst=d.get("chatRateLimitBurst"),
            chat_rate_limit_duration=d.get("chatRateLimitDuration"),
            concurrent_users_limit=d.get("concurrentUsersLimit"),
            enable_clan_chat=d.get("enableClanChat"),
            enable_manual_topic_creation=d.get("enableManualTopicCreation"),
            enable_pm_send_platform_id=d.get("enablePmSendPlatformId"),
            enable_profanity_filter=d.get("enableProfanityFilter"),
            filter_app_name=d.get("filterAppName"),
            filter_param=d.get("filterParam"),
            filter_type=d.get("filterType"),
            general_rate_limit_burst=d.get("generalRateLimitBurst"),
            general_rate_limit_duration=d.get("generalRateLimitDuration"),
            max_chat_message_length=d.get("maxChatMessageLength"),
            max_chat_metadata_size=d.get("maxChatMetadataSize"),
            shard_capacity_limit=d.get("shardCapacityLimit"),
            shard_default_limit=d.get("shardDefaultLimit"),
            shard_hard_limit=d.get("shardHardLimit"),
            spam_chat_burst=d.get("spamChatBurst"),
            spam_chat_duration=d.get("spamChatDuration"),
            spam_mute_duration=d.get("spamMuteDuration"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.chat_rate_limit_burst is not None:
            out["chatRateLimitBurst"] = self.chat_rate_limit_burst
        if self.chat_rate_limit_duration is not None:
            out["chatRateLimitDuration"] = self.chat_rate_limit_duration
        if self.concurrent_users_limit is not None:
            out["concurrentUsersLimit"] = self.concurrent_users_limit
        if self.enable_clan_chat is not None:
            out["enableClanChat"] = self.enable_clan_chat
        if self.enable_manual_topic_creation is not None:
            out["enableManualTopicCreation"] = self.enable_manual_topic_creation
        if self.enable_pm_send_platform_id is not None:
            out["enablePmSendPlatformId"] = self.enable_pm_send_platform_id
        if self.enable_profanity_filter is not None:
            out["enableProfanityFilter"] = self.enable_profanity_filter
        if self.filter_app_name is not None:
            out["filterAppName"] = self.filter_app_name
        if self.filter_param is not None:
            out["filterParam"] = self.filter_param
        if self.filter_type is not None:
            out["filterType"] = self.filter_type
        if self.general_rate_limit_burst is not None:
            out["generalRateLimitBurst"] = self.general_rate_limit_burst
        if self.general_rate_limit_duration is not None:
            out["generalRateLimitDuration"] = self.general_rate_limit_duration
        if self.max_chat_message_length is not None:
            out["maxChatMessageLength"] = self.max_chat_message_length
        if self.max_chat_metadata_size is not None:
            out["maxChatMetadataSize"] = self.max_chat_metadata_size
        if self.shard_capacity_limit is not None:
            out["shardCapacityLimit"] = self.shard_capacity_limit
        if self.shard_default_limit is not None:
            out["shardDefaultLimit"] = self.shard_default_limit
        if self.shard_hard_limit is not None:
            out["shardHardLimit"] = self.shard_hard_limit
        if self.spam_chat_burst is not None:
            out["spamChatBurst"] = self.spam_chat_burst
        if self.spam_chat_duration is not None:
            out["spamChatDuration"] = self.spam_chat_duration
        if self.spam_mute_duration is not None:
            out["spamMuteDuration"] = self.spam_mute_duration
        return out
