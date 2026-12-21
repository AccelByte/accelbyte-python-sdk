# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .rewardcurrency_model import RewardCurrency
from .image_model import Image


@dataclass(kw_only=True)
class RewardUpdate:
    """A DTO object for updating reward API call."""

    currency: RewardCurrency | None = None
    """Currency, required when reward type is CURRENCY"""
    image: Image | None = None
    """Thumbnail image displayed for the reward."""
    item_id: str | None = None
    """Unique identifier of the item granted as this reward. Required when type is ITEM. The item type must be one of: INGAMEITEM, COINS, BUNDLE."""
    null_fields: list[str] | None = None
    """List of field names to explicitly set to null in this update."""
    quantity: int | None = None
    """Item quantity or Currency amount, default 1"""
    type_: str | None = None
    """Type, at current only support ITEM"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RewardUpdate":
        return cls(
            currency=RewardCurrency.from_dict(d["currency"])
            if d.get("currency")
            else None,
            image=Image.from_dict(d["image"]) if d.get("image") else None,
            item_id=d.get("itemId"),
            null_fields=d.get("nullFields", []),
            quantity=d.get("quantity"),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.currency is not None:
            out["currency"] = self.currency.to_dict()
        if self.image is not None:
            out["image"] = self.image.to_dict()
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.null_fields is not None:
            out["nullFields"] = self.null_fields
        if self.quantity is not None:
            out["quantity"] = self.quantity
        if self.type_ is not None:
            out["type"] = self.type_
        return out
