# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelRequirementProgressionResponse:
    """A user's current progress toward passing a single predicate within a goal."""

    completed_at: str | None = None
    """Predicate completion timestamp. Format: ISO 8601 (RFC 3339)."""
    current_value: float
    """Current value of the tracked parameter for this user."""
    id_: str
    """Unique identifier for this progression record."""
    matcher: str
    """Comparison operator used to compare progress against the target value."""
    parameter_name: str
    """The specific parameter this predicate tracks."""
    parameter_type: str
    """Player attribute this predicate tracks."""
    stat_cycle_id: str | None = None
    """Statistic cycle ID this predicate tracks. Applies when the parameter type is STATISTIC_CYCLE."""
    target_value: float
    """Target value the user must reach to pass this predicate."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelRequirementProgressionResponse":
        return cls(
            completed_at=d.get("completedAt"),
            current_value=d.get("currentValue"),
            id_=d.get("id"),
            matcher=d.get("matcher"),
            parameter_name=d.get("parameterName"),
            parameter_type=d.get("parameterType"),
            stat_cycle_id=d.get("statCycleId"),
            target_value=d.get("targetValue"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.completed_at is not None:
            out["completedAt"] = self.completed_at
        if self.current_value is not None:
            out["currentValue"] = self.current_value
        if self.id_ is not None:
            out["id"] = self.id_
        if self.matcher is not None:
            out["matcher"] = self.matcher
        if self.parameter_name is not None:
            out["parameterName"] = self.parameter_name
        if self.parameter_type is not None:
            out["parameterType"] = self.parameter_type
        if self.stat_cycle_id is not None:
            out["statCycleId"] = self.stat_cycle_id
        if self.target_value is not None:
            out["targetValue"] = self.target_value
        return out
