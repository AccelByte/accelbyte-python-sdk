# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelScheduleByGoalResponse:
    """Time window for a goal's scheduled availability within a challenge rotation."""

    end_time: str
    """End of the goal's availability window. Format: ISO 8601 (RFC 3339)."""
    start_time: str
    """Start of the goal's availability window. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelScheduleByGoalResponse":
        return cls(
            end_time=d.get("endTime"),
            start_time=d.get("startTime"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.end_time is not None:
            out["endTime"] = self.end_time
        if self.start_time is not None:
            out["startTime"] = self.start_time
        return out
