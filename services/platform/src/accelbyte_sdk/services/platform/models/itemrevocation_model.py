# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .creditrevocation_model import CreditRevocation
from .entitlementrevocation_model import EntitlementRevocation


@dataclass(kw_only=True)
class ItemRevocation:
    """Record of an item revocation, including the revocation strategy, quantities, and per-fulfillment-type outcomes."""

    credit_revocations: list[CreditRevocation] | None = None
    """Credit revocations performed as part of this item revocation."""
    custom_revocation: dict[str, Any] | None = None
    """Custom revocation action performed for this item."""
    entitlement_origin: str | None = None
    """Origin of the entitlement to revoke."""
    entitlement_revocations: list[EntitlementRevocation] | None = None
    """Entitlement revocations performed as part of this item revocation."""
    item_id: str | None = None
    """Unique identifier for the revoked item."""
    item_revocations: list[ItemRevocation] | None = None
    """Inventory item revocations performed as part of this revocation."""
    item_sku: str | None = None
    """SKU of the revoked item."""
    item_type: str | None = None
    """Type of the revoked item (e.g. COINS, INGAMEITEM, ENTITLEMENT)."""
    quantity: int | None = None
    """Number of units revoked."""
    reason: str | None = None
    """Human-readable reason for the revocation."""
    skipped: bool | None = None
    """Whether the system skipped the revocation."""
    status: str | None = None
    """Current status of this revocation record."""
    strategy: str | None = None
    """Revocation strategy applied (e.g. REVOKE_OR_REPORT, REVOKE_OR_CREDIT)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ItemRevocation":
        return cls(
            credit_revocations=[
                CreditRevocation.from_dict(x) for x in d.get("creditRevocations") or []
            ],
            custom_revocation=d.get("customRevocation"),
            entitlement_origin=d.get("entitlementOrigin"),
            entitlement_revocations=[
                EntitlementRevocation.from_dict(x)
                for x in d.get("entitlementRevocations") or []
            ],
            item_id=d.get("itemId"),
            item_revocations=[
                ItemRevocation.from_dict(x) for x in d.get("itemRevocations") or []
            ],
            item_sku=d.get("itemSku"),
            item_type=d.get("itemType"),
            quantity=d.get("quantity"),
            reason=d.get("reason"),
            skipped=d.get("skipped"),
            status=d.get("status"),
            strategy=d.get("strategy"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.credit_revocations is not None:
            out["creditRevocations"] = [x.to_dict() for x in self.credit_revocations]
        if self.custom_revocation is not None:
            out["customRevocation"] = self.custom_revocation
        if self.entitlement_origin is not None:
            out["entitlementOrigin"] = self.entitlement_origin
        if self.entitlement_revocations is not None:
            out["entitlementRevocations"] = [
                x.to_dict() for x in self.entitlement_revocations
            ]
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.item_revocations is not None:
            out["itemRevocations"] = [x.to_dict() for x in self.item_revocations]
        if self.item_sku is not None:
            out["itemSku"] = self.item_sku
        if self.item_type is not None:
            out["itemType"] = self.item_type
        if self.quantity is not None:
            out["quantity"] = self.quantity
        if self.reason is not None:
            out["reason"] = self.reason
        if self.skipped is not None:
            out["skipped"] = self.skipped
        if self.status is not None:
            out["status"] = self.status
        if self.strategy is not None:
            out["strategy"] = self.strategy
        return out
