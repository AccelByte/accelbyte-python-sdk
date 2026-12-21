# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelGoalScheduleRequest:
    """Schedule time range for a goal within a challenge rotation."""

    end_time: str | None = None
    """End of the goal's availability window. Format: ISO 8601 (RFC 3339)."""
    order: int
    """Display order position of the goal within the schedule."""
    start_time: str
    """Start of the goal's availability window. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelGoalScheduleRequest":
        return cls(
            end_time=d.get("endTime"),
            order=d.get("order"),
            start_time=d.get("startTime"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.end_time is not None:
            out["endTime"] = self.end_time
        if self.order is not None:
            out["order"] = self.order
        if self.start_time is not None:
            out["startTime"] = self.start_time
        return out
