# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsGetInboxMessagesResponseData:
    """A single inbox message record."""

    category: str | None = None
    """Inbox category the message belongs to."""
    created_at: int
    """Message creation timestamp. Format: ISO 8601."""
    expired_at: int
    """Timestamp when the message expires. Format: ISO 8601."""
    id_: str
    """Unique identifier for the inbox message."""
    message: dict[str, Any] | None = None
    """Message content object."""
    scope: str
    """Scope of the message delivery."""
    sender_id: str
    """Unique identifier of the user or system that sent the message."""
    status: str
    """Delivery status of the inbox message."""
    updated_at: int
    """Timestamp when the message was last updated. Format: ISO 8601."""
    user_ids: list[str] | None = None
    """List of user IDs targeted by this message."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGetInboxMessagesResponseData":
        return cls(
            category=d.get("category"),
            created_at=d.get("createdAt"),
            expired_at=d.get("expiredAt"),
            id_=d.get("id"),
            message=d.get("message"),
            scope=d.get("scope"),
            sender_id=d.get("senderId"),
            status=d.get("status"),
            updated_at=d.get("updatedAt"),
            user_ids=d.get("userIds", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.category is not None:
            out["category"] = self.category
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.expired_at is not None:
            out["expiredAt"] = self.expired_at
        if self.id_ is not None:
            out["id"] = self.id_
        if self.message is not None:
            out["message"] = self.message
        if self.scope is not None:
            out["scope"] = self.scope
        if self.sender_id is not None:
            out["senderId"] = self.sender_id
        if self.status is not None:
            out["status"] = self.status
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_ids is not None:
            out["userIds"] = self.user_ids
        return out
