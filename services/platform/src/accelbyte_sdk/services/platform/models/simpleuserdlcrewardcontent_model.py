# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .platformrewardcurrency_model import PlatformRewardCurrency
from .simpledlcrewarditem_model import SimpleDLCRewardItem


@dataclass(kw_only=True)
class SimpleUserDLCRewardContent:
    """Reward content granted from a DLC entitlement."""

    currency: PlatformRewardCurrency | None = None
    """Currency reward granted by this DLC."""
    item: SimpleDLCRewardItem | None = None
    """Item reward granted by this DLC."""
    obtained_at: str | None = None
    """Timestamp of DLC item acquisition. Format: ISO 8601 (RFC 3339)."""
    quantity: int | None = None
    """Quantity if type is ITEM, amount if type is CURRENCY"""
    type_: str | None = None
    """Reward type"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "SimpleUserDLCRewardContent":
        return cls(
            currency=PlatformRewardCurrency.from_dict(d["currency"])
            if d.get("currency")
            else None,
            item=SimpleDLCRewardItem.from_dict(d["item"]) if d.get("item") else None,
            obtained_at=d.get("obtainedAt"),
            quantity=d.get("quantity"),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.currency is not None:
            out["currency"] = self.currency.to_dict()
        if self.item is not None:
            out["item"] = self.item.to_dict()
        if self.obtained_at is not None:
            out["obtainedAt"] = self.obtained_at
        if self.quantity is not None:
            out["quantity"] = self.quantity
        if self.type_ is not None:
            out["type"] = self.type_
        return out
