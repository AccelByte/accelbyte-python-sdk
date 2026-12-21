# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .walletinfo_model import WalletInfo


@dataclass(kw_only=True)
class PlatformWallet:
    """Platform wallet with balance details for a user."""

    balance: int
    """Total balance, include effective time-limited balance"""
    currency_code: str
    """ISO 4217 currency code for this wallet."""
    currency_symbol: str
    """Symbol for the wallet's currency."""
    id_: str | None = None
    """Unique identifier for this wallet."""
    namespace: str
    """Platform wallet namespace"""
    status: str | None = None
    """Current status of the wallet."""
    transaction_id: str | None = None
    """Unique identifier for the latest transaction on this wallet."""
    user_id: str
    """AccelByte user ID."""
    wallet_infos: list[WalletInfo] | None = None
    """Wallets balances info"""
    wallet_status: str | None = None
    """Current status of the wallet. Valid values: ACTIVE, INACTIVE."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PlatformWallet":
        return cls(
            balance=d.get("balance"),
            currency_code=d.get("currencyCode"),
            currency_symbol=d.get("currencySymbol"),
            id_=d.get("id"),
            namespace=d.get("namespace"),
            status=d.get("status"),
            transaction_id=d.get("transactionId"),
            user_id=d.get("userId"),
            wallet_infos=[WalletInfo.from_dict(x) for x in d.get("walletInfos") or []],
            wallet_status=d.get("walletStatus"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.balance is not None:
            out["balance"] = self.balance
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.currency_symbol is not None:
            out["currencySymbol"] = self.currency_symbol
        if self.id_ is not None:
            out["id"] = self.id_
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.status is not None:
            out["status"] = self.status
        if self.transaction_id is not None:
            out["transactionId"] = self.transaction_id
        if self.user_id is not None:
            out["userId"] = self.user_id
        if self.wallet_infos is not None:
            out["walletInfos"] = [x.to_dict() for x in self.wallet_infos]
        if self.wallet_status is not None:
            out["walletStatus"] = self.wallet_status
        return out
