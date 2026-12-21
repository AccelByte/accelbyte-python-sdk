# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .deductiondetail_model import DeductionDetail


@dataclass(kw_only=True)
class OrderDiscountPreviewResponse:
    """Preview of the final order price after applying the specified discount codes."""

    deduction: int
    """Total deduction amount. The order final price equals the discounted price minus this value."""
    deduction_details: list[DeductionDetail] | None = None
    """Deduction details, include every discount code actual deducted value"""
    discounted_price: int
    """Discounted price of order."""
    final_price: int | None = None
    """Final price after all discounts and deductions, in the smallest currency unit."""
    item_id: str
    """Unique identifier for the store item in this preview."""
    price: int | None = None
    """Price of order, should match (item_price * quantity) if item is not flexible bundle, should use flexible estimate price if item is flexible bundle"""
    quantity: int
    """Quantity of item, min is 1, and will default use 1 and ignore this quantity field if item is flexible bundle"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OrderDiscountPreviewResponse":
        return cls(
            deduction=d.get("deduction"),
            deduction_details=[
                DeductionDetail.from_dict(x) for x in d.get("deductionDetails") or []
            ],
            discounted_price=d.get("discountedPrice"),
            final_price=d.get("finalPrice"),
            item_id=d.get("itemId"),
            price=d.get("price"),
            quantity=d.get("quantity"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.deduction is not None:
            out["deduction"] = self.deduction
        if self.deduction_details is not None:
            out["deductionDetails"] = [x.to_dict() for x in self.deduction_details]
        if self.discounted_price is not None:
            out["discountedPrice"] = self.discounted_price
        if self.final_price is not None:
            out["finalPrice"] = self.final_price
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.price is not None:
            out["price"] = self.price
        if self.quantity is not None:
            out["quantity"] = self.quantity
        return out
