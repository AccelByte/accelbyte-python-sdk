# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelResetConfig:
    """Configuration controlling when a challenge rotation resets."""

    reset_date: int | None = None
    """Valid value are 1 to 31, default to 1 for MONTHLY rotation"""
    reset_day: int | None = None
    """Valid value are 1 (Monday) to 7 (Sunday), default to 1 for WEEKLY rotation"""
    reset_time: str | None = None
    """Format hh:mm, must be in UTC timezone, default '00:00' for all rotation"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelResetConfig":
        return cls(
            reset_date=d.get("resetDate"),
            reset_day=d.get("resetDay"),
            reset_time=d.get("resetTime"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.reset_date is not None:
            out["resetDate"] = self.reset_date
        if self.reset_day is not None:
            out["resetDay"] = self.reset_day
        if self.reset_time is not None:
            out["resetTime"] = self.reset_time
        return out
