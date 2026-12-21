# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class TicketSaleIncrementResult:
    """Result of a ticket sale increment operation."""

    max_sale_count: int
    """Maximum number of times the ticket may be sold."""
    success: bool
    """Operation result"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "TicketSaleIncrementResult":
        return cls(
            max_sale_count=d.get("maxSaleCount"),
            success=d.get("success"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.max_sale_count is not None:
            out["maxSaleCount"] = self.max_sale_count
        if self.success is not None:
            out["success"] = self.success
        return out
