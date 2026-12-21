# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .tierinput_model import TierInput


@dataclass(kw_only=True)
class TierCreate:
    """A DTO object for creating tier API call."""

    index: int | None = None
    """Zero-based index position for the new tier. Use -1 to append to the end. Defaults to -1."""
    quantity: int | None = None
    """Create tier quantity, default 1"""
    tier: TierInput | None = None
    """Tier content, default null tier"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "TierCreate":
        return cls(
            index=d.get("index"),
            quantity=d.get("quantity"),
            tier=TierInput.from_dict(d["tier"]) if d.get("tier") else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.index is not None:
            out["index"] = self.index
        if self.quantity is not None:
            out["quantity"] = self.quantity
        if self.tier is not None:
            out["tier"] = self.tier.to_dict()
        return out
