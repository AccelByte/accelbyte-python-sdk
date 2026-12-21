# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ImportStoreItemInfo:
    """Store item reference within an import operation, including type, category, and localization data."""

    category_path: str | None = None
    """Store category path this item belongs to (e.g. /weapons/rifles)."""
    item_id: str | None = None
    """Unique identifier for this store item."""
    item_type: str
    """Type of store item (e.g. APP, COINS, INGAMEITEM, BUNDLE, CODE, SUBSCRIPTION)."""
    localizations: dict[str, Any] | None = None
    """Localized display data for this item, keyed by BCP 47 language tag."""
    name: str | None = None
    """Display name of the store item."""
    sku: str | None = None
    """Stock-keeping unit identifier for this item."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ImportStoreItemInfo":
        return cls(
            category_path=d.get("categoryPath"),
            item_id=d.get("itemId"),
            item_type=d.get("itemType"),
            localizations=d.get("localizations"),
            name=d.get("name"),
            sku=d.get("sku"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.category_path is not None:
            out["categoryPath"] = self.category_path
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.item_type is not None:
            out["itemType"] = self.item_type
        if self.localizations is not None:
            out["localizations"] = self.localizations
        if self.name is not None:
            out["name"] = self.name
        if self.sku is not None:
            out["sku"] = self.sku
        return out
