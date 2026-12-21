# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsAdditionalInfo:
    """Summary counts for achievements in a collection."""

    number_of_achievements: int
    """Total number of achievements."""
    number_of_hidden_achievements: int
    """Number of achievements hidden from view."""
    number_of_visible_achievements: int
    """Number of achievements that are visible."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsAdditionalInfo":
        return cls(
            number_of_achievements=d.get("numberOfAchievements"),
            number_of_hidden_achievements=d.get("numberOfHiddenAchievements"),
            number_of_visible_achievements=d.get("numberOfVisibleAchievements"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.number_of_achievements is not None:
            out["numberOfAchievements"] = self.number_of_achievements
        if self.number_of_hidden_achievements is not None:
            out["numberOfHiddenAchievements"] = self.number_of_hidden_achievements
        if self.number_of_visible_achievements is not None:
            out["numberOfVisibleAchievements"] = self.number_of_visible_achievements
        return out
