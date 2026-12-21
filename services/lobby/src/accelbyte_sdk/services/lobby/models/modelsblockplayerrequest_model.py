# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsBlockPlayerRequest:
    """Request to block a player by user ID."""

    blocked_user_id: str
    """AccelByte user ID of the player to block."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsBlockPlayerRequest":
        return cls(
            blocked_user_id=d.get("blockedUserId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.blocked_user_id is not None:
            out["blockedUserId"] = self.blocked_user_id
        return out
