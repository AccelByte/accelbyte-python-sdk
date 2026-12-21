# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelsinventoryconfig_model import ApimodelsInventoryConfig


@dataclass(kw_only=True)
class ApimodelsPurchaseValidationItemReq:
    """Individual inventory item to validate during purchase processing."""

    bundled_qty: int
    """Number of units bundled with this purchased item."""
    entitlement_type: str
    """Entitlement category that determines how the purchased item is granted."""
    inventory_config: ApimodelsInventoryConfig
    item_id: str
    """Unique identifier for the catalog item being validated."""
    item_type: str
    """Inventory item type expected for the purchased item."""
    sku: str
    """Store SKU associated with the purchased item entitlement."""
    stackable: bool
    """Whether the granted item can stack with existing inventory entries."""
    use_count: int | None = None
    """Number of uses available when the granted item is consumable."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsPurchaseValidationItemReq":
        return cls(
            bundled_qty=d.get("bundledQty"),
            entitlement_type=d.get("entitlementType"),
            inventory_config=ApimodelsInventoryConfig.from_dict(d["inventoryConfig"])
            if d.get("inventoryConfig")
            else None,
            item_id=d.get("itemId"),
            item_type=d.get("itemType"),
            sku=d.get("sku"),
            stackable=d.get("stackable"),
            use_count=d.get("useCount"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.bundled_qty is not None:
            out["bundledQty"] = self.bundled_qty
        if self.entitlement_type is not None:
            out["entitlementType"] = self.entitlement_type
        if self.inventory_config is not None:
            out["inventoryConfig"] = self.inventory_config.to_dict()
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.item_type is not None:
            out["itemType"] = self.item_type
        if self.sku is not None:
            out["sku"] = self.sku
        if self.stackable is not None:
            out["stackable"] = self.stackable
        if self.use_count is not None:
            out["useCount"] = self.use_count
        return out
