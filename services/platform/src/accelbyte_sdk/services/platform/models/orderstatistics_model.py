# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class OrderStatistics:
    """Aggregated statistics for orders, grouped by status."""

    status_count: dict[str, int]
    """Order count per status."""
    total: int
    """Total number of orders."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OrderStatistics":
        return cls(
            status_count=d.get("statusCount"),
            total=d.get("total"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.status_count is not None:
            out["statusCount"] = self.status_count
        if self.total is not None:
            out["total"] = self.total
        return out
