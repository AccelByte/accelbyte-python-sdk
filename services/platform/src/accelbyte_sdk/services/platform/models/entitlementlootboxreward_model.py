# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class EntitlementLootBoxReward:
    """Reward item from a loot box entitlement, including the item and quantity."""

    count: int | None = None
    """Number of items in this loot box reward."""
    item_id: str | None = None
    """Unique identifier for the reward item."""
    item_sku: str | None = None
    """Stock-keeping unit identifier for the reward item."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "EntitlementLootBoxReward":
        return cls(
            count=d.get("count"),
            item_id=d.get("itemId"),
            item_sku=d.get("itemSku"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.count is not None:
            out["count"] = self.count
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.item_sku is not None:
            out["itemSku"] = self.item_sku
        return out
