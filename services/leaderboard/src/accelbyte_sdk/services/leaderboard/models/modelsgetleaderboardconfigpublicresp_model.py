# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsGetLeaderboardConfigPublicResp:
    """Public leaderboard configuration details (v3)."""

    all_time: bool
    """Whether the leaderboard tracks all-time rankings."""
    cycle_ids: list[str]
    """IDs of ranking cycles associated with this leaderboard."""
    cycle_metadata: dict[str, Any] | None = None
    icon_url: str
    """URL of the leaderboard icon image."""
    leaderboard_code: str
    """Human-readable unique code identifying the leaderboard."""
    name: str
    """Display name of the leaderboard."""
    stat_code: str
    """Stat code used to compute leaderboard rankings."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGetLeaderboardConfigPublicResp":
        return cls(
            all_time=d.get("allTime"),
            cycle_ids=d.get("cycleIds", []),
            cycle_metadata=d.get("cycleMetadata"),
            icon_url=d.get("iconURL"),
            leaderboard_code=d.get("leaderboardCode"),
            name=d.get("name"),
            stat_code=d.get("statCode"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.all_time is not None:
            out["allTime"] = self.all_time
        if self.cycle_ids is not None:
            out["cycleIds"] = self.cycle_ids
        if self.cycle_metadata is not None:
            out["cycleMetadata"] = self.cycle_metadata
        if self.icon_url is not None:
            out["iconURL"] = self.icon_url
        if self.leaderboard_code is not None:
            out["leaderboardCode"] = self.leaderboard_code
        if self.name is not None:
            out["name"] = self.name
        if self.stat_code is not None:
            out["statCode"] = self.stat_code
        return out
