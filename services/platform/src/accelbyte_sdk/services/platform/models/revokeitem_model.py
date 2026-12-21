# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RevokeItem:
    """Item revocation details specifying which item and origin to revoke."""

    entitlement_origin: str | None = None
    """Platform origin used to filter which entitlements to revoke."""
    item_identity: str | None = None
    """Identifier for the item to revoke."""
    item_identity_type: str | None = None
    """Type of identifier provided in itemIdentity."""
    origin: str | None = None
    """Balance origin used to select which wallet balance to debit."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RevokeItem":
        return cls(
            entitlement_origin=d.get("entitlementOrigin"),
            item_identity=d.get("itemIdentity"),
            item_identity_type=d.get("itemIdentityType"),
            origin=d.get("origin"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.entitlement_origin is not None:
            out["entitlementOrigin"] = self.entitlement_origin
        if self.item_identity is not None:
            out["itemIdentity"] = self.item_identity
        if self.item_identity_type is not None:
            out["itemIdentityType"] = self.item_identity_type
        if self.origin is not None:
            out["origin"] = self.origin
        return out
