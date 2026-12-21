# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .rewardcondition_model import RewardCondition


@dataclass(kw_only=True)
class RewardInfo:
    """Reward definition triggered by platform events, including conditions and items."""

    created_at: str | None = None
    """Timestamp when the reward was created. Format: ISO 8601 (RFC 3339)."""
    description: str | None = None
    """Description"""
    event_topic: str
    """Event topic to listen to"""
    max_awarded: int | None = None
    """Maximum total number of times this reward may be granted."""
    max_awarded_per_user: int | None = None
    """Maximum number of times this reward may be granted to a single user."""
    namespace: str
    """Reward namespace"""
    namespace_expression: str | None = None
    """JSONPath expression to extract the namespace from the event data; defaults to the event's namespace."""
    reward_code: str | None = None
    """Unique code identifying this reward definition."""
    reward_conditions: list[RewardCondition] | None = None
    """List of reward condition"""
    reward_id: str
    """Unique identifier for this reward."""
    updated_at: str | None = None
    """Timestamp when the reward was last updated. Format: ISO 8601 (RFC 3339)."""
    user_id_expression: str | None = None
    """JSONPath expression to extract the user ID from the event data; defaults to the ID in the JWT."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RewardInfo":
        return cls(
            created_at=d.get("createdAt"),
            description=d.get("description"),
            event_topic=d.get("eventTopic"),
            max_awarded=d.get("maxAwarded"),
            max_awarded_per_user=d.get("maxAwardedPerUser"),
            namespace=d.get("namespace"),
            namespace_expression=d.get("namespaceExpression"),
            reward_code=d.get("rewardCode"),
            reward_conditions=[
                RewardCondition.from_dict(x) for x in d.get("rewardConditions") or []
            ],
            reward_id=d.get("rewardId"),
            updated_at=d.get("updatedAt"),
            user_id_expression=d.get("userIdExpression"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.description is not None:
            out["description"] = self.description
        if self.event_topic is not None:
            out["eventTopic"] = self.event_topic
        if self.max_awarded is not None:
            out["maxAwarded"] = self.max_awarded
        if self.max_awarded_per_user is not None:
            out["maxAwardedPerUser"] = self.max_awarded_per_user
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.namespace_expression is not None:
            out["namespaceExpression"] = self.namespace_expression
        if self.reward_code is not None:
            out["rewardCode"] = self.reward_code
        if self.reward_conditions is not None:
            out["rewardConditions"] = [x.to_dict() for x in self.reward_conditions]
        if self.reward_id is not None:
            out["rewardId"] = self.reward_id
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_id_expression is not None:
            out["userIdExpression"] = self.user_id_expression
        return out
