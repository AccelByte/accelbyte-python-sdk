# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsMessageRequest:
    """Request to send a chat message to a topic."""

    message: str
    """Text content of the chat message."""
    timestamp: int | None = None
    """Message creation Unix timestamp in milliseconds."""
    topic_id: str | None = None
    """Unique identifier of the topic to send the message to."""
    topic_type: str | None = None
    """Topic type."""
    user_id: str | None = None
    """AccelByte user ID of the message sender."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsMessageRequest":
        return cls(
            message=d.get("message"),
            timestamp=d.get("timestamp"),
            topic_id=d.get("topicId"),
            topic_type=d.get("topicType"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.message is not None:
            out["message"] = self.message
        if self.timestamp is not None:
            out["timestamp"] = self.timestamp
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        if self.topic_type is not None:
            out["topicType"] = self.topic_type
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
