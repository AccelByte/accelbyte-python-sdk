# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .currencysummary_model import CurrencySummary


@dataclass(kw_only=True)
class InvoiceCurrencySummary:
    """Invoice totals for a single currency, including sales volume, subtotal, total price, and tax."""

    currency: CurrencySummary
    """Currency details for this invoice summary."""
    sales_volume: int
    """Total number of units sold in this currency."""
    subtotal_price: int
    """Subtotal price before tax in this currency, in the smallest currency unit."""
    total_price: int
    """Total price including tax in this currency, in the smallest currency unit."""
    total_tax: int
    """Total tax amount in this currency, in the smallest currency unit."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "InvoiceCurrencySummary":
        return cls(
            currency=CurrencySummary.from_dict(d["currency"])
            if d.get("currency")
            else None,
            sales_volume=d.get("salesVolume"),
            subtotal_price=d.get("subtotalPrice"),
            total_price=d.get("totalPrice"),
            total_tax=d.get("totalTax"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.currency is not None:
            out["currency"] = self.currency.to_dict()
        if self.sales_volume is not None:
            out["salesVolume"] = self.sales_volume
        if self.subtotal_price is not None:
            out["subtotalPrice"] = self.subtotal_price
        if self.total_price is not None:
            out["totalPrice"] = self.total_price
        if self.total_tax is not None:
            out["totalTax"] = self.total_tax
        return out
