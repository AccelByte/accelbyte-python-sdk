# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PaymentMethod:
    """Payment method available for completing a purchase."""

    name: str
    """Display name of the payment method."""
    payment_provider: str
    """Payment service provider for this method."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PaymentMethod":
        return cls(
            name=d.get("name"),
            payment_provider=d.get("paymentProvider"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.name is not None:
            out["name"] = self.name
        if self.payment_provider is not None:
            out["paymentProvider"] = self.payment_provider
        return out
