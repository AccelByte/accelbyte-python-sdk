# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class EntitlementIfc:
    """Interface representation of an entitlement, including ownership, type, and usage details."""

    app_id: str | None = None
    """Unique identifier for the associated application."""
    app_type: str | None = None
    """Type of application associated with the entitlement. Valid values: DEMO, DLC, GAME, SOFTWARE."""
    clazz: str | None = None
    """Entitlement class. Valid values: APP, CODE, ENTITLEMENT, LOOTBOX, MEDIA, OPTIONBOX, SUBSCRIPTION."""
    collection_id: str | None = None
    """Unique identifier for the entitlement collection."""
    created_at: str | None = None
    """Timestamp when the entitlement was created. Format: ISO 8601 (RFC 3339)."""
    end_date: str | None = None
    """Date when the entitlement expires. Format: ISO 8601 (RFC 3339)."""
    features: list[str] | None = None
    """List of feature flags associated with the entitlement."""
    granted_code: str | None = None
    """Redemption code used to grant this entitlement, if applicable."""
    id_: str | None = None
    """Unique identifier for the entitlement."""
    item_id: str | None = None
    """Unique identifier for the catalog item associated with the entitlement."""
    item_namespace: str | None = None
    """Namespace of the catalog item."""
    name: str | None = None
    """Display name of the entitlement."""
    namespace: str | None = None
    """Game namespace"""
    no_origin: bool | None = None
    """Whether the entitlement has no associated platform origin."""
    origin: str | None = None
    """Platform origin of the entitlement. Valid values: Epic, GooglePlay, IOS, Nintendo, Oculus, Other, Playstation, Steam, System, Twitch, Xbox."""
    sku: str | None = None
    """Stock-keeping unit identifier for the associated item."""
    start_date: str | None = None
    """Date when the entitlement becomes active. Format: ISO 8601 (RFC 3339)."""
    status: str | None = None
    """Current status of the entitlement. Valid values: ACTIVE, CONSUMED, INACTIVE, REVOKED, SOLD."""
    store_id: str | None = None
    """Unique identifier for the store this entitlement belongs to."""
    type_: str | None = None
    """Consumption type of the entitlement. Valid values: CONSUMABLE, DURABLE."""
    updated_at: str | None = None
    """Timestamp when the entitlement was last updated. Format: ISO 8601 (RFC 3339)."""
    use_count: int | None = None
    """Number of remaining uses for consumable entitlements."""
    user_id: str | None = None
    """AccelByte user ID"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "EntitlementIfc":
        return cls(
            app_id=d.get("appId"),
            app_type=d.get("appType"),
            clazz=d.get("clazz"),
            collection_id=d.get("collectionId"),
            created_at=d.get("createdAt"),
            end_date=d.get("endDate"),
            features=d.get("features", []),
            granted_code=d.get("grantedCode"),
            id_=d.get("id"),
            item_id=d.get("itemId"),
            item_namespace=d.get("itemNamespace"),
            name=d.get("name"),
            namespace=d.get("namespace"),
            no_origin=d.get("noOrigin"),
            origin=d.get("origin"),
            sku=d.get("sku"),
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
        if self.granted_code is not None:
            out["grantedCode"] = self.granted_code
        if self.id_ is not None:
            out["id"] = self.id_
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.item_namespace is not None:
            out["itemNamespace"] = self.item_namespace
        if self.name is not None:
            out["name"] = self.name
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
        if self.type_ is not None:
            out["type"] = self.type_
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.use_count is not None:
            out["useCount"] = self.use_count
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
