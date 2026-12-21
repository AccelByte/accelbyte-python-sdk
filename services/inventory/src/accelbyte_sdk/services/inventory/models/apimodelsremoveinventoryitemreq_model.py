# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsRemoveInventoryItemReq:
    """Request payload identifying a specific inventory item to remove from an inventory."""

    slot_id: str
    """Unique identifier of the slot holding the item to remove."""
    source_item_id: str
    """Unique identifier of the source item record to remove."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsRemoveInventoryItemReq":
        return cls(
            slot_id=d.get("slotId"),
            source_item_id=d.get("sourceItemId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.slot_id is not None:
            out["slotId"] = self.slot_id
        if self.source_item_id is not None:
            out["sourceItemId"] = self.source_item_id
        return out
