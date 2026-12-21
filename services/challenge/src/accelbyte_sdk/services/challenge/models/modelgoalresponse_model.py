# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelrequirement_model import ModelRequirement
from .modelreward_model import ModelReward
from .modelgoalschedule_model import ModelGoalSchedule


@dataclass(kw_only=True)
class ModelGoalResponse:
    """Full goal configuration and metadata returned from goal operations."""

    challenge_code: str
    """Unique code identifying the challenge this goal belongs to."""
    code: str
    """Unique code identifying the goal."""
    created_at: str
    """Goal creation timestamp. Format: ISO 8601 (RFC 3339)."""
    description: str
    """Optional text description of the goal."""
    is_active: bool
    """Whether the goal is currently active for player progression."""
    name: str
    """Display name of the goal."""
    namespace: str
    """Namespace the goal belongs to."""
    requirement_groups: list[ModelRequirement]
    """Groups of requirements players must meet to complete this goal."""
    rewards: list[ModelReward]
    """Rewards granted upon goal completion."""
    schedule: ModelGoalSchedule | None = None
    """Time range during which this goal is available to players. Used with the FIXED assignment rule."""
    tags: list[str] | None = None
    """Labels attached to the goal."""
    updated_at: str
    """Timestamp when the goal was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelGoalResponse":
        return cls(
            challenge_code=d.get("challengeCode"),
            code=d.get("code"),
            created_at=d.get("createdAt"),
            description=d.get("description"),
            is_active=d.get("isActive"),
            name=d.get("name"),
            namespace=d.get("namespace"),
            requirement_groups=[
                ModelRequirement.from_dict(x) for x in d.get("requirementGroups") or []
            ],
            rewards=[ModelReward.from_dict(x) for x in d.get("rewards") or []],
            schedule=ModelGoalSchedule.from_dict(d["schedule"])
            if d.get("schedule")
            else None,
            tags=d.get("tags", []),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.challenge_code is not None:
            out["challengeCode"] = self.challenge_code
        if self.code is not None:
            out["code"] = self.code
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.description is not None:
            out["description"] = self.description
        if self.is_active is not None:
            out["isActive"] = self.is_active
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.requirement_groups is not None:
            out["requirementGroups"] = [x.to_dict() for x in self.requirement_groups]
        if self.rewards is not None:
            out["rewards"] = [x.to_dict() for x in self.rewards]
        if self.schedule is not None:
            out["schedule"] = self.schedule.to_dict()
        if self.tags is not None:
            out["tags"] = self.tags
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
