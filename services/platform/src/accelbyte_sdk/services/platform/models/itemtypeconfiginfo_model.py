# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ItemTypeConfigInfo:
    """Configuration record for a store item type, specifying fulfillment behavior."""

    clazz: str | None = None
    """Customized item clazz"""
    created_at: str
    """Created time"""
    dry_run: bool | None = None
    """Mock workflow while set true, default false"""
    fulfillment_url: str
    """Url to send the fulfillment notification"""
    id_: str
    """Unique identifier for this item type configuration."""
    item_type: str
    """Type of store item this configuration applies to."""
    purchase_condition_url: str | None = None
    """Url to check if the item is purchasable"""
    updated_at: str
    """Updated time"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ItemTypeConfigInfo":
        return cls(
            clazz=d.get("clazz"),
            created_at=d.get("createdAt"),
            dry_run=d.get("dryRun"),
            fulfillment_url=d.get("fulfillmentUrl"),
            id_=d.get("id"),
            item_type=d.get("itemType"),
            purchase_condition_url=d.get("purchaseConditionUrl"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.clazz is not None:
            out["clazz"] = self.clazz
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.dry_run is not None:
            out["dryRun"] = self.dry_run
        if self.fulfillment_url is not None:
            out["fulfillmentUrl"] = self.fulfillment_url
        if self.id_ is not None:
            out["id"] = self.id_
        if self.item_type is not None:
            out["itemType"] = self.item_type
        if self.purchase_condition_url is not None:
            out["purchaseConditionUrl"] = self.purchase_condition_url
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
