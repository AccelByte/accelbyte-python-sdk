# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class SubItemAvailablePrice:
    """Available price for a sub-item, including item details and quantity."""

    discounted_price: int
    """Current discounted price per item"""
    item_id: str
    """Unique identifier for the item."""
    item_name: str
    """Display name of the item."""
    item_sku: str
    """SKU of the item."""
    owned: bool | None = None
    """Whether owns this durable item id, consumable item is always false or null."""
    price: int
    """Full price per item"""
    quantity: int | None = None
    """Number of units available at this price."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "SubItemAvailablePrice":
        return cls(
            discounted_price=d.get("discountedPrice"),
            item_id=d.get("itemId"),
            item_name=d.get("itemName"),
            item_sku=d.get("itemSku"),
            owned=d.get("owned"),
            price=d.get("price"),
            quantity=d.get("quantity"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.discounted_price is not None:
            out["discountedPrice"] = self.discounted_price
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.item_name is not None:
            out["itemName"] = self.item_name
        if self.item_sku is not None:
            out["itemSku"] = self.item_sku
        if self.owned is not None:
            out["owned"] = self.owned
        if self.price is not None:
            out["price"] = self.price
        if self.quantity is not None:
            out["quantity"] = self.quantity
        return out
