# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .steamachievement_model import SteamAchievement


@dataclass(kw_only=True)
class SteamAchievementUpdateRequest:
    """A DTO object for unlock steam achievement API"""

    achievements: list[SteamAchievement] | None = None
    """List of achievements to update."""
    app_id: str | None = None
    """the steam app id the achievement belongs to. Optional while the namespace serves a single steam app, required once multiple app ids is enabled"""
    steam_user_id: str | None = None
    """Steam user ID to update achievements for."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "SteamAchievementUpdateRequest":
        return cls(
            achievements=[
                SteamAchievement.from_dict(x) for x in d.get("achievements") or []
            ],
            app_id=d.get("appId"),
            steam_user_id=d.get("steamUserId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.achievements is not None:
            out["achievements"] = [x.to_dict() for x in self.achievements]
        if self.app_id is not None:
            out["appId"] = self.app_id
        if self.steam_user_id is not None:
            out["steamUserId"] = self.steam_user_id
        return out
