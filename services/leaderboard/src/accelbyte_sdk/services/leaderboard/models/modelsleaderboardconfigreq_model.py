# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsLeaderboardConfigReq:
    """Request body for creating a leaderboard configuration (v3)."""

    all_time: bool
    """Whether to track all-time rankings for this leaderboard."""
    cycle_ids: list[str] | None = None
    """IDs of ranking cycles to associate with this leaderboard."""
    descending: bool
    """Whether to sort rankings in descending order (highest score first)."""
    description: str | None = None
    enable_server_hidden_filter: bool | None = None
    """flag to enable server-side filtering for hidden user."""
    icon_url: str | None = None
    """URL of the leaderboard icon image."""
    leaderboard_code: str
    """Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters."""
    name: str
    """Display name of the leaderboard."""
    stat_code: str
    """Stat code used to compute leaderboard rankings."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsLeaderboardConfigReq":
        return cls(
            all_time=d.get("allTime"),
            cycle_ids=d.get("cycleIds", []),
            descending=d.get("descending"),
            description=d.get("description"),
            enable_server_hidden_filter=d.get("enableServerHiddenFilter"),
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
        if self.descending is not None:
            out["descending"] = self.descending
        if self.description is not None:
            out["description"] = self.description
        if self.enable_server_hidden_filter is not None:
            out["enableServerHiddenFilter"] = self.enable_server_hidden_filter
        if self.icon_url is not None:
            out["iconURL"] = self.icon_url
        if self.leaderboard_code is not None:
            out["leaderboardCode"] = self.leaderboard_code
        if self.name is not None:
            out["name"] = self.name
        if self.stat_code is not None:
            out["statCode"] = self.stat_code
        return out
