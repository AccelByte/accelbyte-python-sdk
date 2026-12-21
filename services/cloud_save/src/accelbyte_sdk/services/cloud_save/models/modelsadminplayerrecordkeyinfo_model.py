# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsAdminPlayerRecordKeyInfo:
    """Player record key and owner user ID."""

    key: str
    """Unique key identifying the player record."""
    user_id: str
    """User ID who owns the record"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsAdminPlayerRecordKeyInfo":
        return cls(
            key=d.get("key"),
            user_id=d.get("user_id"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.key is not None:
            out["key"] = self.key
        if self.user_id is not None:
            out["user_id"] = self.user_id
        return out
