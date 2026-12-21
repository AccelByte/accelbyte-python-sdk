# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CatalogChangeStatistics:
    """Statistics for catalog changes, including total and selected counts."""

    count: int
    """All change count"""
    selected_count: int
    """Selected change count"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CatalogChangeStatistics":
        return cls(
            count=d.get("count"),
            selected_count=d.get("selectedCount"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.count is not None:
            out["count"] = self.count
        if self.selected_count is not None:
            out["selectedCount"] = self.selected_count
        return out
