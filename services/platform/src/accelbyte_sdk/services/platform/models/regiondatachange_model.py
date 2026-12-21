# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RegionDataChange:
    """Request to update region pricing data for one or more items."""

    item_identities: list[str] | None = None
    """List of item identifiers to update region data for."""
    item_identity_type: str
    """Type of identifier used in the itemIdentities list."""
    region_data: dict[str, Any] | None = None
    """Region data map, key is region, value is region data list (This map will override existing keys instead of entire map)"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RegionDataChange":
        return cls(
            item_identities=d.get("itemIdentities", []),
            item_identity_type=d.get("itemIdentityType"),
            region_data=d.get("regionData"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.item_identities is not None:
            out["itemIdentities"] = self.item_identities
        if self.item_identity_type is not None:
            out["itemIdentityType"] = self.item_identity_type
        if self.region_data is not None:
            out["regionData"] = self.region_data
        return out
