# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsTradeItemResp:
    """Response payload describing an item entry produced by an inventory trade."""

    id_: str
    """Unique identifier of the traded inventory item record."""
    qty: int
    """Quantity of the item represented by this trade response entry."""
    slot_id: str
    """Unique identifier of the inventory slot associated with the traded item."""
    source_item_id: str
    """Unique identifier of the source item record associated with the traded item."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsTradeItemResp":
        return cls(
            id_=d.get("id"),
            qty=d.get("qty"),
            slot_id=d.get("slotId"),
            source_item_id=d.get("sourceItemId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.id_ is not None:
            out["id"] = self.id_
        if self.qty is not None:
            out["qty"] = self.qty
        if self.slot_id is not None:
            out["slotId"] = self.slot_id
        if self.source_item_id is not None:
            out["sourceItemId"] = self.source_item_id
        return out
