# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class EntitlementSummary:
    """Summary of an entitlement, including item, type, usage, and date range."""

    clazz: str
    """Entitlement class"""
    collection_id: str | None = None
    """Unique identifier for the entitlement collection."""
    created_at: str
    """Timestamp when the entitlement was created. Format: ISO 8601 (RFC 3339)."""
    end_date: str | None = None
    """End date time"""
    granted_code: str | None = None
    """Redemption code used to grant this entitlement."""
    id_: str
    """Entitlement id"""
    item_id: str | None = None
    """Unique identifier for the catalog item."""
    name: str | None = None
    """Entitlement name. Most of the time entitlement name is the same as the item name."""
    namespace: str
    """Entitlement namespace"""
    no_origin: bool | None = None
    """Whether entitlement have origin"""
    origin: str | None = None
    """Entitlement origin"""
    stackable: bool | None = None
    """Whether the CONSUMABLE entitlement is stackable"""
    stacked_use_count: int | None = None
    """CONSUMABLE entitlement stacked use count"""
    start_date: str | None = None
    """Start date time"""
    store_id: str | None = None
    """Item store id, null if published store"""
    type_: str
    """Entitlement type"""
    updated_at: str
    """Timestamp when the entitlement was last updated. Format: ISO 8601 (RFC 3339)."""
    user_id: str
    """UserId for this entitlement"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "EntitlementSummary":
        return cls(
            clazz=d.get("clazz"),
            collection_id=d.get("collectionId"),
            created_at=d.get("createdAt"),
            end_date=d.get("endDate"),
            granted_code=d.get("grantedCode"),
            id_=d.get("id"),
            item_id=d.get("itemId"),
            name=d.get("name"),
            namespace=d.get("namespace"),
            no_origin=d.get("noOrigin"),
            origin=d.get("origin"),
            stackable=d.get("stackable"),
            stacked_use_count=d.get("stackedUseCount"),
            start_date=d.get("startDate"),
            store_id=d.get("storeId"),
            type_=d.get("type"),
            updated_at=d.get("updatedAt"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.clazz is not None:
            out["clazz"] = self.clazz
        if self.collection_id is not None:
            out["collectionId"] = self.collection_id
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.end_date is not None:
            out["endDate"] = self.end_date
        if self.granted_code is not None:
            out["grantedCode"] = self.granted_code
        if self.id_ is not None:
            out["id"] = self.id_
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.no_origin is not None:
            out["noOrigin"] = self.no_origin
        if self.origin is not None:
            out["origin"] = self.origin
        if self.stackable is not None:
            out["stackable"] = self.stackable
        if self.stacked_use_count is not None:
            out["stackedUseCount"] = self.stacked_use_count
        if self.start_date is not None:
            out["startDate"] = self.start_date
        if self.store_id is not None:
            out["storeId"] = self.store_id
        if self.type_ is not None:
            out["type"] = self.type_
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
