# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class FulfillmentItem:
    """Item for a fulfillment operation."""

    extra_subscription_days: int | None = None
    """Additional subscription days to grant beyond the standard duration."""
    item_id: str | None = None
    """Unique identifier for the item to fulfill."""
    item_name: str | None = None
    """Display name of the item to fulfill."""
    item_sku: str | None = None
    """Stock-keeping unit identifier for the item to fulfill."""
    item_type: str | None = None
    """Type of item to fulfill. Valid values: APP, BUNDLE, CODE, COINS, EXTENSION, INGAMEITEM, LOOTBOX, MEDIA, OPTIONBOX, SEASON, SUBSCRIPTION."""
    quantity: int
    """Number of items to fulfill."""
    store_id: str | None = None
    """Draft store id, published store if omitted"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "FulfillmentItem":
        return cls(
            extra_subscription_days=d.get("extraSubscriptionDays"),
            item_id=d.get("itemId"),
            item_name=d.get("itemName"),
            item_sku=d.get("itemSku"),
            item_type=d.get("itemType"),
            quantity=d.get("quantity"),
            store_id=d.get("storeId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.extra_subscription_days is not None:
            out["extraSubscriptionDays"] = self.extra_subscription_days
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.item_name is not None:
            out["itemName"] = self.item_name
        if self.item_sku is not None:
            out["itemSku"] = self.item_sku
        if self.item_type is not None:
            out["itemType"] = self.item_type
        if self.quantity is not None:
            out["quantity"] = self.quantity
        if self.store_id is not None:
            out["storeId"] = self.store_id
        return out
