# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .availableprice_model import AvailablePrice


@dataclass(kw_only=True)
class EstimatedPriceInfo:
    """Estimated prices for an item in a specific region across available currencies."""

    estimated_prices: list[AvailablePrice] | None = None
    """Estimated prices in different currencies for the region. May be null or empty when no prices are available — for example, if the item is not yet for sale or the region currency is not configured."""
    item_id: str
    """Unique identifier for the item."""
    region: str | None = None
    """Price region"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "EstimatedPriceInfo":
        return cls(
            estimated_prices=[
                AvailablePrice.from_dict(x) for x in d.get("estimatedPrices") or []
            ],
            item_id=d.get("itemId"),
            region=d.get("region"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.estimated_prices is not None:
            out["estimatedPrices"] = [x.to_dict() for x in self.estimated_prices]
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.region is not None:
            out["region"] = self.region
        return out
