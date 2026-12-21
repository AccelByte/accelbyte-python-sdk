# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CreditPayload:
    """Payload for a virtual currency credit operation."""

    balance_origin: str | None = None
    """Origin of the balance to credit."""
    count: int
    """Number of currency units to credit."""
    currency_code: str
    """ISO 4217 currency code of the virtual currency."""
    expire_at: str | None = None
    """Expiry timestamp for the credited balance. Format: ISO 8601."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CreditPayload":
        return cls(
            balance_origin=d.get("balanceOrigin"),
            count=d.get("count"),
            currency_code=d.get("currencyCode"),
            expire_at=d.get("expireAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.balance_origin is not None:
            out["balanceOrigin"] = self.balance_origin
        if self.count is not None:
            out["count"] = self.count
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.expire_at is not None:
            out["expireAt"] = self.expire_at
        return out
