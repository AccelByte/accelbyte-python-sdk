# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PlayStationReconcileResult:
    """Result of a PlayStation IAP reconciliation for a single entitlement."""

    item_id: str | None = None
    """Unique identifier for the AccelByte item."""
    psn_item_id: str | None = None
    """PlayStation item ID from the reconciled purchase."""
    sku: str | None = None
    """SKU of the reconciled item."""
    status: str | None = None
    """Reconciliation status for this entitlement."""
    transaction_id: str | None = None
    """Unique identifier for this reconciliation transaction."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PlayStationReconcileResult":
        return cls(
            item_id=d.get("itemId"),
            psn_item_id=d.get("psnItemId"),
            sku=d.get("sku"),
            status=d.get("status"),
            transaction_id=d.get("transactionId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.psn_item_id is not None:
            out["psnItemId"] = self.psn_item_id
        if self.sku is not None:
            out["sku"] = self.sku
        if self.status is not None:
            out["status"] = self.status
        if self.transaction_id is not None:
            out["transactionId"] = self.transaction_id
        return out
