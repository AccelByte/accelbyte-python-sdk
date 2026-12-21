# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class BasicItem:
    """Basic item metadata including type, entitlement model, SKU, and catalog information."""

    app_id: str | None = None
    """App id, required when itemType is APP"""
    app_type: str | None = None
    """App type, required when itemType is APP"""
    base_app_id: str | None = None
    """Unique identifier of the base app this item extends."""
    created_at: str
    """Timestamp when this item was added to the catalog. Format: ISO 8601."""
    entitlement_type: str
    """Entitlement model for this item. Valid values: CONSUMABLE, DURABLE."""
    features: list[str] | None = None
    """Feature tags associated with this item."""
    item_id: str
    """Unique identifier for this item."""
    item_type: str
    """Type of item. Valid values: APP, BUNDLE, CODE, COINS, EXTENSION, INGAMEITEM, LOOTBOX, MEDIA, OPTIONBOX, SEASON, SUBSCRIPTION."""
    name: str
    """Display name of the item."""
    namespace: str
    """Namespace this item belongs to."""
    season_type: str | None = None
    """Season type, required while itemType is SEASON"""
    sku: str | None = None
    """Stock-keeping unit code for the item."""
    status: str
    """Publication status of the item."""
    tags: list[str] | None = None
    """Tags associated with this item for search and filtering."""
    updated_at: str
    """Timestamp when this item was last updated. Format: ISO 8601."""
    use_count: int | None = None
    """Item use count, required when entitlement type is consumable or itemType is COINS"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "BasicItem":
        return cls(
            app_id=d.get("appId"),
            app_type=d.get("appType"),
            base_app_id=d.get("baseAppId"),
            created_at=d.get("createdAt"),
            entitlement_type=d.get("entitlementType"),
            features=d.get("features", []),
            item_id=d.get("itemId"),
            item_type=d.get("itemType"),
            name=d.get("name"),
            namespace=d.get("namespace"),
            season_type=d.get("seasonType"),
            sku=d.get("sku"),
            status=d.get("status"),
            tags=d.get("tags", []),
            updated_at=d.get("updatedAt"),
            use_count=d.get("useCount"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_id is not None:
            out["appId"] = self.app_id
        if self.app_type is not None:
            out["appType"] = self.app_type
        if self.base_app_id is not None:
            out["baseAppId"] = self.base_app_id
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.entitlement_type is not None:
            out["entitlementType"] = self.entitlement_type
        if self.features is not None:
            out["features"] = self.features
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
        if self.tags is not None:
            out["tags"] = self.tags
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.use_count is not None:
            out["useCount"] = self.use_count
        return out
