# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .timelimitedbalance_model import TimeLimitedBalance


@dataclass(kw_only=True)
class WalletInfo:
    """Wallet details for a user, including balances and currency information."""

    balance: int
    """Total balance, include effective time-limited balance"""
    balance_origin: str
    """Origin of the wallet balance, such as a system grant or purchase."""
    created_at: str
    """Timestamp when the wallet was created. Format: ISO 8601."""
    currency_code: str
    """Currency code of the wallet."""
    currency_symbol: str
    """Display symbol for the currency."""
    id_: str
    """Wallet id"""
    namespace: str
    """Wallet namespace"""
    status: str
    """Status of the wallet. Valid values: ACTIVE, INACTIVE."""
    time_limited_balances: list[TimeLimitedBalance] | None = None
    """Time-limited balances info"""
    total_permanent_balance: int | None = None
    """Total balance that does not expire."""
    total_time_limited_balance: int | None = None
    """Total balance that will expire."""
    updated_at: str
    """Timestamp when the wallet was last updated. Format: ISO 8601."""
    user_id: str
    """AccelByte user ID of the wallet owner."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "WalletInfo":
        return cls(
            balance=d.get("balance"),
            balance_origin=d.get("balanceOrigin"),
            created_at=d.get("createdAt"),
            currency_code=d.get("currencyCode"),
            currency_symbol=d.get("currencySymbol"),
            id_=d.get("id"),
            namespace=d.get("namespace"),
            status=d.get("status"),
            time_limited_balances=[
                TimeLimitedBalance.from_dict(x)
                for x in d.get("timeLimitedBalances") or []
            ],
            total_permanent_balance=d.get("totalPermanentBalance"),
            total_time_limited_balance=d.get("totalTimeLimitedBalance"),
            updated_at=d.get("updatedAt"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.balance is not None:
            out["balance"] = self.balance
        if self.balance_origin is not None:
            out["balanceOrigin"] = self.balance_origin
        if self.created_at is not None:
            out["createdAt"] = self.created_at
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
        if self.time_limited_balances is not None:
            out["timeLimitedBalances"] = [
                x.to_dict() for x in self.time_limited_balances
            ]
        if self.total_permanent_balance is not None:
            out["totalPermanentBalance"] = self.total_permanent_balance
        if self.total_time_limited_balance is not None:
            out["totalTimeLimitedBalance"] = self.total_time_limited_balance
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
