# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .additionaldata_model import AdditionalData


@dataclass(kw_only=True)
class BillingAccount:
    """Payment method and provider details for a subscription billing account."""

    additional_data: AdditionalData | None = None
    """Additional payment transaction metadata."""
    payment_method: str | None = None
    """Payment method used (e.g., credit card, digital wallet)."""
    payment_provider: str | None = None
    """Payment provider processing this subscription. Valid values: ADYEN, ALIPAY, CHECKOUT, NEONPAY, PAYPAL, STRIPE, WALLET, WXPAY, XSOLLA."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "BillingAccount":
        return cls(
            additional_data=AdditionalData.from_dict(d["additionalData"])
            if d.get("additionalData")
            else None,
            payment_method=d.get("paymentMethod"),
            payment_provider=d.get("paymentProvider"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.additional_data is not None:
            out["additionalData"] = self.additional_data.to_dict()
        if self.payment_method is not None:
            out["paymentMethod"] = self.payment_method
        if self.payment_provider is not None:
            out["paymentProvider"] = self.payment_provider
        return out
