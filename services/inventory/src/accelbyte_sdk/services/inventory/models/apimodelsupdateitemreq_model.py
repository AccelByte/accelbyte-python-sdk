# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsUpdateItemReq:
    """Request payload for updating a specific inventory item entry."""

    custom_attributes: dict[str, Any]
    """Custom item attributes supplied by the caller to update on the inventory item."""
    slot_id: str
    """Unique identifier of the slot containing the item to update."""
    source_item_id: str
    """Unique identifier of the source item record to update."""
    tags: list[str]
    """Tags to apply to the updated inventory item."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsUpdateItemReq":
        return cls(
            custom_attributes=d.get("customAttributes"),
            slot_id=d.get("slotId"),
            source_item_id=d.get("sourceItemId"),
            tags=d.get("tags", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.custom_attributes is not None:
            out["customAttributes"] = self.custom_attributes
        if self.slot_id is not None:
            out["slotId"] = self.slot_id
        if self.source_item_id is not None:
            out["sourceItemId"] = self.source_item_id
        if self.tags is not None:
            out["tags"] = self.tags
        return out
