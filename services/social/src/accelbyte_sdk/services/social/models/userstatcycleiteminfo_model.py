# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class UserStatCycleItemInfo:
    """A user's stat item value within a specific stat cycle, including cycle metadata."""

    additional_data: dict[str, Any] | None = None
    """Custom metadata attached to this stat item."""
    created_at: str
    """Timestamp when the system created the stat cycle item. Format: ISO 8601 (RFC 3339)."""
    cycle_id: str
    """Unique identifier of the stat cycle this item belongs to."""
    cycle_name: str
    """Display name of the stat cycle."""
    cycle_version: int
    """Stat cycle version in effect at item creation."""
    namespace: str
    """Namespace the stat cycle item belongs to."""
    stat_code: str
    """The stat code this cycle item tracks."""
    stat_name: str
    """Human-readable name of the stat."""
    tags: list[str] | None = None
    """Tags associated with this stat for filtering or categorization."""
    updated_at: str
    """Timestamp when the stat cycle item was last updated. Format: ISO 8601 (RFC 3339)."""
    user_id: str
    """AccelByte user ID who owns this stat cycle item."""
    value: float
    """The user's accumulated stat value for this cycle."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "UserStatCycleItemInfo":
        return cls(
            additional_data=d.get("additionalData"),
            created_at=d.get("createdAt"),
            cycle_id=d.get("cycleId"),
            cycle_name=d.get("cycleName"),
            cycle_version=d.get("cycleVersion"),
            namespace=d.get("namespace"),
            stat_code=d.get("statCode"),
            stat_name=d.get("statName"),
            tags=d.get("tags", []),
            updated_at=d.get("updatedAt"),
            user_id=d.get("userId"),
            value=d.get("value"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.additional_data is not None:
            out["additionalData"] = self.additional_data
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.cycle_id is not None:
            out["cycleId"] = self.cycle_id
        if self.cycle_name is not None:
            out["cycleName"] = self.cycle_name
        if self.cycle_version is not None:
            out["cycleVersion"] = self.cycle_version
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.stat_code is not None:
            out["statCode"] = self.stat_code
        if self.stat_name is not None:
            out["statName"] = self.stat_name
        if self.tags is not None:
            out["tags"] = self.tags
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        if self.value is not None:
            out["value"] = self.value
        return out
