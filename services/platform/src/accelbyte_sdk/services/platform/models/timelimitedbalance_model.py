# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class TimeLimitedBalance:
    """Wallet balance with an expiry, including balance amount and source."""

    balance: int | None = None
    """Balance amount."""
    balance_source: str | None = None
    """Source of the balance, such as a purchase or grant."""
    expire_at: str | None = None
    """Balance expire time"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "TimeLimitedBalance":
        return cls(
            balance=d.get("balance"),
            balance_source=d.get("balanceSource"),
            expire_at=d.get("expireAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.balance is not None:
            out["balance"] = self.balance
        if self.balance_source is not None:
            out["balanceSource"] = self.balance_source
        if self.expire_at is not None:
            out["expireAt"] = self.expire_at
        return out
