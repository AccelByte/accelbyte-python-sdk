# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PaymentURL:
    """Payment URL details for redirecting the user to a payment provider."""

    payment_provider: str
    """Payment service provider for this URL."""
    payment_type: str
    """Type of payment flow for this URL."""
    payment_url: str | None = None
    """URL to redirect the user to for payment."""
    return_url: str | None = None
    """URL to redirect the user to after payment is complete."""
    session_data: str | None = None
    """Adyen session data"""
    session_id: str | None = None
    """Adyen session id"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PaymentURL":
        return cls(
            payment_provider=d.get("paymentProvider"),
            payment_type=d.get("paymentType"),
            payment_url=d.get("paymentUrl"),
            return_url=d.get("returnUrl"),
            session_data=d.get("sessionData"),
            session_id=d.get("sessionId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.payment_provider is not None:
            out["paymentProvider"] = self.payment_provider
        if self.payment_type is not None:
            out["paymentType"] = self.payment_type
        if self.payment_url is not None:
            out["paymentUrl"] = self.payment_url
        if self.return_url is not None:
            out["returnUrl"] = self.return_url
        if self.session_data is not None:
            out["sessionData"] = self.session_data
        if self.session_id is not None:
            out["sessionId"] = self.session_id
        return out
