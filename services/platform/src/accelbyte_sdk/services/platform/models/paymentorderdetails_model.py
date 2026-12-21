# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PaymentOrderDetails:
    """Detailed information about a payment order, including pricing and status."""

    charging: bool
    """Whether the order charge is in progress."""
    currency_code: str
    """ISO 4217 currency code."""
    currency_symbol: str
    """Symbol for the currency (e.g., $, €)."""
    description: str | None = None
    """Order description"""
    display_name: str | None = None
    """Payment user display name"""
    price: str
    """Payment order price"""
    region: str | None = None
    """Payment user region"""
    sandbox: bool
    """Whether this order was placed in sandbox mode."""
    title: str
    """Order title"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PaymentOrderDetails":
        return cls(
            charging=d.get("charging"),
            currency_code=d.get("currencyCode"),
            currency_symbol=d.get("currencySymbol"),
            description=d.get("description"),
            display_name=d.get("displayName"),
            price=d.get("price"),
            region=d.get("region"),
            sandbox=d.get("sandbox"),
            title=d.get("title"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.charging is not None:
            out["charging"] = self.charging
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.currency_symbol is not None:
            out["currencySymbol"] = self.currency_symbol
        if self.description is not None:
            out["description"] = self.description
        if self.display_name is not None:
            out["displayName"] = self.display_name
        if self.price is not None:
            out["price"] = self.price
        if self.region is not None:
            out["region"] = self.region
        if self.sandbox is not None:
            out["sandbox"] = self.sandbox
        if self.title is not None:
            out["title"] = self.title
        return out
