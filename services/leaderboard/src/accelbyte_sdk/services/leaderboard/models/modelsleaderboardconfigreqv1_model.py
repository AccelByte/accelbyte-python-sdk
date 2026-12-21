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
class ModelsLeaderboardConfigReqV1:
    """Request body for creating a leaderboard configuration."""

    daily: ModelsDailyConfig
    descending: bool
    """Whether to sort rankings in descending order (highest score first)."""
    icon_url: str
    """URL of the leaderboard icon image."""
    leaderboard_code: str
    """Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters."""
    monthly: ModelsMonthlyConfig
    name: str
    """Display name of the leaderboard."""
    season_period: int
    """Duration of the season period in days."""
    start_time: str
    """Timestamp when the leaderboard becomes active. Format: ISO 8601."""
    stat_code: str
    """Stat code used to compute leaderboard rankings."""
    weekly: ModelsWeeklyConfig

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsLeaderboardConfigReqV1":
        return cls(
            daily=ModelsDailyConfig.from_dict(d["daily"]) if d.get("daily") else None,
            descending=d.get("descending"),
            icon_url=d.get("iconURL"),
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
        if self.descending is not None:
            out["descending"] = self.descending
        if self.icon_url is not None:
            out["iconURL"] = self.icon_url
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
