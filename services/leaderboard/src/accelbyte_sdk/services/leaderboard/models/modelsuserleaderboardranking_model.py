# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsuserrankingresponsedetail_model import ModelsUserRankingResponseDetail
from .modelsusercyclerankingresponsedetail_model import (
    ModelsUserCycleRankingResponseDetail,
)


@dataclass(kw_only=True)
class ModelsUserLeaderboardRanking:
    """A user's ranking across all time periods and cycles for a single leaderboard (v3)."""

    all_time: ModelsUserRankingResponseDetail | None = None
    cycles: list[ModelsUserCycleRankingResponseDetail]
    """The user's ranking details for each ranking cycle."""
    leaderboard_code: str
    """Human-readable unique code identifying the leaderboard."""
    leaderboard_name: str
    """Display name of the leaderboard."""
    user_id: str
    """AccelByte user ID."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUserLeaderboardRanking":
        return cls(
            all_time=ModelsUserRankingResponseDetail.from_dict(d["allTime"])
            if d.get("allTime")
            else None,
            cycles=[
                ModelsUserCycleRankingResponseDetail.from_dict(x)
                for x in d.get("cycles") or []
            ],
            leaderboard_code=d.get("leaderboardCode"),
            leaderboard_name=d.get("leaderboardName"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.all_time is not None:
            out["allTime"] = self.all_time.to_dict()
        if self.cycles is not None:
            out["cycles"] = [x.to_dict() for x in self.cycles]
        if self.leaderboard_code is not None:
            out["leaderboardCode"] = self.leaderboard_code
        if self.leaderboard_name is not None:
            out["leaderboardName"] = self.leaderboard_name
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
