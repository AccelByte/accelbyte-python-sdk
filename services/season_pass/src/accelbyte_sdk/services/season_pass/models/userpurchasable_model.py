# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class UserPurchasable:
    """A DTO object for user purchasable."""

    pass_item_id: str | None = None
    """Unique identifier of the ecommerce item linked to this pass."""
    tier_item_count: int | None = None
    """Tier item count, default 1"""
    tier_item_id: str | None = None
    """Identifier of the ecommerce item for tier upgrades."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "UserPurchasable":
        return cls(
            pass_item_id=d.get("passItemId"),
            tier_item_count=d.get("tierItemCount"),
            tier_item_id=d.get("tierItemId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.pass_item_id is not None:
            out["passItemId"] = self.pass_item_id
        if self.tier_item_count is not None:
            out["tierItemCount"] = self.tier_item_count
        if self.tier_item_id is not None:
            out["tierItemId"] = self.tier_item_id
        return out
