# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsDailyConfig:
    """Configuration for the daily leaderboard reset schedule."""

    reset_time: str
    """Time of day when the daily leaderboard resets. Format: ISO 8601."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsDailyConfig":
        return cls(
            reset_time=d.get("resetTime"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.reset_time is not None:
            out["resetTime"] = self.reset_time
        return out
