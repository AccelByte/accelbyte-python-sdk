# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PaymentData:
    """Pricing breakdown for a payment, including discount and tax amounts."""

    discount_amount: int | None = None
    """Amount discounted from the subtotal."""
    discount_code: str | None = None
    """Discount code applied to the order."""
    subtotal_price: int | None = None
    """Order subtotal before tax and discounts."""
    tax: int | None = None
    """Tax amount applied to this payment."""
    total_price: int | None = None
    """Total payment amount including tax and after discounts."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PaymentData":
        return cls(
            discount_amount=d.get("discountAmount"),
            discount_code=d.get("discountCode"),
            subtotal_price=d.get("subtotalPrice"),
            tax=d.get("tax"),
            total_price=d.get("totalPrice"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.discount_amount is not None:
            out["discountAmount"] = self.discount_amount
        if self.discount_code is not None:
            out["discountCode"] = self.discount_code
        if self.subtotal_price is not None:
            out["subtotalPrice"] = self.subtotal_price
        if self.tax is not None:
            out["tax"] = self.tax
        if self.total_price is not None:
            out["totalPrice"] = self.total_price
        return out
