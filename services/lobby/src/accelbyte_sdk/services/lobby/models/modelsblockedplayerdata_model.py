# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsBlockedPlayerData:
    """Record of a player that the current user has blocked."""

    blocked_at: str
    """Timestamp when the block took effect. Format: ISO 8601."""
    blocked_user_id: str
    """AccelByte user ID of the blocked player."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsBlockedPlayerData":
        return cls(
            blocked_at=d.get("blockedAt"),
            blocked_user_id=d.get("blockedUserId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.blocked_at is not None:
            out["blockedAt"] = self.blocked_at
        if self.blocked_user_id is not None:
            out["blockedUserId"] = self.blocked_user_id
        return out
