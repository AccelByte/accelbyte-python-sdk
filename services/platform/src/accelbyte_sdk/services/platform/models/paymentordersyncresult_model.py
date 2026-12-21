# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .paymentorder_model import PaymentOrder


@dataclass(kw_only=True)
class PaymentOrderSyncResult:
    """Result of a payment order sync operation, including pagination state."""

    next_evaluated_key: str | None = None
    """Pagination key for retrieving the next page of sync results."""
    payment_orders: list[PaymentOrder] | None = None
    """List of payment orders returned in this sync result."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PaymentOrderSyncResult":
        return cls(
            next_evaluated_key=d.get("nextEvaluatedKey"),
            payment_orders=[
                PaymentOrder.from_dict(x) for x in d.get("paymentOrders") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.next_evaluated_key is not None:
            out["nextEvaluatedKey"] = self.next_evaluated_key
        if self.payment_orders is not None:
            out["paymentOrders"] = [x.to_dict() for x in self.payment_orders]
        return out
