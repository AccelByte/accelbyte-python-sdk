# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .order_model import Order


@dataclass(kw_only=True)
class OrderSyncResult:
    """Result of an order sync operation, including pagination state."""

    next_evaluated_key: str | None = None
    """Pagination key for retrieving the next page of sync results."""
    orders: list[Order] | None = None
    """List of orders returned in this sync result."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OrderSyncResult":
        return cls(
            next_evaluated_key=d.get("nextEvaluatedKey"),
            orders=[Order.from_dict(x) for x in d.get("orders") or []],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.next_evaluated_key is not None:
            out["nextEvaluatedKey"] = self.next_evaluated_key
        if self.orders is not None:
            out["orders"] = [x.to_dict() for x in self.orders]
        return out
