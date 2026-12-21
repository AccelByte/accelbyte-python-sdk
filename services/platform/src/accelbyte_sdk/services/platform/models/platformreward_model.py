# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .platformrewardcurrency_model import PlatformRewardCurrency
from .platformrewarditem_model import PlatformRewardItem


@dataclass(kw_only=True)
class PlatformReward:
    """Reward granted to a user, which can be a currency amount or an item."""

    currency: PlatformRewardCurrency | None = None
    """Currency reward details. Required when type is CURRENCY."""
    item: PlatformRewardItem | None = None
    """Item reward details. Required when type is ITEM; fulfilled by itemId or itemSku."""
    quantity: int | None = None
    """Quantity if type is ITEM, amount if type is CURRENCY"""
    type_: str | None = None
    """Reward type"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PlatformReward":
        return cls(
            currency=PlatformRewardCurrency.from_dict(d["currency"])
            if d.get("currency")
            else None,
            item=PlatformRewardItem.from_dict(d["item"]) if d.get("item") else None,
            quantity=d.get("quantity"),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.currency is not None:
            out["currency"] = self.currency.to_dict()
        if self.item is not None:
            out["item"] = self.item.to_dict()
        if self.quantity is not None:
            out["quantity"] = self.quantity
        if self.type_ is not None:
            out["type"] = self.type_
        return out
