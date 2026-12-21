# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ItemAcquireResult:
    """Result of an item acquisition request, indicating success and the maximum allowed count."""

    max_count: int
    """Maximum number of units the user may hold for this item, or -1 for unlimited."""
    success: bool
    """Whether the acquisition succeeded."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ItemAcquireResult":
        return cls(
            max_count=d.get("maxCount"),
            success=d.get("success"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.max_count is not None:
            out["maxCount"] = self.max_count
        if self.success is not None:
            out["success"] = self.success
        return out
