# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsListUnblockPlayerRequest:
    """Request to unblock players in a single operation."""

    list_unblock_user_id: list[str]
    """AccelByte user IDs of the players to unblock."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsListUnblockPlayerRequest":
        return cls(
            list_unblock_user_id=d.get("listUnblockUserId", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.list_unblock_user_id is not None:
            out["listUnblockUserId"] = self.list_unblock_user_id
        return out
