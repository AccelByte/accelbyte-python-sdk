# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CreditRevocation:
    """Record of a virtual currency credit revocation, tracking the amount, strategy, and outcome."""

    amount: int | None = None
    """Amount revoked, in the smallest currency unit."""
    balance_origin: str | None = None
    """Origin of the balance to revoke."""
    currency_code: str | None = None
    """ISO 4217 currency code of the virtual currency to revoke."""
    custom_revocation: dict[str, Any] | None = None
    """Custom revocation configuration when strategy is CUSTOM."""
    reason: str | None = None
    """Reason for this revocation."""
    revocation_strategy: str | None = None
    """Strategy used to handle the revocation."""
    skipped: bool | None = None
    """Whether the system skipped this revocation."""
    status: str | None = None
    """Status of the revocation operation."""
    wallet_id: str | None = None
    """Unique identifier of the wallet from which the system revokes currency."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CreditRevocation":
        return cls(
            amount=d.get("amount"),
            balance_origin=d.get("balanceOrigin"),
            currency_code=d.get("currencyCode"),
            custom_revocation=d.get("customRevocation"),
            reason=d.get("reason"),
            revocation_strategy=d.get("revocationStrategy"),
            skipped=d.get("skipped"),
            status=d.get("status"),
            wallet_id=d.get("walletId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.amount is not None:
            out["amount"] = self.amount
        if self.balance_origin is not None:
            out["balanceOrigin"] = self.balance_origin
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.custom_revocation is not None:
            out["customRevocation"] = self.custom_revocation
        if self.reason is not None:
            out["reason"] = self.reason
        if self.revocation_strategy is not None:
            out["revocationStrategy"] = self.revocation_strategy
        if self.skipped is not None:
            out["skipped"] = self.skipped
        if self.status is not None:
            out["status"] = self.status
        if self.wallet_id is not None:
            out["walletId"] = self.wallet_id
        return out
