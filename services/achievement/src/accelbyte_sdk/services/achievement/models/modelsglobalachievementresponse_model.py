# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsGlobalAchievementResponse:
    """Global achievement data returned for a user or namespace query."""

    achieved_at: str | None = None
    """Timestamp marking when a user completed the global achievement, if available."""
    achievement_code: str
    """Unique code that identifies the global achievement."""
    created_at: str
    """Timestamp marking global achievement record creation."""
    id_: str
    """Unique identifier for the global achievement record."""
    latest_value: float
    """Most recent contribution value recorded toward the global achievement."""
    name: dict[str, str]
    """Localized display names for the global achievement keyed by language code."""
    namespace: str
    """Namespace that owns the global achievement."""
    status: int
    """Current status of the global achievement."""
    updated_at: str | None = None
    """Timestamp when the global achievement record was last updated, if available."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGlobalAchievementResponse":
        return cls(
            achieved_at=d.get("achievedAt"),
            achievement_code=d.get("achievementCode"),
            created_at=d.get("createdAt"),
            id_=d.get("id"),
            latest_value=d.get("latestValue"),
            name=d.get("name"),
            namespace=d.get("namespace"),
            status=d.get("status"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.achieved_at is not None:
            out["achievedAt"] = self.achieved_at
        if self.achievement_code is not None:
            out["achievementCode"] = self.achievement_code
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.id_ is not None:
            out["id"] = self.id_
        if self.latest_value is not None:
            out["latestValue"] = self.latest_value
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.status is not None:
            out["status"] = self.status
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
