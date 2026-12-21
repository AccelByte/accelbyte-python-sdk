# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .paymentorderneonpayconfig_model import PaymentOrderNeonPayConfig


@dataclass(kw_only=True)
class PaymentURLCreate:
    """Request to create a payment URL for a payment order."""

    neon_pay_config: PaymentOrderNeonPayConfig | None = None
    """NeonPay-specific configuration for this payment URL."""
    payment_order_no: str
    """Unique payment order number to generate a URL for."""
    payment_provider: str
    """Payment service provider to use for this URL."""
    return_url: str | None = None
    """URL to redirect the user to after payment is complete."""
    ui: str | None = None
    """Ui, custom json string, ignore if payment provider not support or invalid setting."""
    zip_code: str | None = None
    """Payment zipCode"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PaymentURLCreate":
        return cls(
            neon_pay_config=PaymentOrderNeonPayConfig.from_dict(d["neonPayConfig"])
            if d.get("neonPayConfig")
            else None,
            payment_order_no=d.get("paymentOrderNo"),
            payment_provider=d.get("paymentProvider"),
            return_url=d.get("returnUrl"),
            ui=d.get("ui"),
            zip_code=d.get("zipCode"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.neon_pay_config is not None:
            out["neonPayConfig"] = self.neon_pay_config.to_dict()
        if self.payment_order_no is not None:
            out["paymentOrderNo"] = self.payment_order_no
        if self.payment_provider is not None:
            out["paymentProvider"] = self.payment_provider
        if self.return_url is not None:
            out["returnUrl"] = self.return_url
        if self.ui is not None:
            out["ui"] = self.ui
        if self.zip_code is not None:
            out["zipCode"] = self.zip_code
        return out
