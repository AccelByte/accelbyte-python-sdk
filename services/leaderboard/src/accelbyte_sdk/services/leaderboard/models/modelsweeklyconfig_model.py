# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsWeeklyConfig:
    """Configuration for the weekly leaderboard reset schedule."""

    reset_day: int
    """Day of the week when the weekly leaderboard resets (0 = Sunday, 6 = Saturday)."""
    reset_time: str
    """Time of day when the weekly leaderboard resets. Format: ISO 8601."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsWeeklyConfig":
        return cls(
            reset_day=d.get("resetDay"),
            reset_time=d.get("resetTime"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.reset_day is not None:
            out["resetDay"] = self.reset_day
        if self.reset_time is not None:
            out["resetTime"] = self.reset_time
        return out
