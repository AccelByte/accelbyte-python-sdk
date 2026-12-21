# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsChatSnapshotMessage:
    """A single message entry within a chat snapshot."""

    chat_id: str
    """Unique identifier for the chat message."""
    created_at: int
    """Message creation timestamp. Format: ISO 8601."""
    message: str
    """Text content of the chat message."""
    sender_id: str
    """Unique identifier of the user who sent the message."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsChatSnapshotMessage":
        return cls(
            chat_id=d.get("chatId"),
            created_at=d.get("createdAt"),
            message=d.get("message"),
            sender_id=d.get("senderId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.chat_id is not None:
            out["chatId"] = self.chat_id
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.message is not None:
            out["message"] = self.message
        if self.sender_id is not None:
            out["senderId"] = self.sender_id
        return out
