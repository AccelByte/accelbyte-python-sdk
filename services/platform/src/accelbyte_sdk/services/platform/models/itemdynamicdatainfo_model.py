# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ItemDynamicDataInfo:
    """Runtime data for a store item, including stock availability and per-user purchase limits."""

    available_count: int
    """The available count of this item, -1 means UNLIMITED, corresponding to maxCount"""
    item_id: str
    """Unique identifier for this store item."""
    namespace: str
    """Game namespace."""
    user_available_count: int
    """The available count of this item for current user, -1 means UNLIMITED, corresponding to maxCountPerUser"""
    user_purchase_limit: int
    """Maximum number of times a user can purchase this item. -1 means unlimited."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ItemDynamicDataInfo":
        return cls(
            available_count=d.get("availableCount"),
            item_id=d.get("itemId"),
            namespace=d.get("namespace"),
            user_available_count=d.get("userAvailableCount"),
            user_purchase_limit=d.get("userPurchaseLimit"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.available_count is not None:
            out["availableCount"] = self.available_count
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.user_available_count is not None:
            out["userAvailableCount"] = self.user_available_count
        if self.user_purchase_limit is not None:
            out["userPurchaseLimit"] = self.user_purchase_limit
        return out
