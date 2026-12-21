# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .achievementinfo_model import AchievementInfo


@dataclass(kw_only=True)
class XblUserAchievements:
    """A DTO object for querying xbox user achievements"""

    achievements: list[AchievementInfo] | None = None
    """User achievements, including unlocked and in progress"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "XblUserAchievements":
        return cls(
            achievements=[
                AchievementInfo.from_dict(x) for x in d.get("achievements") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.achievements is not None:
            out["achievements"] = [x.to_dict() for x in self.achievements]
        return out
