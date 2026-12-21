# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelstradeitemresp_model import ApimodelsTradeItemResp


@dataclass(kw_only=True)
class ApimodelsMoveItemsResp:
    """Result of moving items between two inventories."""

    created_at: str
    """Timestamp when the item move was processed."""
    dst_inventory_id: str
    """Unique identifier of the destination inventory that received the moved items."""
    items: list[ApimodelsTradeItemResp]
    """List of item records created or updated in the destination inventory as part of the move."""
    namespace: str
    """Namespace that owns the inventories involved in the move."""
    src_inventory_id: str
    """Unique identifier for the source inventory."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsMoveItemsResp":
        return cls(
            created_at=d.get("createdAt"),
            dst_inventory_id=d.get("dstInventoryId"),
            items=[ApimodelsTradeItemResp.from_dict(x) for x in d.get("items") or []],
            namespace=d.get("namespace"),
            src_inventory_id=d.get("srcInventoryId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.dst_inventory_id is not None:
            out["dstInventoryId"] = self.dst_inventory_id
        if self.items is not None:
            out["items"] = [x.to_dict() for x in self.items]
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.src_inventory_id is not None:
            out["srcInventoryId"] = self.src_inventory_id
        return out
