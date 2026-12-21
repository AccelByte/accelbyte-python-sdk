# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class EntitlementGrant:
    """A DTO object for granting entitlement API call."""

    collection_id: str | None = None
    """Entitlement collection id, length 1-128"""
    end_date: str | None = None
    """Entitlement end date time"""
    granted_code: str | None = None
    """GrantedCode, the granted code"""
    item_id: str
    """Unique identifier for the item to grant."""
    item_namespace: str
    """Namespace of the item to grant."""
    language: str | None = None
    """Language tag for the entitlement. Allowed formats: en, en-US."""
    metadata: dict[str, Any] | None = None
    """Additional key-value data forwarded to AGS events. The system does not store this data in the database."""
    origin: str | None = None
    """Entitlement Origin, The platform of the entitlement."""
    quantity: int
    """Number of entitlement uses to grant."""
    region: str | None = None
    """Country value from ISO countries"""
    source: str | None = None
    """Source of the entitlement grant."""
    start_date: str | None = None
    """Entitlement start date time"""
    store_id: str | None = None
    """Unique identifier for the store from which the user receives the item."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "EntitlementGrant":
        return cls(
            collection_id=d.get("collectionId"),
            end_date=d.get("endDate"),
            granted_code=d.get("grantedCode"),
            item_id=d.get("itemId"),
            item_namespace=d.get("itemNamespace"),
            language=d.get("language"),
            metadata=d.get("metadata"),
            origin=d.get("origin"),
            quantity=d.get("quantity"),
            region=d.get("region"),
            source=d.get("source"),
            start_date=d.get("startDate"),
            store_id=d.get("storeId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.collection_id is not None:
            out["collectionId"] = self.collection_id
        if self.end_date is not None:
            out["endDate"] = self.end_date
        if self.granted_code is not None:
            out["grantedCode"] = self.granted_code
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.item_namespace is not None:
            out["itemNamespace"] = self.item_namespace
        if self.language is not None:
            out["language"] = self.language
        if self.metadata is not None:
            out["metadata"] = self.metadata
        if self.origin is not None:
            out["origin"] = self.origin
        if self.quantity is not None:
            out["quantity"] = self.quantity
        if self.region is not None:
            out["region"] = self.region
        if self.source is not None:
            out["source"] = self.source
        if self.start_date is not None:
            out["startDate"] = self.start_date
        if self.store_id is not None:
            out["storeId"] = self.store_id
        return out
