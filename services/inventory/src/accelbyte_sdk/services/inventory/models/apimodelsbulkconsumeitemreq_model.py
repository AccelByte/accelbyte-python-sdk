# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsBulkConsumeItemReq:
    options: list[str] | None = None
    """Selected item IDs used when consuming an OPTIONBOX item."""
    qty: int
    """Quantity of the item to consume."""
    slot_id: str
    """Unique identifier for the slot that contains the item to consume."""
    source_item_id: str
    """Unique identifier for the source item associated with the inventory item to consume."""
    transaction_id: str | None = None
    """Optional client-supplied identifier. Retrying this exact item with the same transactionId will not consume it a second time."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsBulkConsumeItemReq":
        return cls(
            options=d.get("options", []),
            qty=d.get("qty"),
            slot_id=d.get("slotId"),
            source_item_id=d.get("sourceItemId"),
            transaction_id=d.get("transactionId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.options is not None:
            out["options"] = self.options
        if self.qty is not None:
            out["qty"] = self.qty
        if self.slot_id is not None:
            out["slotId"] = self.slot_id
        if self.source_item_id is not None:
            out["sourceItemId"] = self.source_item_id
        if self.transaction_id is not None:
            out["transactionId"] = self.transaction_id
        return out
