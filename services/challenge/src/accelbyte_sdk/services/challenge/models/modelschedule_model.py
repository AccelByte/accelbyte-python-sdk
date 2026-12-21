# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelgoalorder_model import ModelGoalOrder


@dataclass(kw_only=True)
class ModelSchedule:
    """A rotation schedule period for a challenge, including the active goals and time window."""

    challenge_code: str
    """Unique code identifying the challenge this schedule belongs to."""
    created_at: str
    """Schedule creation timestamp. Format: ISO 8601 (RFC 3339)."""
    end_time: str
    """End of the schedule period. Format: ISO 8601 (RFC 3339)."""
    goals: list[ModelGoalOrder]
    """Goals that are active during this schedule period."""
    namespace: str
    """Namespace the schedule belongs to."""
    start_time: str
    """Start of the schedule period. Format: ISO 8601 (RFC 3339)."""
    updated_at: str
    """Timestamp when the schedule was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelSchedule":
        return cls(
            challenge_code=d.get("challengeCode"),
            created_at=d.get("createdAt"),
            end_time=d.get("endTime"),
            goals=[ModelGoalOrder.from_dict(x) for x in d.get("goals") or []],
            namespace=d.get("namespace"),
            start_time=d.get("startTime"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.challenge_code is not None:
            out["challengeCode"] = self.challenge_code
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.end_time is not None:
            out["endTime"] = self.end_time
        if self.goals is not None:
            out["goals"] = [x.to_dict() for x in self.goals]
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.start_time is not None:
            out["startTime"] = self.start_time
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
