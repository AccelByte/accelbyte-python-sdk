# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .transactionamountdetails_model import TransactionAmountDetails


@dataclass(kw_only=True)
class WalletTransactionInfo:
    """Details of a wallet transaction, including amount breakdown and currency."""

    amount: int
    """Transaction amount, it is absolute value."""
    balance_source: str | None = None
    """The source of credit"""
    created_at: str
    """Transaction created time"""
    currency_code: str
    """Transaction currency code"""
    metadata: dict[str, Any] | None = None
    """Wallet transaction metadata"""
    namespace: str
    """Wallet namespace"""
    operator: str
    """Operator userId or ClientId"""
    reason: str | None = None
    """Reason of the transaction"""
    transaction_amount_details: list[TransactionAmountDetails] | None = None
    """Breakdown of the transaction amount by wallet and origin."""
    updated_at: str
    """Transaction updated time"""
    user_id: str
    """Wallet owner's userId"""
    wallet_action: str | None = None
    """Action type, remove expired limited time balance will not have wallet action."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "WalletTransactionInfo":
        return cls(
            amount=d.get("amount"),
            balance_source=d.get("balanceSource"),
            created_at=d.get("createdAt"),
            currency_code=d.get("currencyCode"),
            metadata=d.get("metadata"),
            namespace=d.get("namespace"),
            operator=d.get("operator"),
            reason=d.get("reason"),
            transaction_amount_details=[
                TransactionAmountDetails.from_dict(x)
                for x in d.get("transactionAmountDetails") or []
            ],
            updated_at=d.get("updatedAt"),
            user_id=d.get("userId"),
            wallet_action=d.get("walletAction"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.amount is not None:
            out["amount"] = self.amount
        if self.balance_source is not None:
            out["balanceSource"] = self.balance_source
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.metadata is not None:
            out["metadata"] = self.metadata
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.operator is not None:
            out["operator"] = self.operator
        if self.reason is not None:
            out["reason"] = self.reason
        if self.transaction_amount_details is not None:
            out["transactionAmountDetails"] = [
                x.to_dict() for x in self.transaction_amount_details
            ]
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        if self.wallet_action is not None:
            out["walletAction"] = self.wallet_action
        return out
