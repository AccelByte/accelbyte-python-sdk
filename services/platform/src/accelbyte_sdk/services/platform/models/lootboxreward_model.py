# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .boxitem_model import BoxItem


@dataclass(kw_only=True)
class LootBoxReward:
    """Possible reward outcome for a loot box roll, with weighted odds and item contents."""

    loot_box_items: list[BoxItem] | None = None
    """Reward items, if type is PROBABILITY_GROUP, will random get one of items in it, if type is REWARD, will grant all items to user when roll this reward"""
    name: str | None = None
    """Reward name"""
    odds: float | None = None
    """Odds, automatic calculation based on weights."""
    type_: str | None = None
    """Reward type"""
    weight: int | None = None
    """Reward weight"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "LootBoxReward":
        return cls(
            loot_box_items=[BoxItem.from_dict(x) for x in d.get("lootBoxItems") or []],
            name=d.get("name"),
            odds=d.get("odds"),
            type_=d.get("type"),
            weight=d.get("weight"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.loot_box_items is not None:
            out["lootBoxItems"] = [x.to_dict() for x in self.loot_box_items]
        if self.name is not None:
            out["name"] = self.name
        if self.odds is not None:
            out["odds"] = self.odds
        if self.type_ is not None:
            out["type"] = self.type_
        if self.weight is not None:
            out["weight"] = self.weight
        return out
