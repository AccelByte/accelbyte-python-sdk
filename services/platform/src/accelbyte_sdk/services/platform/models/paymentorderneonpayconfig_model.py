# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PaymentOrderNeonPayConfig:
    """NeonPay-specific configuration for a payment order."""

    cancel_url: str
    """URL to redirect the user to if they cancel the payment."""
    success_url: str
    """URL to redirect the user to after successful payment."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PaymentOrderNeonPayConfig":
        return cls(
            cancel_url=d.get("cancelUrl"),
            success_url=d.get("successUrl"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.cancel_url is not None:
            out["cancelUrl"] = self.cancel_url
        if self.success_url is not None:
            out["successUrl"] = self.success_url
        return out
