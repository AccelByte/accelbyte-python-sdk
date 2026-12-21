# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class OrderBundleItemInfo:
    """Details of a bundle item included in an order, with quantity and purchase status."""

    discounted_price: int
    """Current available discounted price per item"""
    item_id: str
    """Unique identifier for the bundle item."""
    item_name: str
    """Display name of the bundle item."""
    item_sku: str
    """SKU of the bundle item."""
    price: int
    """Current available price per item"""
    purchased: bool | None = None
    """Whether the order has fulfilled this bundle item."""
    quantity: int | None = None
    """Number of units of this bundle item included in the order."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OrderBundleItemInfo":
        return cls(
            discounted_price=d.get("discountedPrice"),
            item_id=d.get("itemId"),
            item_name=d.get("itemName"),
            item_sku=d.get("itemSku"),
            price=d.get("price"),
            purchased=d.get("purchased"),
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
        if self.price is not None:
            out["price"] = self.price
        if self.purchased is not None:
            out["purchased"] = self.purchased
        if self.quantity is not None:
            out["quantity"] = self.quantity
        return out
