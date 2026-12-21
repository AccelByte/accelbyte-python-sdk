# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RewardItem:
    """Item granted as part of a reward."""

    duration: int | None = None
    """Duration in days for time-limited entitlements."""
    end_date: str | None = None
    """Date when the entitlement expires. Format: ISO 8601 (RFC 3339)."""
    identity_type: str | None = None
    """Type of identifier used to reference the item."""
    item_id: str | None = None
    """Unique identifier of the item to grant."""
    quantity: int | None = None
    """Quantity of the item to grant."""
    sku: str | None = None
    """SKU of the item to grant."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RewardItem":
        return cls(
            duration=d.get("duration"),
            end_date=d.get("endDate"),
            identity_type=d.get("identityType"),
            item_id=d.get("itemId"),
            quantity=d.get("quantity"),
            sku=d.get("sku"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.duration is not None:
            out["duration"] = self.duration
        if self.end_date is not None:
            out["endDate"] = self.end_date
        if self.identity_type is not None:
            out["identityType"] = self.identity_type
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.quantity is not None:
            out["quantity"] = self.quantity
        if self.sku is not None:
            out["sku"] = self.sku
        return out
