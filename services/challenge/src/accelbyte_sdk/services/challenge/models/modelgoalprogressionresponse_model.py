# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelgoalmeta_model import ModelGoalMeta
from .modelrequirementprogressionresponse_model import (
    ModelRequirementProgressionResponse,
)
from .modelclaimableuserreward_model import ModelClaimableUserReward


@dataclass(kw_only=True)
class ModelGoalProgressionResponse:
    """A user's progression record for a specific goal within a challenge."""

    challenge_code: str
    """Unique code identifying the challenge this progression belongs to."""
    completed_at: str | None = None
    """Timestamp when the user completed the goal. Format: ISO 8601 (RFC 3339)."""
    goal: ModelGoalMeta
    goal_code: str
    """Unique code identifying the goal."""
    goal_progression_id: str
    """Unique identifier for the goal progression record."""
    requirement_progressions: list[ModelRequirementProgressionResponse]
    """Current progress values for each predicate in the goal."""
    status: str
    """Completion status of the goal for this user. Valid values: COMPLETED, IN_PROGRESS."""
    to_claim_rewards: list[ModelClaimableUserReward] | None = None
    """Rewards available for the user to claim after completing this goal."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelGoalProgressionResponse":
        return cls(
            challenge_code=d.get("challengeCode"),
            completed_at=d.get("completedAt"),
            goal=ModelGoalMeta.from_dict(d["goal"]) if d.get("goal") else None,
            goal_code=d.get("goalCode"),
            goal_progression_id=d.get("goalProgressionId"),
            requirement_progressions=[
                ModelRequirementProgressionResponse.from_dict(x)
                for x in d.get("requirementProgressions") or []
            ],
            status=d.get("status"),
            to_claim_rewards=[
                ModelClaimableUserReward.from_dict(x)
                for x in d.get("toClaimRewards") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.challenge_code is not None:
            out["challengeCode"] = self.challenge_code
        if self.completed_at is not None:
            out["completedAt"] = self.completed_at
        if self.goal is not None:
            out["goal"] = self.goal.to_dict()
        if self.goal_code is not None:
            out["goalCode"] = self.goal_code
        if self.goal_progression_id is not None:
            out["goalProgressionId"] = self.goal_progression_id
        if self.requirement_progressions is not None:
            out["requirementProgressions"] = [
                x.to_dict() for x in self.requirement_progressions
            ]
        if self.status is not None:
            out["status"] = self.status
        if self.to_claim_rewards is not None:
            out["toClaimRewards"] = [x.to_dict() for x in self.to_claim_rewards]
        return out
