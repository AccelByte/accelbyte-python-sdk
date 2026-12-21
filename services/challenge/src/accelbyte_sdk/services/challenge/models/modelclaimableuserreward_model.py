# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelClaimableUserReward:
    """A reward that is available for a user to claim upon completing a goal."""

    goal_progression_id: str
    """Unique identifier for the goal progression record associated with this reward."""
    id_: str
    """Unique identifier for the claimable reward."""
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

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelClaimableUserReward":
        return cls(
            goal_progression_id=d.get("goalProgressionId"),
            id_=d.get("id"),
            item_id=d.get("itemId"),
            item_name=d.get("itemName"),
            qty=d.get("qty"),
            status=d.get("status"),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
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
        return out
