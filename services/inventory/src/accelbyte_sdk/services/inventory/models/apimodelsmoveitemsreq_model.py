# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelstradeitem_model import ApimodelsTradeItem


@dataclass(kw_only=True)
class ApimodelsMoveItemsReq:
    """Request body for moving items from one inventory to another."""

    items: list[ApimodelsTradeItem]
    """Items to move from the source inventory to the destination inventory."""
    src_inventory_id: str
    """Unique identifier for the source inventory that currently contains the items."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsMoveItemsReq":
        return cls(
            items=[ApimodelsTradeItem.from_dict(x) for x in d.get("items") or []],
            src_inventory_id=d.get("srcInventoryId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.items is not None:
            out["items"] = [x.to_dict() for x in self.items]
        if self.src_inventory_id is not None:
            out["srcInventoryId"] = self.src_inventory_id
        return out
