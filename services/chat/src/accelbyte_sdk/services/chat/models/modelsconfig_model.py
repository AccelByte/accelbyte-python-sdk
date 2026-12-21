# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsConfig:
    """Chat service configuration for a namespace."""

    chat_rate_limit_burst: int
    """Maximum chat messages in a burst before rate limiting applies."""
    chat_rate_limit_duration: int
    """Duration of the chat rate limit window in milliseconds."""
    concurrent_users_limit: int
    """Maximum concurrent users in the namespace."""
    enable_manual_topic_creation: bool | None = None
    """Whether users can manually create topics in this namespace."""
    enable_profanity_filter: bool
    """Whether the profanity filter is active for this namespace."""
    filter_app_name: str
    """Name of the external profanity filter application."""
    filter_param: str
    """Configuration parameter passed to the external profanity filter."""
    filter_type: str
    """Profanity filter type."""
    general_rate_limit_burst: int
    """Maximum general requests in a burst before rate limiting applies."""
    general_rate_limit_duration: int
    """Duration of the general rate limit window in milliseconds."""
    namespace: str
    """Namespace the configuration belongs to."""
    shard_capacity_limit: int
    """Maximum user capacity per shard."""
    shard_default_limit: int
    """Default number of shards created per topic."""
    shard_hard_limit: int
    """Maximum shards per topic."""
    spam_chat_burst: int
    """Maximum messages a user may send before spam detection triggers."""
    spam_chat_duration: int
    """Duration of the spam detection window in milliseconds."""
    spam_mute_duration: int
    """Duration in milliseconds the service mutes a user after detecting spam."""
    default_dictionary_loaded: bool | None = None
    """Whether the service has loaded the default profanity dictionary for this namespace."""
    enable_clan_chat: bool | None = None
    """Whether clan chat is active for this namespace."""
    enable_pm_send_platform_id: bool | None = None
    """Whether the platform ID accompanies outgoing private messages."""
    max_chat_message_length: int | None = None
    """Maximum characters per chat message."""
    max_chat_metadata_size: int | None = None
    use_default_dictionary: bool | None = None
    """Whether the service uses the default profanity dictionary."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsConfig":
        return cls(
            chat_rate_limit_burst=d.get("ChatRateLimitBurst"),
            chat_rate_limit_duration=d.get("ChatRateLimitDuration"),
            concurrent_users_limit=d.get("ConcurrentUsersLimit"),
            enable_manual_topic_creation=d.get("EnableManualTopicCreation"),
            enable_profanity_filter=d.get("EnableProfanityFilter"),
            filter_app_name=d.get("FilterAppName"),
            filter_param=d.get("FilterParam"),
            filter_type=d.get("FilterType"),
            general_rate_limit_burst=d.get("GeneralRateLimitBurst"),
            general_rate_limit_duration=d.get("GeneralRateLimitDuration"),
            namespace=d.get("Namespace"),
            shard_capacity_limit=d.get("ShardCapacityLimit"),
            shard_default_limit=d.get("ShardDefaultLimit"),
            shard_hard_limit=d.get("ShardHardLimit"),
            spam_chat_burst=d.get("SpamChatBurst"),
            spam_chat_duration=d.get("SpamChatDuration"),
            spam_mute_duration=d.get("SpamMuteDuration"),
            default_dictionary_loaded=d.get("defaultDictionaryLoaded"),
            enable_clan_chat=d.get("enableClanChat"),
            enable_pm_send_platform_id=d.get("enablePmSendPlatformId"),
            max_chat_message_length=d.get("maxChatMessageLength"),
            max_chat_metadata_size=d.get("maxChatMetadataSize"),
            use_default_dictionary=d.get("useDefaultDictionary"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.chat_rate_limit_burst is not None:
            out["ChatRateLimitBurst"] = self.chat_rate_limit_burst
        if self.chat_rate_limit_duration is not None:
            out["ChatRateLimitDuration"] = self.chat_rate_limit_duration
        if self.concurrent_users_limit is not None:
            out["ConcurrentUsersLimit"] = self.concurrent_users_limit
        if self.enable_manual_topic_creation is not None:
            out["EnableManualTopicCreation"] = self.enable_manual_topic_creation
        if self.enable_profanity_filter is not None:
            out["EnableProfanityFilter"] = self.enable_profanity_filter
        if self.filter_app_name is not None:
            out["FilterAppName"] = self.filter_app_name
        if self.filter_param is not None:
            out["FilterParam"] = self.filter_param
        if self.filter_type is not None:
            out["FilterType"] = self.filter_type
        if self.general_rate_limit_burst is not None:
            out["GeneralRateLimitBurst"] = self.general_rate_limit_burst
        if self.general_rate_limit_duration is not None:
            out["GeneralRateLimitDuration"] = self.general_rate_limit_duration
        if self.namespace is not None:
            out["Namespace"] = self.namespace
        if self.shard_capacity_limit is not None:
            out["ShardCapacityLimit"] = self.shard_capacity_limit
        if self.shard_default_limit is not None:
            out["ShardDefaultLimit"] = self.shard_default_limit
        if self.shard_hard_limit is not None:
            out["ShardHardLimit"] = self.shard_hard_limit
        if self.spam_chat_burst is not None:
            out["SpamChatBurst"] = self.spam_chat_burst
        if self.spam_chat_duration is not None:
            out["SpamChatDuration"] = self.spam_chat_duration
        if self.spam_mute_duration is not None:
            out["SpamMuteDuration"] = self.spam_mute_duration
        if self.default_dictionary_loaded is not None:
            out["defaultDictionaryLoaded"] = self.default_dictionary_loaded
        if self.enable_clan_chat is not None:
            out["enableClanChat"] = self.enable_clan_chat
        if self.enable_pm_send_platform_id is not None:
            out["enablePmSendPlatformId"] = self.enable_pm_send_platform_id
        if self.max_chat_message_length is not None:
            out["maxChatMessageLength"] = self.max_chat_message_length
        if self.max_chat_metadata_size is not None:
            out["maxChatMetadataSize"] = self.max_chat_metadata_size
        if self.use_default_dictionary is not None:
            out["useDefaultDictionary"] = self.use_default_dictionary
        return out
