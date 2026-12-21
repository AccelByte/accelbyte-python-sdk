# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class TicketSaleDecrementRequest:
    """Request to decrement the sale count of a ticket."""

    order_no: str
    """Order number associated with the sale to decrement."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "TicketSaleDecrementRequest":
        return cls(
            order_no=d.get("orderNo"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.order_no is not None:
            out["orderNo"] = self.order_no
        return out
