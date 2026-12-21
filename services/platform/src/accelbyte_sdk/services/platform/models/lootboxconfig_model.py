# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .lootboxreward_model import LootBoxReward


@dataclass(kw_only=True)
class LootBoxConfig:
    """Loot box configuration specifying rewards, roll odds, and the roll function."""

    reward_count: int | None = None
    """Reward count, default is 1"""
    rewards: list[LootBoxReward] | None = None
    """List of possible reward outcomes for this loot box."""
    roll_function: str | None = None
    """Roll function used to select rewards (e.g. DEFAULT, CUSTOM)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "LootBoxConfig":
        return cls(
            reward_count=d.get("rewardCount"),
            rewards=[LootBoxReward.from_dict(x) for x in d.get("rewards") or []],
            roll_function=d.get("rollFunction"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.reward_count is not None:
            out["rewardCount"] = self.reward_count
        if self.rewards is not None:
            out["rewards"] = [x.to_dict() for x in self.rewards]
        if self.roll_function is not None:
            out["rollFunction"] = self.roll_function
        return out
