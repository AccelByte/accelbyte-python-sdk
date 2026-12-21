# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ItemReturnRequest:
    """Request to return a previously purchased item and reverse its fulfillment."""

    order_no: str
    """Order number of the purchase to return."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ItemReturnRequest":
        return cls(
            order_no=d.get("orderNo"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.order_no is not None:
            out["orderNo"] = self.order_no
        return out
