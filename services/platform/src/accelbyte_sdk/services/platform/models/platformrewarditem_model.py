# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PlatformRewardItem:
    """Item details for a platform reward."""

    item_id: str | None = None
    """Unique identifier for the reward item."""
    item_name: str | None = None
    """Display name of the reward item."""
    item_sku: str | None = None
    """SKU of the reward item."""
    item_type: str | None = None
    """Type of the reward item."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PlatformRewardItem":
        return cls(
            item_id=d.get("itemId"),
            item_name=d.get("itemName"),
            item_sku=d.get("itemSku"),
            item_type=d.get("itemType"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.item_name is not None:
            out["itemName"] = self.item_name
        if self.item_sku is not None:
            out["itemSku"] = self.item_sku
        if self.item_type is not None:
            out["itemType"] = self.item_type
        return out
