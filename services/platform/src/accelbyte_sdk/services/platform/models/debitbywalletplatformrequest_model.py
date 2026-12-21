# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class DebitByWalletPlatformRequest:
    """Request to debit a wallet balance associated with a specific gaming platform."""

    amount: int
    """Debit amount in the wallet's currency units."""
    debit_balance_source: str | None = None
    """Source of the balance to debit. Defaults to OTHER."""
    metadata: dict[str, Any] | None = None
    """Additional key-value data for the wallet transaction."""
    reason: str | None = None
    """Reason for the debit transaction."""
    wallet_platform: str | None = None
    """WalletPlatform source, default is OTHER"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DebitByWalletPlatformRequest":
        return cls(
            amount=d.get("amount"),
            debit_balance_source=d.get("debitBalanceSource"),
            metadata=d.get("metadata"),
            reason=d.get("reason"),
            wallet_platform=d.get("walletPlatform"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.amount is not None:
            out["amount"] = self.amount
        if self.debit_balance_source is not None:
            out["debitBalanceSource"] = self.debit_balance_source
        if self.metadata is not None:
            out["metadata"] = self.metadata
        if self.reason is not None:
            out["reason"] = self.reason
        if self.wallet_platform is not None:
            out["walletPlatform"] = self.wallet_platform
        return out
