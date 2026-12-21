# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelPredicate:
    """A single measurable criterion within a goal group, tracking a specific player attribute."""

    id_: str | None = None
    """Unique identifier for the predicate. Required when updating an existing predicate; ignored on creation."""
    matcher: str
    """Comparison operator used to compare the predicate against the target value. Valid values: EQUAL, LESS_THAN, GREATER_THAN, LESS_THAN_EQUAL, GREATER_THAN_EQUAL."""
    parameter_name: str
    """The specific parameter to track, such as a stat code, achievement code, platform ID, or item SKU depending on the parameterType."""
    parameter_type: str
    """Player attribute to track. Valid values: STATISTIC, STATISTIC_CYCLE, ACHIEVEMENT, USERACCOUNT, ENTITLEMENT."""
    stat_cycle_id: str | None = None
    """Statistic cycle ID to track. Required when parameterType is STATISTIC_CYCLE."""
    target_value: float
    """Target value the tracked parameter must reach to pass this predicate."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelPredicate":
        return cls(
            id_=d.get("id"),
            matcher=d.get("matcher"),
            parameter_name=d.get("parameterName"),
            parameter_type=d.get("parameterType"),
            stat_cycle_id=d.get("statCycleId"),
            target_value=d.get("targetValue"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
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
