# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class BoxItem:
    """An item included in an option box or loot box, with optional coin-specific duration and expiry settings."""

    count: int | None = None
    """Number of this item the user receives when opening the box."""
    duration: int | None = None
    """Duration in seconds after which this item expires once the user opens the box. Only available for OptionBox; supported item types: COINS."""
    end_date: str | None = None
    """Expiry datetime after which the user can no longer use this item once opening the box. Only available for OptionBox; supported item types: COINS."""
    item_id: str | None = None
    """Unique identifier for the item in this box."""
    item_sku: str | None = None
    """Stock-keeping unit code of the item in this box."""
    item_type: str | None = None
    """Type of item in this box."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "BoxItem":
        return cls(
            count=d.get("count"),
            duration=d.get("duration"),
            end_date=d.get("endDate"),
            item_id=d.get("itemId"),
            item_sku=d.get("itemSku"),
            item_type=d.get("itemType"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.count is not None:
            out["count"] = self.count
        if self.duration is not None:
            out["duration"] = self.duration
        if self.end_date is not None:
            out["endDate"] = self.end_date
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.item_sku is not None:
            out["itemSku"] = self.item_sku
        if self.item_type is not None:
            out["itemType"] = self.item_type
        return out
