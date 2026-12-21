# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelrequirement_model import ModelRequirement
from .modelreward_model import ModelReward
from .modelgoalschedulerequest_model import ModelGoalScheduleRequest


@dataclass(kw_only=True)
class ModelCreateGoalRequest:
    """Configuration for creating a new goal within a challenge."""

    code: str
    """Unique code identifying the goal within the challenge."""
    description: str | None = None
    """Optional text description of the goal."""
    is_active: bool
    """Whether the goal is active for player progression when assigned to a schedule period."""
    name: str
    """Display name of the goal."""
    requirement_groups: list[ModelRequirement] | None = None
    """Groups of requirements players must meet to complete this goal. Groups combine using OR logic."""
    rewards: list[ModelReward] | None = None
    """Rewards granted to players upon goal completion."""
    schedule: ModelGoalScheduleRequest | None = None
    tags: list[str] | None = None
    """Labels attached to the goal for filtering and categorisation."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelCreateGoalRequest":
        return cls(
            code=d.get("code"),
            description=d.get("description"),
            is_active=d.get("isActive"),
            name=d.get("name"),
            requirement_groups=[
                ModelRequirement.from_dict(x) for x in d.get("requirementGroups") or []
            ],
            rewards=[ModelReward.from_dict(x) for x in d.get("rewards") or []],
            schedule=ModelGoalScheduleRequest.from_dict(d["schedule"])
            if d.get("schedule")
            else None,
            tags=d.get("tags", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.code is not None:
            out["code"] = self.code
        if self.description is not None:
            out["description"] = self.description
        if self.is_active is not None:
            out["isActive"] = self.is_active
        if self.name is not None:
            out["name"] = self.name
        if self.requirement_groups is not None:
            out["requirementGroups"] = [x.to_dict() for x in self.requirement_groups]
        if self.rewards is not None:
            out["rewards"] = [x.to_dict() for x in self.rewards]
        if self.schedule is not None:
            out["schedule"] = self.schedule.to_dict()
        if self.tags is not None:
            out["tags"] = self.tags
        return out
