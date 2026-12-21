# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsPublicConfigResponse:
    """Publicly accessible chat configuration for a namespace."""

    chat_rate_limit_burst: int
    """Maximum chat messages in a burst before rate limiting applies."""
    chat_rate_limit_duration: int
    """Duration of the chat rate limit window in milliseconds."""
    enable_pm_send_platform_id: bool | None = None
    """Whether the platform ID accompanies outgoing private messages."""
    general_rate_limit_burst: int
    """Maximum general requests in a burst before rate limiting applies."""
    general_rate_limit_duration: int
    """Duration of the general rate limit window in milliseconds."""
    max_chat_message_length: int
    """Maximum characters per chat message."""
    max_chat_metadata_size: int | None = None
    spam_chat_burst: int
    """Maximum messages a user may send before spam detection triggers."""
    spam_chat_duration: int
    """Duration of the spam detection window in milliseconds."""
    spam_mute_duration: int
    """Duration in milliseconds the service mutes a user after detecting spam."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsPublicConfigResponse":
        return cls(
            chat_rate_limit_burst=d.get("chatRateLimitBurst"),
            chat_rate_limit_duration=d.get("chatRateLimitDuration"),
            enable_pm_send_platform_id=d.get("enablePmSendPlatformId"),
            general_rate_limit_burst=d.get("generalRateLimitBurst"),
            general_rate_limit_duration=d.get("generalRateLimitDuration"),
            max_chat_message_length=d.get("maxChatMessageLength"),
            max_chat_metadata_size=d.get("maxChatMetadataSize"),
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
        if self.enable_pm_send_platform_id is not None:
            out["enablePmSendPlatformId"] = self.enable_pm_send_platform_id
        if self.general_rate_limit_burst is not None:
            out["generalRateLimitBurst"] = self.general_rate_limit_burst
        if self.general_rate_limit_duration is not None:
            out["generalRateLimitDuration"] = self.general_rate_limit_duration
        if self.max_chat_message_length is not None:
            out["maxChatMessageLength"] = self.max_chat_message_length
        if self.max_chat_metadata_size is not None:
            out["maxChatMetadataSize"] = self.max_chat_metadata_size
        if self.spam_chat_burst is not None:
            out["spamChatBurst"] = self.spam_chat_burst
        if self.spam_chat_duration is not None:
            out["spamChatDuration"] = self.spam_chat_duration
        if self.spam_mute_duration is not None:
            out["spamMuteDuration"] = self.spam_mute_duration
        return out
