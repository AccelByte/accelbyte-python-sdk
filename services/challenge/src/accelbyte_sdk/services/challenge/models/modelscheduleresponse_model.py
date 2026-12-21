# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelgoalinschedulesresponse_model import ModelGoalInSchedulesResponse


@dataclass(kw_only=True)
class ModelScheduleResponse:
    """A challenge rotation period with its time window and active goals."""

    end_time: str
    """End of the rotation period. Format: ISO 8601 (RFC 3339)."""
    goals: list[ModelGoalInSchedulesResponse]
    """Goals active during this rotation period."""
    start_time: str
    """Start of the rotation period. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelScheduleResponse":
        return cls(
            end_time=d.get("endTime"),
            goals=[
                ModelGoalInSchedulesResponse.from_dict(x) for x in d.get("goals") or []
            ],
            start_time=d.get("startTime"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.end_time is not None:
            out["endTime"] = self.end_time
        if self.goals is not None:
            out["goals"] = [x.to_dict() for x in self.goals]
        if self.start_time is not None:
            out["startTime"] = self.start_time
        return out
