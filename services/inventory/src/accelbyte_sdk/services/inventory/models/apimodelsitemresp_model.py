# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsItemResp:
    """Response body that describes an inventory item."""

    created_at: str
    """Timestamp when the inventory item was created."""
    custom_attributes: dict[str, Any]
    """Custom attributes stored on the inventory item."""
    entitlement_id: str | None = None
    """Unique identifier of the platform entitlement backing this inventory item. Omitted when the item is not linked to an entitlement."""
    id_: str
    """Unique identifier for the inventory item."""
    inventory_id: str
    """Unique identifier for the inventory that contains the item."""
    item_info: dict[str, Any]
    """Resolved item metadata associated with the inventory item."""
    namespace: str
    """Namespace that owns the inventory item."""
    platform_available: bool | None = None
    """Whether the inventory item is available on the current platform."""
    qty: int
    """Current quantity stored for the inventory item."""
    server_custom_attributes: dict[str, Any]
    """Server-managed custom attributes stored on the inventory item."""
    slot_id: str
    """Unique identifier for the slot that contains the item."""
    slot_used: int
    """Number of slots consumed by the inventory item."""
    source: str
    """Source system that produced the inventory item."""
    source_item_id: str
    """Unique identifier for the source item associated with the inventory item."""
    tags: list[str]
    """Tags assigned to the inventory item."""
    type_: str
    """Inventory item type."""
    updated_at: str
    """Timestamp when the inventory item was last updated."""
    user_id: str
    """Unique identifier for the user who owns the inventory item."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsItemResp":
        return cls(
            created_at=d.get("createdAt"),
            custom_attributes=d.get("customAttributes"),
            entitlement_id=d.get("entitlementId"),
            id_=d.get("id"),
            inventory_id=d.get("inventoryId"),
            item_info=d.get("itemInfo"),
            namespace=d.get("namespace"),
            platform_available=d.get("platformAvailable"),
            qty=d.get("qty"),
            server_custom_attributes=d.get("serverCustomAttributes"),
            slot_id=d.get("slotId"),
            slot_used=d.get("slotUsed"),
            source=d.get("source"),
            source_item_id=d.get("sourceItemId"),
            tags=d.get("tags", []),
            type_=d.get("type"),
            updated_at=d.get("updatedAt"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.custom_attributes is not None:
            out["customAttributes"] = self.custom_attributes
        if self.entitlement_id is not None:
            out["entitlementId"] = self.entitlement_id
        if self.id_ is not None:
            out["id"] = self.id_
        if self.inventory_id is not None:
            out["inventoryId"] = self.inventory_id
        if self.item_info is not None:
            out["itemInfo"] = self.item_info
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.platform_available is not None:
            out["platformAvailable"] = self.platform_available
        if self.qty is not None:
            out["qty"] = self.qty
        if self.server_custom_attributes is not None:
            out["serverCustomAttributes"] = self.server_custom_attributes
        if self.slot_id is not None:
            out["slotId"] = self.slot_id
        if self.slot_used is not None:
            out["slotUsed"] = self.slot_used
        if self.source is not None:
            out["source"] = self.source
        if self.source_item_id is not None:
            out["sourceItemId"] = self.source_item_id
        if self.tags is not None:
            out["tags"] = self.tags
        if self.type_ is not None:
            out["type"] = self.type_
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
