# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class IAPItemFlatEntry:
    """Flat IAP item mapping entry associating an item with a single platform product ID."""

    item_identity: str | None = None
    """Item id or sku"""
    item_identity_type: str | None = None
    """Type of identifier used in itemIdentity. Valid values: ITEM_ID, ITEM_SKU."""
    platform: str | None = None
    """Iap platform"""
    platform_product_id: str | None = None
    """IAP Platform production id related item id"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "IAPItemFlatEntry":
        return cls(
            item_identity=d.get("itemIdentity"),
            item_identity_type=d.get("itemIdentityType"),
            platform=d.get("platform"),
            platform_product_id=d.get("platformProductId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.item_identity is not None:
            out["itemIdentity"] = self.item_identity
        if self.item_identity_type is not None:
            out["itemIdentityType"] = self.item_identity_type
        if self.platform is not None:
            out["platform"] = self.platform
        if self.platform_product_id is not None:
            out["platformProductId"] = self.platform_product_id
        return out
