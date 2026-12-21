# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class FulFillItemPayload:
    """Payload for fulfilling a single item, including the item identity and entitlement details."""

    count: int
    """Number of items to fulfill."""
    entitlement_collection_id: str | None = None
    """Entitlement collection id, length 1-128"""
    entitlement_origin: str | None = None
    """Platform origin for the entitlement grant. Valid values: Epic, GooglePlay, IOS, Nintendo, Oculus, Other, Playstation, Steam, System, Twitch, Xbox."""
    item_identity: str
    """Item identifier value, interpreted according to itemIdentityType."""
    item_identity_type: str
    """Type of identifier used in itemIdentity. Valid values: ITEM_ID, ITEM_SKU."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "FulFillItemPayload":
        return cls(
            count=d.get("count"),
            entitlement_collection_id=d.get("entitlementCollectionId"),
            entitlement_origin=d.get("entitlementOrigin"),
            item_identity=d.get("itemIdentity"),
            item_identity_type=d.get("itemIdentityType"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.count is not None:
            out["count"] = self.count
        if self.entitlement_collection_id is not None:
            out["entitlementCollectionId"] = self.entitlement_collection_id
        if self.entitlement_origin is not None:
            out["entitlementOrigin"] = self.entitlement_origin
        if self.item_identity is not None:
            out["itemIdentity"] = self.item_identity
        if self.item_identity_type is not None:
            out["itemIdentityType"] = self.item_identity_type
        return out
