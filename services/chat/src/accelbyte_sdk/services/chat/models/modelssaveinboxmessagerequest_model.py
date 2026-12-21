# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsSaveInboxMessageRequest:
    """Request to create or save an inbox message for delivery."""

    category: str | None = None
    """Inbox category the message belongs to."""
    expired_at: int
    """Unix timestamp (milliseconds) when the message expires."""
    message: dict[str, Any]
    """Message content object."""
    scope: str
    """Delivery scope of the message."""
    status: str
    """Current status of the message."""
    user_ids: list[str]
    """List of user IDs to receive the message."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsSaveInboxMessageRequest":
        return cls(
            category=d.get("category"),
            expired_at=d.get("expiredAt"),
            message=d.get("message"),
            scope=d.get("scope"),
            status=d.get("status"),
            user_ids=d.get("userIds", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.category is not None:
            out["category"] = self.category
        if self.expired_at is not None:
            out["expiredAt"] = self.expired_at
        if self.message is not None:
            out["message"] = self.message
        if self.scope is not None:
            out["scope"] = self.scope
        if self.status is not None:
            out["status"] = self.status
        if self.user_ids is not None:
            out["userIds"] = self.user_ids
        return out
