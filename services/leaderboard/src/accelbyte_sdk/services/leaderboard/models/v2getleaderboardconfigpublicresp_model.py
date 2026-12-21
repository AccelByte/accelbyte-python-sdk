# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class V2GetLeaderboardConfigPublicResp:
    """Public leaderboard configuration details (v2)."""

    icon_url: str
    """URL of the leaderboard icon image."""
    leaderboard_code: str
    """Human-readable unique code identifying the leaderboard."""
    name: str
    """Display name of the leaderboard."""
    stat_code: str
    """Stat code used to compute leaderboard rankings."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "V2GetLeaderboardConfigPublicResp":
        return cls(
            icon_url=d.get("iconURL"),
            leaderboard_code=d.get("leaderboardCode"),
            name=d.get("name"),
            stat_code=d.get("statCode"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.icon_url is not None:
            out["iconURL"] = self.icon_url
        if self.leaderboard_code is not None:
            out["leaderboardCode"] = self.leaderboard_code
        if self.name is not None:
            out["name"] = self.name
        if self.stat_code is not None:
            out["statCode"] = self.stat_code
        return out
