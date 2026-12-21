# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class StatItemValue:
    """Current snapshot of a user's stat item value."""

    created_at: str | None = None
    """Timestamp when the system created the stat item. Format: ISO 8601 (RFC 3339)."""
    updated_at: str | None = None
    """Timestamp when the stat item was last updated. Format: ISO 8601 (RFC 3339)."""
    user_id: str | None = None
    """AccelByte user ID who owns this stat item."""
    value: float | None = None
    """The user's current stat item value."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "StatItemValue":
        return cls(
            created_at=d.get("createdAt"),
            updated_at=d.get("updatedAt"),
            user_id=d.get("userId"),
            value=d.get("value"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        if self.value is not None:
            out["value"] = self.value
        return out
