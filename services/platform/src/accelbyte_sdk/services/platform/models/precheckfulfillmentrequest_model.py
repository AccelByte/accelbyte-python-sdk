# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PreCheckFulfillmentRequest:
    """A DTO object for pre check fulfillment request API call."""

    item_id: str | None = None
    """Unique identifier of the item to check fulfillment for."""
    item_sku: str | None = None
    """SKU of the item to check fulfillment for."""
    quantity: int
    """Quantity of the item to fulfill."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PreCheckFulfillmentRequest":
        return cls(
            item_id=d.get("itemId"),
            item_sku=d.get("itemSku"),
            quantity=d.get("quantity"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.item_sku is not None:
            out["itemSku"] = self.item_sku
        if self.quantity is not None:
            out["quantity"] = self.quantity
        return out
