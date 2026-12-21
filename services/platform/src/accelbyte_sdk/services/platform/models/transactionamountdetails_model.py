# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class TransactionAmountDetails:
    """Breakdown of transaction amounts by wallet and origin."""

    amount: int | None = None
    """Amount used in this part of the transaction."""
    expire_at: str | None = None
    """Timestamp when this balance amount expires. Format: ISO 8601."""
    origin: str | None = None
    """Origin of the funds used in the transaction."""
    wallet_id: str | None = None
    """Unique identifier for the wallet."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "TransactionAmountDetails":
        return cls(
            amount=d.get("amount"),
            expire_at=d.get("expireAt"),
            origin=d.get("origin"),
            wallet_id=d.get("walletId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.amount is not None:
            out["amount"] = self.amount
        if self.expire_at is not None:
            out["expireAt"] = self.expire_at
        if self.origin is not None:
            out["origin"] = self.origin
        if self.wallet_id is not None:
            out["walletId"] = self.wallet_id
        return out
