# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PlatformWalletAggResponse:
    """Wallet balance summary for a user in a specific currency."""

    balance: int
    """User's wallet balance in the smallest currency unit."""
    currency_code: str
    """ISO 4217 currency code for the wallet."""
    currency_symbol: str
    """Currency symbol for the wallet currency."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PlatformWalletAggResponse":
        return cls(
            balance=d.get("balance"),
            currency_code=d.get("currencyCode"),
            currency_symbol=d.get("currencySymbol"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.balance is not None:
            out["balance"] = self.balance
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.currency_symbol is not None:
            out["currencySymbol"] = self.currency_symbol
        return out
