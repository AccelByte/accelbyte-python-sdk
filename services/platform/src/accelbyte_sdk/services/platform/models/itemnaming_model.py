# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ItemNaming:
    """Concise store item record with name, type, SKU, and category path, used for display and filtering."""

    category_path: str | None = None
    """Store category path this item belongs to."""
    item_id: str
    """Unique identifier for this store item."""
    item_type: str
    """Type of store item (e.g. APP, COINS, INGAMEITEM, BUNDLE)."""
    name: str
    """Display name of the store item."""
    namespace: str
    """Game namespace."""
    season_type: str | None = None
    """Season pass type for season-related items (e.g. PASS, TIER)."""
    sku: str | None = None
    """Stock-keeping unit identifier for this item."""
    status: str | None = None
    """Publication status of this item. Valid values: ACTIVE, INACTIVE."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ItemNaming":
        return cls(
            category_path=d.get("categoryPath"),
            item_id=d.get("itemId"),
            item_type=d.get("itemType"),
            name=d.get("name"),
            namespace=d.get("namespace"),
            season_type=d.get("seasonType"),
            sku=d.get("sku"),
            status=d.get("status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.category_path is not None:
            out["categoryPath"] = self.category_path
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.item_type is not None:
            out["itemType"] = self.item_type
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.season_type is not None:
            out["seasonType"] = self.season_type
        if self.sku is not None:
            out["sku"] = self.sku
        if self.status is not None:
            out["status"] = self.status
        return out
