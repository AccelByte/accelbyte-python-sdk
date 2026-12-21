# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsListBlockedPlayerRequest:
    """Request to block players in a single operation."""

    list_blocked_user_id: list[str]
    """AccelByte user IDs of the players to block."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsListBlockedPlayerRequest":
        return cls(
            list_blocked_user_id=d.get("listBlockedUserId", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.list_blocked_user_id is not None:
            out["listBlockedUserId"] = self.list_blocked_user_id
        return out
