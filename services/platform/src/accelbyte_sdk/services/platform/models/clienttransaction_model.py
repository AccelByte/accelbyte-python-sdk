# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ClientTransaction:
    """Record of a client-side transaction, tracking the consumed amount and transaction identifier."""

    amount_consumed: int | None = None
    """Amount of currency consumed in this transaction, in the smallest currency unit."""
    client_transaction_id: str | None = None
    """Unique identifier for this client-side transaction."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ClientTransaction":
        return cls(
            amount_consumed=d.get("amountConsumed"),
            client_transaction_id=d.get("clientTransactionId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.amount_consumed is not None:
            out["amountConsumed"] = self.amount_consumed
        if self.client_transaction_id is not None:
            out["clientTransactionId"] = self.client_transaction_id
        return out
