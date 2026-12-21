# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelrequirement_model import ModelRequirement
from .modelreward_model import ModelReward


@dataclass(kw_only=True)
class ModelGoalMeta:
    """Metadata summary of a goal, including its code, name, and requirements."""

    code: str
    """Unique code identifying the goal."""
    description: str
    """Optional text description of the goal."""
    name: str
    """Display name of the goal."""
    requirement_groups: list[ModelRequirement]
    """Groups of requirements players must meet to complete this goal."""
    rewards: list[ModelReward]
    """Rewards granted upon goal completion."""
    tags: list[str] | None = None
    """Labels attached to the goal."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelGoalMeta":
        return cls(
            code=d.get("code"),
            description=d.get("description"),
            name=d.get("name"),
            requirement_groups=[
                ModelRequirement.from_dict(x) for x in d.get("requirementGroups") or []
            ],
            rewards=[ModelReward.from_dict(x) for x in d.get("rewards") or []],
            tags=d.get("tags", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.code is not None:
            out["code"] = self.code
        if self.description is not None:
            out["description"] = self.description
        if self.name is not None:
            out["name"] = self.name
        if self.requirement_groups is not None:
            out["requirementGroups"] = [x.to_dict() for x in self.requirement_groups]
        if self.rewards is not None:
            out["rewards"] = [x.to_dict() for x in self.rewards]
        if self.tags is not None:
            out["tags"] = self.tags
        return out
