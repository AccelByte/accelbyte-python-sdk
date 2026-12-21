# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class EntitlementRevocation:
    """Details of a single entitlement revocation, including status, strategy, and reason."""

    custom_revocation: dict[str, Any] | None = None
    """Custom revocation data for non-standard revocation strategies."""
    entitlement_id: str | None = None
    """Unique identifier for the entitlement to revoke."""
    item_id: str | None = None
    """Unique identifier for the item associated with this revocation."""
    item_sku: str | None = None
    """Stock-keeping unit identifier for the revoked item."""
    quantity: int | None = None
    """Number of uses to revoke."""
    reason: str | None = None
    """Reason for the revocation."""
    revocation_strategy: str | None = None
    """Strategy used to handle the revocation."""
    skipped: bool | None = None
    """Whether the system skipped the revocation."""
    status: str | None = None
    """Outcome of the revocation attempt. Valid values: FAIL, SUCCESS."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "EntitlementRevocation":
        return cls(
            custom_revocation=d.get("customRevocation"),
            entitlement_id=d.get("entitlementId"),
            item_id=d.get("itemId"),
            item_sku=d.get("itemSku"),
            quantity=d.get("quantity"),
            reason=d.get("reason"),
            revocation_strategy=d.get("revocationStrategy"),
            skipped=d.get("skipped"),
            status=d.get("status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.custom_revocation is not None:
            out["customRevocation"] = self.custom_revocation
        if self.entitlement_id is not None:
            out["entitlementId"] = self.entitlement_id
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.item_sku is not None:
            out["itemSku"] = self.item_sku
        if self.quantity is not None:
            out["quantity"] = self.quantity
        if self.reason is not None:
            out["reason"] = self.reason
        if self.revocation_strategy is not None:
            out["revocationStrategy"] = self.revocation_strategy
        if self.skipped is not None:
            out["skipped"] = self.skipped
        if self.status is not None:
            out["status"] = self.status
        return out
