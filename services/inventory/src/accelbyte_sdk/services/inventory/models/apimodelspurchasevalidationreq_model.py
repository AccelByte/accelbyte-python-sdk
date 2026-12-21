# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelsinventoryconfig_model import ApimodelsInventoryConfig
from .apimodelspurchasevalidationitemreq_model import ApimodelsPurchaseValidationItemReq


@dataclass(kw_only=True)
class ApimodelsPurchaseValidationReq:
    """Request payload for validating whether a purchase can be granted into inventory."""

    entitlement_type: str | None = None
    """Entitlement category used to evaluate how the purchase should be granted."""
    inventory_config: ApimodelsInventoryConfig | None = None
    item_id: str
    """Unique identifier of the catalog item being purchased."""
    item_type: str
    """Inventory item type expected for the purchased entitlement."""
    items: list[ApimodelsPurchaseValidationItemReq] | None = None
    """List of individual item grant entries to validate for this purchase."""
    quantity: int
    """Quantity requested for the purchase transaction."""
    sku: str
    """Store SKU associated with the purchase being validated."""
    stackable: bool | None = None
    """Whether the purchased item should stack with an existing inventory entry."""
    use_count: int | None = None
    """Number of uses to assign when the purchased item is consumable."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsPurchaseValidationReq":
        return cls(
            entitlement_type=d.get("entitlementType"),
            inventory_config=ApimodelsInventoryConfig.from_dict(d["inventoryConfig"])
            if d.get("inventoryConfig")
            else None,
            item_id=d.get("itemId"),
            item_type=d.get("itemType"),
            items=[
                ApimodelsPurchaseValidationItemReq.from_dict(x)
                for x in d.get("items") or []
            ],
            quantity=d.get("quantity"),
            sku=d.get("sku"),
            stackable=d.get("stackable"),
            use_count=d.get("useCount"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.entitlement_type is not None:
            out["entitlementType"] = self.entitlement_type
        if self.inventory_config is not None:
            out["inventoryConfig"] = self.inventory_config.to_dict()
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.item_type is not None:
            out["itemType"] = self.item_type
        if self.items is not None:
            out["items"] = [x.to_dict() for x in self.items]
        if self.quantity is not None:
            out["quantity"] = self.quantity
        if self.sku is not None:
            out["sku"] = self.sku
        if self.stackable is not None:
            out["stackable"] = self.stackable
        if self.use_count is not None:
            out["useCount"] = self.use_count
        return out
