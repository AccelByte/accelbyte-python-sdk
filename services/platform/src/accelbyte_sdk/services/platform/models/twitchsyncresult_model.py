# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class TwitchSyncResult:
    """Result of a Twitch IAP sync operation."""

    iap_order_status: str | None = None
    """Status of the IAP order from the sync result."""
    item_sku: str | None = None
    """SKU of the item granted by the sync."""
    transaction_id: str | None = None
    """Twitch entitlement id"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "TwitchSyncResult":
        return cls(
            iap_order_status=d.get("iapOrderStatus"),
            item_sku=d.get("itemSku"),
            transaction_id=d.get("transactionId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.iap_order_status is not None:
            out["iapOrderStatus"] = self.iap_order_status
        if self.item_sku is not None:
            out["itemSku"] = self.item_sku
        if self.transaction_id is not None:
            out["transactionId"] = self.transaction_id
        return out
