# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .redeemableitem_model import RedeemableItem


@dataclass(kw_only=True)
class RedeemResult:
    """Result of a campaign code redemption."""

    items: list[RedeemableItem] | None = None
    """Redeemed items"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RedeemResult":
        return cls(
            items=[RedeemableItem.from_dict(x) for x in d.get("items") or []],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.items is not None:
            out["items"] = [x.to_dict() for x in self.items]
        return out
