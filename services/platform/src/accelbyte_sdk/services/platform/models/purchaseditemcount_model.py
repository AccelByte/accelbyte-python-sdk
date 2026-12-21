# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PurchasedItemCount:
    """Count of a specific item purchased by a user."""

    count: int | None = None
    """Number of times users have purchased this item."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PurchasedItemCount":
        return cls(
            count=d.get("count"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.count is not None:
            out["count"] = self.count
        return out
