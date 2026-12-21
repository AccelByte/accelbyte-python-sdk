# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RewardMigrationResult:
    """Result of migrating reward entitlements to updated item definitions."""

    item_id: str | None = None
    """Unique identifier of the migrated item."""
    quantity: int | None = None
    """Total number of entitlements to migrate."""
    reason: str | None = None
    """Failed reason"""
    sku: str | None = None
    """SKU of the migrated item."""
    status: str | None = None
    """Status of migration,SUCCESS FAIL"""
    synced_count: int | None = None
    """It includes:  the count of update no origin entitlement to designated origin  the count of fulfill not enough entitlement"""
    synced_entitlement_ids: list[str] | None = None
    """List of entitlement IDs that were successfully migrated."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RewardMigrationResult":
        return cls(
            item_id=d.get("itemId"),
            quantity=d.get("quantity"),
            reason=d.get("reason"),
            sku=d.get("sku"),
            status=d.get("status"),
            synced_count=d.get("syncedCount"),
            synced_entitlement_ids=d.get("syncedEntitlementIds", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.quantity is not None:
            out["quantity"] = self.quantity
        if self.reason is not None:
            out["reason"] = self.reason
        if self.sku is not None:
            out["sku"] = self.sku
        if self.status is not None:
            out["status"] = self.status
        if self.synced_count is not None:
            out["syncedCount"] = self.synced_count
        if self.synced_entitlement_ids is not None:
            out["syncedEntitlementIds"] = self.synced_entitlement_ids
        return out
