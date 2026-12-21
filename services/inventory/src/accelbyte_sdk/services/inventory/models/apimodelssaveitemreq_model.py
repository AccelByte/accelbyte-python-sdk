# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsSaveItemReq:
    """Request payload for saving an item into a user's inventory using an inventory configuration code."""

    custom_attributes: dict[str, Any]
    """Custom item attributes supplied by the caller to store on the saved item."""
    inventory_configuration_code: str
    """Inventory configuration code identifying which inventory type should receive the saved item."""
    qty: int
    """Quantity of the item to save."""
    server_custom_attributes: dict[str, Any]
    """Server-managed custom attributes to persist alongside the saved item."""
    slot_id: str
    """Unique identifier of the slot where the item should be stored."""
    slot_used: int
    """Number of inventory slots consumed by the saved item."""
    source: str
    """Origin of the item being saved into inventory."""
    source_item_id: str
    """Unique identifier of the source item record associated with this save request."""
    tags: list[str]
    """Tags to associate with the saved inventory item."""
    type_: str
    """Inventory item type to assign to the saved item."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsSaveItemReq":
        return cls(
            custom_attributes=d.get("customAttributes"),
            inventory_configuration_code=d.get("inventoryConfigurationCode"),
            qty=d.get("qty"),
            server_custom_attributes=d.get("serverCustomAttributes"),
            slot_id=d.get("slotId"),
            slot_used=d.get("slotUsed"),
            source=d.get("source"),
            source_item_id=d.get("sourceItemId"),
            tags=d.get("tags", []),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.custom_attributes is not None:
            out["customAttributes"] = self.custom_attributes
        if self.inventory_configuration_code is not None:
            out["inventoryConfigurationCode"] = self.inventory_configuration_code
        if self.qty is not None:
            out["qty"] = self.qty
        if self.server_custom_attributes is not None:
            out["serverCustomAttributes"] = self.server_custom_attributes
        if self.slot_id is not None:
            out["slotId"] = self.slot_id
        if self.slot_used is not None:
            out["slotUsed"] = self.slot_used
        if self.source is not None:
            out["source"] = self.source
        if self.source_item_id is not None:
            out["sourceItemId"] = self.source_item_id
        if self.tags is not None:
            out["tags"] = self.tags
        if self.type_ is not None:
            out["type"] = self.type_
        return out
