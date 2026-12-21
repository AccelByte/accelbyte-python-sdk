# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ItemID:
    """Identifies a store item by its internal ID and optional SKU, with publication status."""

    item_id: str
    """Unique identifier for the store item."""
    sku: str | None = None
    """Stock-keeping unit identifier for the store item."""
    status: str | None = None
    """Publication status of the store item. Valid values: ACTIVE, INACTIVE."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ItemID":
        return cls(
            item_id=d.get("itemId"),
            sku=d.get("sku"),
            status=d.get("status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.sku is not None:
            out["sku"] = self.sku
        if self.status is not None:
            out["status"] = self.status
        return out
