# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .rewardcondition_model import RewardCondition


@dataclass(kw_only=True)
class RewardCreate:
    """Request to create a reward definition triggered by platform events."""

    description: str | None = None
    """Description"""
    event_topic: str
    """Event topic to listen to"""
    max_awarded: int | None = None
    """Maximum total number of times this reward may be granted."""
    max_awarded_per_user: int | None = None
    """Maximum number of times this reward may be granted to a single user."""
    namespace_expression: str | None = None
    """JSONPath expression to extract the namespace from the event data; defaults to the event's namespace."""
    reward_code: str
    """Unique code identifying this reward definition."""
    reward_conditions: list[RewardCondition] | None = None
    """List of reward condition"""
    user_id_expression: str | None = None
    """JSONPath expression to extract the user ID from the event data; defaults to the ID in the JWT."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RewardCreate":
        return cls(
            description=d.get("description"),
            event_topic=d.get("eventTopic"),
            max_awarded=d.get("maxAwarded"),
            max_awarded_per_user=d.get("maxAwardedPerUser"),
            namespace_expression=d.get("namespaceExpression"),
            reward_code=d.get("rewardCode"),
            reward_conditions=[
                RewardCondition.from_dict(x) for x in d.get("rewardConditions") or []
            ],
            user_id_expression=d.get("userIdExpression"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.description is not None:
            out["description"] = self.description
        if self.event_topic is not None:
            out["eventTopic"] = self.event_topic
        if self.max_awarded is not None:
            out["maxAwarded"] = self.max_awarded
        if self.max_awarded_per_user is not None:
            out["maxAwardedPerUser"] = self.max_awarded_per_user
        if self.namespace_expression is not None:
            out["namespaceExpression"] = self.namespace_expression
        if self.reward_code is not None:
            out["rewardCode"] = self.reward_code
        if self.reward_conditions is not None:
            out["rewardConditions"] = [x.to_dict() for x in self.reward_conditions]
        if self.user_id_expression is not None:
            out["userIdExpression"] = self.user_id_expression
        return out
