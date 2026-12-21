# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .purchasecondition_model import PurchaseCondition


@dataclass(kw_only=True)
class PurchaseConditionUpdate:
    """Request to create or update a purchase condition for an item."""

    purchase_condition: PurchaseCondition | None = None
    """Updated purchase condition to apply to the item."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PurchaseConditionUpdate":
        return cls(
            purchase_condition=PurchaseCondition.from_dict(d["purchaseCondition"])
            if d.get("purchaseCondition")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.purchase_condition is not None:
            out["purchaseCondition"] = self.purchase_condition.to_dict()
        return out
