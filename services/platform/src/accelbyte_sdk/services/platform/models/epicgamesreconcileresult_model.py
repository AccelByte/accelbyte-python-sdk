# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class EpicGamesReconcileResult:
    """Result of reconciling an Epic Games IAP purchase, including fulfillment status and item details."""

    epic_games_item_id: str | None = None
    """Unique identifier for the item in Epic Games."""
    item_id: str | None = None
    """Unique identifier for the platform catalog item."""
    sku: str | None = None
    """Stock-keeping unit identifier for the reconciled item."""
    status: str | None = None
    """Reconciliation status. Valid values: FAILED, FULFILLED, PARTIAL_REVOKED, REVOKED, REVOKE_FAILED, VERIFIED."""
    transaction_id: str | None = None
    """Unique identifier for the reconciliation transaction."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "EpicGamesReconcileResult":
        return cls(
            epic_games_item_id=d.get("epicGamesItemId"),
            item_id=d.get("itemId"),
            sku=d.get("sku"),
            status=d.get("status"),
            transaction_id=d.get("transactionId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.epic_games_item_id is not None:
            out["epicGamesItemId"] = self.epic_games_item_id
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.sku is not None:
            out["sku"] = self.sku
        if self.status is not None:
            out["status"] = self.status
        if self.transaction_id is not None:
            out["transactionId"] = self.transaction_id
        return out
