# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsuserrankingresponsedetailv1_model import ModelsUserRankingResponseDetailV1


@dataclass(kw_only=True)
class ModelsUserLeaderboardRankingV1:
    """A user's ranking across all time periods for a single leaderboard."""

    all_time: ModelsUserRankingResponseDetailV1
    current: ModelsUserRankingResponseDetailV1
    daily: ModelsUserRankingResponseDetailV1
    leaderboard_code: str
    """Human-readable unique code identifying the leaderboard."""
    leaderboard_name: str
    """Display name of the leaderboard."""
    monthly: ModelsUserRankingResponseDetailV1
    user_id: str
    """AccelByte user ID."""
    weekly: ModelsUserRankingResponseDetailV1

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUserLeaderboardRankingV1":
        return cls(
            all_time=ModelsUserRankingResponseDetailV1.from_dict(d["allTime"])
            if d.get("allTime")
            else None,
            current=ModelsUserRankingResponseDetailV1.from_dict(d["current"])
            if d.get("current")
            else None,
            daily=ModelsUserRankingResponseDetailV1.from_dict(d["daily"])
            if d.get("daily")
            else None,
            leaderboard_code=d.get("leaderboardCode"),
            leaderboard_name=d.get("leaderboardName"),
            monthly=ModelsUserRankingResponseDetailV1.from_dict(d["monthly"])
            if d.get("monthly")
            else None,
            user_id=d.get("userId"),
            weekly=ModelsUserRankingResponseDetailV1.from_dict(d["weekly"])
            if d.get("weekly")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.all_time is not None:
            out["allTime"] = self.all_time.to_dict()
        if self.current is not None:
            out["current"] = self.current.to_dict()
        if self.daily is not None:
            out["daily"] = self.daily.to_dict()
        if self.leaderboard_code is not None:
            out["leaderboardCode"] = self.leaderboard_code
        if self.leaderboard_name is not None:
            out["leaderboardName"] = self.leaderboard_name
        if self.monthly is not None:
            out["monthly"] = self.monthly.to_dict()
        if self.user_id is not None:
            out["userId"] = self.user_id
        if self.weekly is not None:
            out["weekly"] = self.weekly.to_dict()
        return out
