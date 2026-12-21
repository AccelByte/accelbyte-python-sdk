# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .xboxachievement_model import XboxAchievement


@dataclass(kw_only=True)
class XblAchievementUpdateRequest:
    """A DTO object for update xbox achievement complete percentage API"""

    achievements: list[XboxAchievement] | None = None
    """Achievements to update."""
    service_config_id: str | None = None
    """Service configuration ID for the Xbox achievement service."""
    title_id: str | None = None
    """Title ID for the Xbox game."""
    xbox_user_id: str | None = None
    """Xbox live user id"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "XblAchievementUpdateRequest":
        return cls(
            achievements=[
                XboxAchievement.from_dict(x) for x in d.get("achievements") or []
            ],
            service_config_id=d.get("serviceConfigId"),
            title_id=d.get("titleId"),
            xbox_user_id=d.get("xboxUserId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.achievements is not None:
            out["achievements"] = [x.to_dict() for x in self.achievements]
        if self.service_config_id is not None:
            out["serviceConfigId"] = self.service_config_id
        if self.title_id is not None:
            out["titleId"] = self.title_id
        if self.xbox_user_id is not None:
            out["xboxUserId"] = self.xbox_user_id
        return out
