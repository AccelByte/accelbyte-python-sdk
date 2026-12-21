# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .walletinfo_model import WalletInfo


@dataclass(kw_only=True)
class CurrencyWallet:
    """User's wallet for a specific virtual currency, including balance and wallet entries."""

    balance: int
    """Total balance, include time-limited balance"""
    currency_code: str
    """ISO 4217 currency code for this wallet."""
    currency_symbol: str
    """Display symbol for the currency."""
    namespace: str
    """Wallet namespace"""
    total_permanent_balance: int | None = None
    """Total non-expiring balance in this wallet, in the smallest currency unit."""
    total_time_limited_balance: int | None = None
    """Total time-limited balance in this wallet, in the smallest currency unit."""
    user_id: str
    """AccelByte user ID"""
    wallet_infos: list[WalletInfo] | None = None
    """Wallets balances info"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CurrencyWallet":
        return cls(
            balance=d.get("balance"),
            currency_code=d.get("currencyCode"),
            currency_symbol=d.get("currencySymbol"),
            namespace=d.get("namespace"),
            total_permanent_balance=d.get("totalPermanentBalance"),
            total_time_limited_balance=d.get("totalTimeLimitedBalance"),
            user_id=d.get("userId"),
            wallet_infos=[WalletInfo.from_dict(x) for x in d.get("walletInfos") or []],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.balance is not None:
            out["balance"] = self.balance
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.currency_symbol is not None:
            out["currencySymbol"] = self.currency_symbol
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.total_permanent_balance is not None:
            out["totalPermanentBalance"] = self.total_permanent_balance
        if self.total_time_limited_balance is not None:
            out["totalTimeLimitedBalance"] = self.total_time_limited_balance
        if self.user_id is not None:
            out["userId"] = self.user_id
        if self.wallet_infos is not None:
            out["walletInfos"] = [x.to_dict() for x in self.wallet_infos]
        return out
