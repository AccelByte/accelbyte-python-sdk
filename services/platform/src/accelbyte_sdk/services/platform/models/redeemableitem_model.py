# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RedeemableItem:
    """Item that can be granted through campaign code redemption."""

    extra_subscription_days: int | None = None
    """Extra subscription days if the item is a subscription, 0 by default"""
    item_id: str
    """The redeemable item id"""
    item_name: str
    """The redeemable item name"""
    quantity: int | None = None
    """The redeemable item quantity, 1 for default"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RedeemableItem":
        return cls(
            extra_subscription_days=d.get("extraSubscriptionDays"),
            item_id=d.get("itemId"),
            item_name=d.get("itemName"),
            quantity=d.get("quantity"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.extra_subscription_days is not None:
            out["extraSubscriptionDays"] = self.extra_subscription_days
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.item_name is not None:
            out["itemName"] = self.item_name
        if self.quantity is not None:
            out["quantity"] = self.quantity
        return out
