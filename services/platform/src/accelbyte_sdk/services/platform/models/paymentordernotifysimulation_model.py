# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PaymentOrderNotifySimulation:
    """Request to simulate a payment provider notification for testing."""

    amount: int | None = None
    """Payment amount to simulate."""
    currency_code: str
    """ISO 4217 currency code for the simulated payment."""
    notify_type: str
    """Type of notification event to simulate."""
    payment_provider: str
    """Payment provider whose notification to simulate."""
    sales_tax: int | None = None
    """SalesTax for xsolla"""
    vat: int | None = None
    """Vat for xsolla"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PaymentOrderNotifySimulation":
        return cls(
            amount=d.get("amount"),
            currency_code=d.get("currencyCode"),
            notify_type=d.get("notifyType"),
            payment_provider=d.get("paymentProvider"),
            sales_tax=d.get("salesTax"),
            vat=d.get("vat"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.amount is not None:
            out["amount"] = self.amount
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.notify_type is not None:
            out["notifyType"] = self.notify_type
        if self.payment_provider is not None:
            out["paymentProvider"] = self.payment_provider
        if self.sales_tax is not None:
            out["salesTax"] = self.sales_tax
        if self.vat is not None:
            out["vat"] = self.vat
        return out
