# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PaymentRequest:
    """A DTO for wallet's payment"""

    amount: int
    """Payment amount in the smallest currency unit (e.g. cents)."""
    metadata: dict[str, Any] | None = None
    """Additional fulfillment data attached to the payment request."""
    wallet_platform: str | None = None
    """Wallet platform, base on platform wallet rule to payment wallet"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PaymentRequest":
        return cls(
            amount=d.get("amount"),
            metadata=d.get("metadata"),
            wallet_platform=d.get("walletPlatform"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.amount is not None:
            out["amount"] = self.amount
        if self.metadata is not None:
            out["metadata"] = self.metadata
        if self.wallet_platform is not None:
            out["walletPlatform"] = self.wallet_platform
        return out
