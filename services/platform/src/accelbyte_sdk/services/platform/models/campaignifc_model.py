# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .redeemableitem_model import RedeemableItem


@dataclass(kw_only=True)
class CampaignIfc:
    """Campaign interface with core identification and item data."""

    id_: str | None = None
    """Unique identifier for the campaign."""
    items: list[RedeemableItem] | None = None
    """List of redeemable items included in this campaign."""
    name: str | None = None
    """Display name of the campaign."""
    namespace: str | None = None
    """Game namespace"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CampaignIfc":
        return cls(
            id_=d.get("id"),
            items=[RedeemableItem.from_dict(x) for x in d.get("items") or []],
            name=d.get("name"),
            namespace=d.get("namespace"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.id_ is not None:
            out["id"] = self.id_
        if self.items is not None:
            out["items"] = [x.to_dict() for x in self.items]
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        return out
