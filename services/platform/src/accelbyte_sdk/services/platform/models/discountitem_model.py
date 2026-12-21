# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class DiscountItem:
    """Item identifier and name for a discount-restricted item."""

    item_id: str
    """The discount item id"""
    item_name: str
    """The discount item name"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DiscountItem":
        return cls(
            item_id=d.get("itemId"),
            item_name=d.get("itemName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.item_name is not None:
            out["itemName"] = self.item_name
        return out
