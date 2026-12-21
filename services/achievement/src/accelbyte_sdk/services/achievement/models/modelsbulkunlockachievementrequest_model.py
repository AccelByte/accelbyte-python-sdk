# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsBulkUnlockAchievementRequest:
    """Request body for bulk achievement unlock."""

    achievement_codes: list[str]
    """Achievement codes to unlock."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsBulkUnlockAchievementRequest":
        return cls(
            achievement_codes=d.get("achievementCodes", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.achievement_codes is not None:
            out["achievementCodes"] = self.achievement_codes
        return out
