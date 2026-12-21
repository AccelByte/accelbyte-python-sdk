# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsTopicLogItem:
    """A single entry in the topic message log."""

    created_at: int
    """Log entry creation timestamp. Format: ISO 8601."""
    id_: str
    """Unique identifier for the log entry."""
    message: str
    """Text content of the logged message."""
    sender_id: str
    """Unique identifier of the user who sent the message."""
    topic_id: str
    """Unique identifier of the topic this log entry belongs to."""
    type_: str
    """Log entry type."""
    user_id: str
    """AccelByte user ID associated with this log entry."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsTopicLogItem":
        return cls(
            created_at=d.get("createdAt"),
            id_=d.get("id"),
            message=d.get("message"),
            sender_id=d.get("senderId"),
            topic_id=d.get("topicId"),
            type_=d.get("type"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.id_ is not None:
            out["id"] = self.id_
        if self.message is not None:
            out["message"] = self.message
        if self.sender_id is not None:
            out["senderId"] = self.sender_id
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        if self.type_ is not None:
            out["type"] = self.type_
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
