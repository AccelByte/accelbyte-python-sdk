# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsAdminUpdateItemReq:
    """Request body for updating inventory item fields in bulk."""

    custom_attributes: dict[str, Any]
    """Custom attributes to store on the updated item."""
    server_custom_attributes: dict[str, Any]
    """Server-managed custom attributes to store on the updated item."""
    slot_id: str
    """Unique identifier for the slot that contains the item."""
    source_item_id: str
    """Unique identifier for the source item associated with the inventory item."""
    tags: list[str]
    """Tags to assign to the updated inventory item."""
    type_: str | None = None
    """Inventory item type to apply when updating the item."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsAdminUpdateItemReq":
        return cls(
            custom_attributes=d.get("customAttributes"),
            server_custom_attributes=d.get("serverCustomAttributes"),
            slot_id=d.get("slotId"),
            source_item_id=d.get("sourceItemId"),
            tags=d.get("tags", []),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.custom_attributes is not None:
            out["customAttributes"] = self.custom_attributes
        if self.server_custom_attributes is not None:
            out["serverCustomAttributes"] = self.server_custom_attributes
        if self.slot_id is not None:
            out["slotId"] = self.slot_id
        if self.source_item_id is not None:
            out["sourceItemId"] = self.source_item_id
        if self.tags is not None:
            out["tags"] = self.tags
        if self.type_ is not None:
            out["type"] = self.type_
        return out
