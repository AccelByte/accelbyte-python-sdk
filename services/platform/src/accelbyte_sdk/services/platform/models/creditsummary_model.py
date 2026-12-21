# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CreditSummary:
    """Summary of a currency credit applied to a user's wallet."""

    amount: int
    """Amount credited, in the smallest currency unit."""
    currency_code: str | None = None
    """ISO 4217 currency code of the credited currency."""
    namespace: str
    """Game namespace"""
    user_id: str
    """AccelByte user ID"""
    wallet_id: str
    """Unique identifier of the wallet that received the credit."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CreditSummary":
        return cls(
            amount=d.get("amount"),
            currency_code=d.get("currencyCode"),
            namespace=d.get("namespace"),
            user_id=d.get("userId"),
            wallet_id=d.get("walletId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.amount is not None:
            out["amount"] = self.amount
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.user_id is not None:
            out["userId"] = self.user_id
        if self.wallet_id is not None:
            out["walletId"] = self.wallet_id
        return out
