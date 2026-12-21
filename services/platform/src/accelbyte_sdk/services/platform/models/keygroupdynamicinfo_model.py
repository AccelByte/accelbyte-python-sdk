# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class KeyGroupDynamicInfo:
    """Runtime statistics for a key group, including the number of keys sold."""

    available_sale_count: int
    """The available sale count, -1 means UNLIMITED"""
    quantity: int
    """The total quantity of this key group has"""
    sale_count: int
    """Total number of keys sold from this group."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "KeyGroupDynamicInfo":
        return cls(
            available_sale_count=d.get("availableSaleCount"),
            quantity=d.get("quantity"),
            sale_count=d.get("saleCount"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.available_sale_count is not None:
            out["availableSaleCount"] = self.available_sale_count
        if self.quantity is not None:
            out["quantity"] = self.quantity
        if self.sale_count is not None:
            out["saleCount"] = self.sale_count
        return out
