# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsUpdateInboxMessageRequest:
    """Request to update an existing inbox message."""

    expired_at: int
    """Updated Unix timestamp (milliseconds) when the message expires."""
    message: dict[str, Any]
    """Updated message content object."""
    scope: str
    """Updated delivery scope of the message."""
    user_ids: list[str]
    """Updated list of user IDs to receive the message."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUpdateInboxMessageRequest":
        return cls(
            expired_at=d.get("expiredAt"),
            message=d.get("message"),
            scope=d.get("scope"),
            user_ids=d.get("userIds", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.expired_at is not None:
            out["expiredAt"] = self.expired_at
        if self.message is not None:
            out["message"] = self.message
        if self.scope is not None:
            out["scope"] = self.scope
        if self.user_ids is not None:
            out["userIds"] = self.user_ids
        return out
