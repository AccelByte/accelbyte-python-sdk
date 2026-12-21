# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class DebitByCurrencyCodeRequest:
    """A DTO for wallet's debit"""

    allow_overdraft: bool | None = None
    """Allow to debit wallet balance to negative value"""
    amount: int
    """Debit amount in the wallet's currency units."""
    balance_origin: str | None = None
    """Origin of the balance to debit. Determines which balance type the operation affects."""
    balance_source: str | None = None
    """Balance source, default is OTHER"""
    metadata: dict[str, Any] | None = None
    """Additional key-value data for the wallet transaction."""
    reason: str | None = None
    """Reason for the debit transaction."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DebitByCurrencyCodeRequest":
        return cls(
            allow_overdraft=d.get("allowOverdraft"),
            amount=d.get("amount"),
            balance_origin=d.get("balanceOrigin"),
            balance_source=d.get("balanceSource"),
            metadata=d.get("metadata"),
            reason=d.get("reason"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.allow_overdraft is not None:
            out["allowOverdraft"] = self.allow_overdraft
        if self.amount is not None:
            out["amount"] = self.amount
        if self.balance_origin is not None:
            out["balanceOrigin"] = self.balance_origin
        if self.balance_source is not None:
            out["balanceSource"] = self.balance_source
        if self.metadata is not None:
            out["metadata"] = self.metadata
        if self.reason is not None:
            out["reason"] = self.reason
        return out
