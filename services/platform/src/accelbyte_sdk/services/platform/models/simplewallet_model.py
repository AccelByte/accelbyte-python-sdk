# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .timelimitedbalance_model import TimeLimitedBalance


@dataclass(kw_only=True)
class SimpleWallet:
    """Simplified wallet record showing balance for a currency."""

    balance: int | None = None
    """Total wallet balance."""
    balance_origin: str | None = None
    """Origin of the wallet balance."""
    currency_code: str | None = None
    """ISO 4217 currency code for this wallet."""
    time_limited_balances: list[TimeLimitedBalance] | None = None
    """List of time-limited balance entries for this wallet."""
    wallet_id: str | None = None
    """Unique identifier for this wallet."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "SimpleWallet":
        return cls(
            balance=d.get("balance"),
            balance_origin=d.get("balanceOrigin"),
            currency_code=d.get("currencyCode"),
            time_limited_balances=[
                TimeLimitedBalance.from_dict(x)
                for x in d.get("timeLimitedBalances") or []
            ],
            wallet_id=d.get("walletId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.balance is not None:
            out["balance"] = self.balance
        if self.balance_origin is not None:
            out["balanceOrigin"] = self.balance_origin
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.time_limited_balances is not None:
            out["timeLimitedBalances"] = [
                x.to_dict() for x in self.time_limited_balances
            ]
        if self.wallet_id is not None:
            out["walletId"] = self.wallet_id
        return out
