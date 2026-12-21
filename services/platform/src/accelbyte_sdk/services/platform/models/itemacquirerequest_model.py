# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ItemAcquireRequest:
    """Request to grant an item to a user, specifying the quantity and associated order number."""

    count: int
    """Number of units to grant."""
    order_no: str
    """Order number associated with this item acquisition."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ItemAcquireRequest":
        return cls(
            count=d.get("count"),
            order_no=d.get("orderNo"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.count is not None:
            out["count"] = self.count
        if self.order_no is not None:
            out["orderNo"] = self.order_no
        return out
