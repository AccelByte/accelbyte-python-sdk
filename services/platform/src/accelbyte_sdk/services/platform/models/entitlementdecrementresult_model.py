# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .itemsnapshot_model import ItemSnapshot
from .entitlementlootboxreward_model import EntitlementLootBoxReward


@dataclass(kw_only=True)
class EntitlementDecrementResult:
    """Result of a consumable entitlement decrement operation, including updated entitlement state."""

    app_id: str | None = None
    """AppId if entitlement is an app"""
    app_type: str | None = None
    """AppType if entitlement is an app"""
    clazz: str
    """Entitlement class"""
    collection_id: str | None = None
    """Entitlement collection id"""
    created_at: str
    """Entitlement created at"""
    end_date: str | None = None
    """Entitlement end date"""
    features: list[str] | None = None
    """Entitlement features"""
    granted_at: str | None = None
    """Entitlement granted at"""
    granted_code: str | None = None
    """GrantedCode, the granted code"""
    id_: str
    """Entitlement id"""
    item_id: str
    """ItemId of the entitlement"""
    item_namespace: str
    """ItemNamespace for the purchased item"""
    item_snapshot: ItemSnapshot | None = None
    """Snapshot of the item's catalog data at the time of grant."""
    name: str | None = None
    """Entitlement name"""
    namespace: str
    """Entitlement namespace"""
    no_origin: bool | None = None
    """Whether entitlement have origin"""
    origin: str | None = None
    """Entitlement origin"""
    platform_available: bool | None = None
    """Whether the entitlement is available on the current platform."""
    replayed: bool | None = None
    """Whether this response replays a previous successful response. Only present when a requestId was included."""
    request_id: str | None = None
    """Client-provided request ID used for idempotency."""
    rewards: list[EntitlementLootBoxReward] | None = None
    """Loot reward, only return when consume a loot box entitlement"""
    sku: str | None = None
    """Sku for purchased item"""
    source: str | None = None
    """Entitlement source"""
    stackable: bool | None = None
    """Whether the CONSUMABLE entitlement is stackable"""
    start_date: str | None = None
    """Entitlement start date"""
    status: str
    """Entitlement status"""
    store_id: str | None = None
    """StoreId of the item, published store if omitted"""
    type_: str | None = None
    """Entitlement type"""
    updated_at: str
    """Entitlement updated at"""
    use_count: int | None = None
    """UseCount for entitlement"""
    user_id: str | None = None
    """UserId for this entitlement"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "EntitlementDecrementResult":
        return cls(
            app_id=d.get("appId"),
            app_type=d.get("appType"),
            clazz=d.get("clazz"),
            collection_id=d.get("collectionId"),
            created_at=d.get("createdAt"),
            end_date=d.get("endDate"),
            features=d.get("features", []),
            granted_at=d.get("grantedAt"),
            granted_code=d.get("grantedCode"),
            id_=d.get("id"),
            item_id=d.get("itemId"),
            item_namespace=d.get("itemNamespace"),
            item_snapshot=ItemSnapshot.from_dict(d["itemSnapshot"])
            if d.get("itemSnapshot")
            else None,
            name=d.get("name"),
            namespace=d.get("namespace"),
            no_origin=d.get("noOrigin"),
            origin=d.get("origin"),
            platform_available=d.get("platformAvailable"),
            replayed=d.get("replayed"),
            request_id=d.get("requestId"),
            rewards=[
                EntitlementLootBoxReward.from_dict(x) for x in d.get("rewards") or []
            ],
            sku=d.get("sku"),
            source=d.get("source"),
            stackable=d.get("stackable"),
            start_date=d.get("startDate"),
            status=d.get("status"),
            store_id=d.get("storeId"),
            type_=d.get("type"),
            updated_at=d.get("updatedAt"),
            use_count=d.get("useCount"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_id is not None:
            out["appId"] = self.app_id
        if self.app_type is not None:
            out["appType"] = self.app_type
        if self.clazz is not None:
            out["clazz"] = self.clazz
        if self.collection_id is not None:
            out["collectionId"] = self.collection_id
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.end_date is not None:
            out["endDate"] = self.end_date
        if self.features is not None:
            out["features"] = self.features
        if self.granted_at is not None:
            out["grantedAt"] = self.granted_at
        if self.granted_code is not None:
            out["grantedCode"] = self.granted_code
        if self.id_ is not None:
            out["id"] = self.id_
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.item_namespace is not None:
            out["itemNamespace"] = self.item_namespace
        if self.item_snapshot is not None:
            out["itemSnapshot"] = self.item_snapshot.to_dict()
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.no_origin is not None:
            out["noOrigin"] = self.no_origin
        if self.origin is not None:
            out["origin"] = self.origin
        if self.platform_available is not None:
            out["platformAvailable"] = self.platform_available
        if self.replayed is not None:
            out["replayed"] = self.replayed
        if self.request_id is not None:
            out["requestId"] = self.request_id
        if self.rewards is not None:
            out["rewards"] = [x.to_dict() for x in self.rewards]
        if self.sku is not None:
            out["sku"] = self.sku
        if self.source is not None:
            out["source"] = self.source
        if self.stackable is not None:
            out["stackable"] = self.stackable
        if self.start_date is not None:
            out["startDate"] = self.start_date
        if self.status is not None:
            out["status"] = self.status
        if self.store_id is not None:
            out["storeId"] = self.store_id
        if self.type_ is not None:
            out["type"] = self.type_
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.use_count is not None:
            out["useCount"] = self.use_count
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
