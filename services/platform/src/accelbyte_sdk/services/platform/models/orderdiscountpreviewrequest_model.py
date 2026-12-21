# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class OrderDiscountPreviewRequest:
    """Request to preview the final price of a store order after applying discount codes."""

    currency_code: str
    """Currency code, should match currency code in item region data"""
    discount_codes: list[str] | None = None
    """List of discount codes to preview. Between 1 and 10 codes. The system automatically merges duplicate codes."""
    discounted_price: int
    """Discounted price of order, this should match (item_discounted_price * quantity) if' +         'item discounted price is available, otherwise it should equal to (item_price * quantity) if item is not flexible bundle, ' +         'if item is flexible bundle, item discounted price should equal estimate discounted price."""
    item_id: str
    """Unique identifier for the item to preview pricing for."""
    price: int | None = None
    """Price of order, should match (item_price * quantity) if item is not flexible bundle, should use flexible estimate price if item is flexible bundle"""
    quantity: int
    """Quantity of item, min is 1, and will default use 1 and ignore this quantity field if item is flexible bundle"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OrderDiscountPreviewRequest":
        return cls(
            currency_code=d.get("currencyCode"),
            discount_codes=d.get("discountCodes", []),
            discounted_price=d.get("discountedPrice"),
            item_id=d.get("itemId"),
            price=d.get("price"),
            quantity=d.get("quantity"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.discount_codes is not None:
            out["discountCodes"] = self.discount_codes
        if self.discounted_price is not None:
            out["discountedPrice"] = self.discounted_price
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.price is not None:
            out["price"] = self.price
        if self.quantity is not None:
            out["quantity"] = self.quantity
        return out
