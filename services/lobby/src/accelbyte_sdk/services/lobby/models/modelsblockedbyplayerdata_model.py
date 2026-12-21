# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsBlockedByPlayerData:
    """Record of a player who has blocked the current user."""

    blocked_at: str
    """Timestamp when the block took effect. Format: ISO 8601."""
    user_id: str
    """AccelByte user ID of the player who blocked the current user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsBlockedByPlayerData":
        return cls(
            blocked_at=d.get("blockedAt"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.blocked_at is not None:
            out["blockedAt"] = self.blocked_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
