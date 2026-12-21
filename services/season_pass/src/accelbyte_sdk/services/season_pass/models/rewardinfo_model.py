# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .rewardcurrency_model import RewardCurrency
from .image_model import Image


@dataclass(kw_only=True)
class RewardInfo:
    """A DTO object for reward info."""

    code: str
    """Unique code identifying the reward within the season."""
    currency: RewardCurrency | None = None
    """Currency, required when reward type is CURRENCY"""
    image: Image | None = None
    """Thumbnail image displayed for the reward."""
    item_id: str | None = None
    """Unique identifier of the item granted as this reward. Present when type is ITEM."""
    item_name: str | None = None
    """Display name of the item granted as this reward. Present when type is ITEM."""
    item_sku: str | None = None
    """SKU of the item granted as this reward. Present when type is ITEM."""
    item_type: str | None = None
    """Item category for this reward. Present when type is ITEM."""
    namespace: str
    """Namespace the reward belongs to."""
    quantity: int | None = None
    """Item quantity or Currency amount, default 1"""
    season_id: str
    """Unique identifier of the season this reward belongs to."""
    type_: str
    """Reward category. Valid values: CURRENCY, ITEM."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RewardInfo":
        return cls(
            code=d.get("code"),
            currency=RewardCurrency.from_dict(d["currency"])
            if d.get("currency")
            else None,
            image=Image.from_dict(d["image"]) if d.get("image") else None,
            item_id=d.get("itemId"),
            item_name=d.get("itemName"),
            item_sku=d.get("itemSku"),
            item_type=d.get("itemType"),
            namespace=d.get("namespace"),
            quantity=d.get("quantity"),
            season_id=d.get("seasonId"),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.code is not None:
            out["code"] = self.code
        if self.currency is not None:
            out["currency"] = self.currency.to_dict()
        if self.image is not None:
            out["image"] = self.image.to_dict()
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.item_name is not None:
            out["itemName"] = self.item_name
        if self.item_sku is not None:
            out["itemSku"] = self.item_sku
        if self.item_type is not None:
            out["itemType"] = self.item_type
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.quantity is not None:
            out["quantity"] = self.quantity
        if self.season_id is not None:
            out["seasonId"] = self.season_id
        if self.type_ is not None:
            out["type"] = self.type_
        return out
