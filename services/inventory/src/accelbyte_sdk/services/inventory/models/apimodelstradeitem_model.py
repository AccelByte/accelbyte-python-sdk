# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsTradeItem:
    """Request payload identifying an item and quantity to trade between inventories."""

    qty: int
    """Quantity of the item to include in the trade."""
    slot_id: str
    """Unique identifier of the inventory slot holding the item being traded."""
    source_item_id: str
    """Unique identifier of the source item record included in the trade."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsTradeItem":
        return cls(
            qty=d.get("qty"),
            slot_id=d.get("slotId"),
            source_item_id=d.get("sourceItemId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.qty is not None:
            out["qty"] = self.qty
        if self.slot_id is not None:
            out["slotId"] = self.slot_id
        if self.source_item_id is not None:
            out["sourceItemId"] = self.source_item_id
        return out
