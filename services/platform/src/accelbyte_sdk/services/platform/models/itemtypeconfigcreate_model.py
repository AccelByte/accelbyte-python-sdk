# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ItemTypeConfigCreate:
    """A DTO object for creating item type config API call."""

    clazz: str | None = None
    """Customized item clazz"""
    dry_run: bool | None = None
    """Mock workflow while set true, default false"""
    fulfillment_url: str
    """Url to send the fulfillment notification"""
    item_type: str
    """Type of store item this configuration applies to (e.g. APP, COINS, INGAMEITEM, BUNDLE)."""
    purchase_condition_url: str | None = None
    """Url to check if the item is purchasable"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ItemTypeConfigCreate":
        return cls(
            clazz=d.get("clazz"),
            dry_run=d.get("dryRun"),
            fulfillment_url=d.get("fulfillmentUrl"),
            item_type=d.get("itemType"),
            purchase_condition_url=d.get("purchaseConditionUrl"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.clazz is not None:
            out["clazz"] = self.clazz
        if self.dry_run is not None:
            out["dryRun"] = self.dry_run
        if self.fulfillment_url is not None:
            out["fulfillmentUrl"] = self.fulfillment_url
        if self.item_type is not None:
            out["itemType"] = self.item_type
        if self.purchase_condition_url is not None:
            out["purchaseConditionUrl"] = self.purchase_condition_url
        return out
