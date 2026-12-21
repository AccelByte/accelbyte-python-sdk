# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .itemsnapshot_model import ItemSnapshot


@dataclass(kw_only=True)
class AppEntitlementInfo:
    """App-type entitlement details for a user, including app ID, type, item snapshot, and grant information."""

    app_id: str | None = None
    """AppId for APP type entitlement"""
    app_type: str | None = None
    """AppType for APP type entitlement"""
    collection_id: str | None = None
    """Unique identifier for the collection this entitlement belongs to."""
    end_date: str | None = None
    """Entitlement end date"""
    granted_at: str
    """Entitlement granted at"""
    item_id: str | None = None
    """Unique identifier for the item associated with this entitlement."""
    item_snapshot: ItemSnapshot | None = None
    """Snapshot of the item as it existed when this entitlement was granted."""
    namespace: str
    """Entitlement namespace"""
    no_origin: bool | None = None
    """Whether entitlement have origin"""
    origin: str | None = None
    """Entitlement origin"""
    sku: str | None = None
    """Unique sku no for item"""
    start_date: str | None = None
    """Entitlement start date"""
    status: str
    """Entitlement status"""
    store_id: str | None = None
    """Item store id, null if published store"""
    user_id: str
    """Entitlement owner"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AppEntitlementInfo":
        return cls(
            app_id=d.get("appId"),
            app_type=d.get("appType"),
            collection_id=d.get("collectionId"),
            end_date=d.get("endDate"),
            granted_at=d.get("grantedAt"),
            item_id=d.get("itemId"),
            item_snapshot=ItemSnapshot.from_dict(d["itemSnapshot"])
            if d.get("itemSnapshot")
            else None,
            namespace=d.get("namespace"),
            no_origin=d.get("noOrigin"),
            origin=d.get("origin"),
            sku=d.get("sku"),
            start_date=d.get("startDate"),
            status=d.get("status"),
            store_id=d.get("storeId"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_id is not None:
            out["appId"] = self.app_id
        if self.app_type is not None:
            out["appType"] = self.app_type
        if self.collection_id is not None:
            out["collectionId"] = self.collection_id
        if self.end_date is not None:
            out["endDate"] = self.end_date
        if self.granted_at is not None:
            out["grantedAt"] = self.granted_at
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.item_snapshot is not None:
            out["itemSnapshot"] = self.item_snapshot.to_dict()
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.no_origin is not None:
            out["noOrigin"] = self.no_origin
        if self.origin is not None:
            out["origin"] = self.origin
        if self.sku is not None:
            out["sku"] = self.sku
        if self.start_date is not None:
            out["startDate"] = self.start_date
        if self.status is not None:
            out["status"] = self.status
        if self.store_id is not None:
            out["storeId"] = self.store_id
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
