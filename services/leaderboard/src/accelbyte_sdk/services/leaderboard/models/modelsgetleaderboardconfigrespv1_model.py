# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsdailyconfig_model import ModelsDailyConfig
from .modelsmonthlyconfig_model import ModelsMonthlyConfig
from .modelsweeklyconfig_model import ModelsWeeklyConfig


@dataclass(kw_only=True)
class ModelsGetLeaderboardConfigRespV1:
    """Full leaderboard configuration details including schedule and scoring settings."""

    daily: ModelsDailyConfig
    deleted_at: str | None = None
    """Deletion timestamp for the leaderboard. Null if the leaderboard has not been soft-deleted. Format: ISO 8601."""
    descending: bool
    """Whether the leaderboard sorts rankings in descending order (highest score first)."""
    icon_url: str
    """URL of the leaderboard icon image."""
    is_archived: bool
    """Whether the leaderboard is in an archived state."""
    is_deleted: bool
    """Whether the leaderboard has been soft-deleted."""
    leaderboard_code: str
    """Human-readable unique code identifying the leaderboard."""
    monthly: ModelsMonthlyConfig
    name: str
    """Display name of the leaderboard."""
    season_period: int
    """Duration of the season period in days."""
    start_time: str
    """Timestamp when the leaderboard became active. Format: ISO 8601."""
    stat_code: str
    """Stat code used to compute leaderboard rankings."""
    weekly: ModelsWeeklyConfig

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGetLeaderboardConfigRespV1":
        return cls(
            daily=ModelsDailyConfig.from_dict(d["daily"]) if d.get("daily") else None,
            deleted_at=d.get("deletedAt"),
            descending=d.get("descending"),
            icon_url=d.get("iconURL"),
            is_archived=d.get("isArchived"),
            is_deleted=d.get("isDeleted"),
            leaderboard_code=d.get("leaderboardCode"),
            monthly=ModelsMonthlyConfig.from_dict(d["monthly"])
            if d.get("monthly")
            else None,
            name=d.get("name"),
            season_period=d.get("seasonPeriod"),
            start_time=d.get("startTime"),
            stat_code=d.get("statCode"),
            weekly=ModelsWeeklyConfig.from_dict(d["weekly"])
            if d.get("weekly")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.daily is not None:
            out["daily"] = self.daily.to_dict()
        if self.deleted_at is not None:
            out["deletedAt"] = self.deleted_at
        if self.descending is not None:
            out["descending"] = self.descending
        if self.icon_url is not None:
            out["iconURL"] = self.icon_url
        if self.is_archived is not None:
            out["isArchived"] = self.is_archived
        if self.is_deleted is not None:
            out["isDeleted"] = self.is_deleted
        if self.leaderboard_code is not None:
            out["leaderboardCode"] = self.leaderboard_code
        if self.monthly is not None:
            out["monthly"] = self.monthly.to_dict()
        if self.name is not None:
            out["name"] = self.name
        if self.season_period is not None:
            out["seasonPeriod"] = self.season_period
        if self.start_time is not None:
            out["startTime"] = self.start_time
        if self.stat_code is not None:
            out["statCode"] = self.stat_code
        if self.weekly is not None:
            out["weekly"] = self.weekly.to_dict()
        return out
