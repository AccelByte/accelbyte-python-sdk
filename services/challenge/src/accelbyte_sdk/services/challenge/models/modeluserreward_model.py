# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelUserReward:
    """A reward record for a user from completing a challenge goal."""

    challenge_code: str
    """Unique code identifying the challenge the reward came from."""
    created_at: str
    """Reward record creation timestamp. Format: ISO 8601 (RFC 3339)."""
    goal_code: str
    """Unique code identifying the goal that granted this reward."""
    goal_progression_id: str
    """Unique identifier for the goal progression record that generated this reward."""
    id_: str
    """Unique identifier for the reward record."""
    item_id: str
    """Identifier of the ecommerce item granted as the reward."""
    item_name: str
    """Display name of the reward item."""
    qty: float
    """Quantity of the reward item granted."""
    status: str
    """Current claim status of the reward. Valid values: CLAIMED, UNCLAIMED."""
    type_: str
    """Reward item type. Valid values: STATISTIC, EXTENSION, ENTITLEMENT."""
    updated_at: str
    """Timestamp when the reward record was last updated. Format: ISO 8601 (RFC 3339)."""
    user_id: str
    """Unique identifier for the user who earned the reward."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUserReward":
        return cls(
            challenge_code=d.get("challengeCode"),
            created_at=d.get("createdAt"),
            goal_code=d.get("goalCode"),
            goal_progression_id=d.get("goalProgressionId"),
            id_=d.get("id"),
            item_id=d.get("itemId"),
            item_name=d.get("itemName"),
            qty=d.get("qty"),
            status=d.get("status"),
            type_=d.get("type"),
            updated_at=d.get("updatedAt"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.challenge_code is not None:
            out["challengeCode"] = self.challenge_code
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.goal_code is not None:
            out["goalCode"] = self.goal_code
        if self.goal_progression_id is not None:
            out["goalProgressionId"] = self.goal_progression_id
        if self.id_ is not None:
            out["id"] = self.id_
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.item_name is not None:
            out["itemName"] = self.item_name
        if self.qty is not None:
            out["qty"] = self.qty
        if self.status is not None:
            out["status"] = self.status
        if self.type_ is not None:
            out["type"] = self.type_
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
