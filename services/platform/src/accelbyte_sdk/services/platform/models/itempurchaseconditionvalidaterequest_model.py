# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ItemPurchaseConditionValidateRequest:
    """Request to validate purchase conditions for one or more store items."""

    item_ids: list[str] | None = None
    """List of item IDs to validate purchase conditions for."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ItemPurchaseConditionValidateRequest":
        return cls(
            item_ids=d.get("itemIds", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.item_ids is not None:
            out["itemIds"] = self.item_ids
        return out
