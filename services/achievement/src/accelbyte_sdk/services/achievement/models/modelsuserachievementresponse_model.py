# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsUserAchievementResponse:
    """Achievement progress data for a specific user."""

    achieved_at: str
    """Timestamp when the user achieved the achievement."""
    achievement_code: str
    """Unique code that identifies the achievement."""
    id_: str
    """Unique identifier for the user achievement record."""
    latest_value: float
    """Most recent progress value recorded for the user."""
    name: dict[str, str]
    """Localized display names for the achievement keyed by language code."""
    status: int
    """Current status of the user's achievement progress."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUserAchievementResponse":
        return cls(
            achieved_at=d.get("achievedAt"),
            achievement_code=d.get("achievementCode"),
            id_=d.get("id"),
            latest_value=d.get("latestValue"),
            name=d.get("name"),
            status=d.get("status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.achieved_at is not None:
            out["achievedAt"] = self.achieved_at
        if self.achievement_code is not None:
            out["achievementCode"] = self.achievement_code
        if self.id_ is not None:
            out["id"] = self.id_
        if self.latest_value is not None:
            out["latestValue"] = self.latest_value
        if self.name is not None:
            out["name"] = self.name
        if self.status is not None:
            out["status"] = self.status
        return out
