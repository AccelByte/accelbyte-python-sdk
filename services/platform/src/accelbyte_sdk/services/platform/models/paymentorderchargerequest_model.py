# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PaymentOrderChargeRequest:
    """Request to manually charge a payment order."""

    ext_tx_id: str | None = None
    """External transaction id"""
    payment_method: str | None = None
    """Payment method to use for charging."""
    payment_provider: str
    """Payment provider to use for charging."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PaymentOrderChargeRequest":
        return cls(
            ext_tx_id=d.get("extTxId"),
            payment_method=d.get("paymentMethod"),
            payment_provider=d.get("paymentProvider"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.ext_tx_id is not None:
            out["extTxId"] = self.ext_tx_id
        if self.payment_method is not None:
            out["paymentMethod"] = self.payment_method
        if self.payment_provider is not None:
            out["paymentProvider"] = self.payment_provider
        return out
