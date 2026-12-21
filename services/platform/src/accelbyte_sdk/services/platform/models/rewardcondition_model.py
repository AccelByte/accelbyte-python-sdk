# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .rewarditem_model import RewardItem


@dataclass(kw_only=True)
class RewardCondition:
    """Condition and reward items associated with an event-triggered reward."""

    condition: str | None = None
    """Condition expression that triggers the reward."""
    condition_name: str | None = None
    """Name identifying this reward condition."""
    event_name: str | None = None
    """Event name that triggers this reward condition."""
    reward_items: list[RewardItem] | None = None
    """List of items granted when this reward condition is met."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RewardCondition":
        return cls(
            condition=d.get("condition"),
            condition_name=d.get("conditionName"),
            event_name=d.get("eventName"),
            reward_items=[RewardItem.from_dict(x) for x in d.get("rewardItems") or []],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.condition is not None:
            out["condition"] = self.condition
        if self.condition_name is not None:
            out["conditionName"] = self.condition_name
        if self.event_name is not None:
            out["eventName"] = self.event_name
        if self.reward_items is not None:
            out["rewardItems"] = [x.to_dict() for x in self.reward_items]
        return out
