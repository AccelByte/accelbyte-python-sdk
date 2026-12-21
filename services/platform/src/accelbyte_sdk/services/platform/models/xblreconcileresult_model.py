# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class XblReconcileResult:
    """Result of an Xbox IAP reconciliation, including granted item and transaction details."""

    iap_order_status: str | None = None
    """Status of the IAP order from the reconciliation result."""
    item_id: str | None = None
    """Unique identifier for the granted item."""
    sku: str | None = None
    """SKU of the granted item."""
    transaction_id: str | None = None
    """Unique identifier for the transaction."""
    xbox_product_id: str | None = None
    """Unique identifier for the Xbox product."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "XblReconcileResult":
        return cls(
            iap_order_status=d.get("iapOrderStatus"),
            item_id=d.get("itemId"),
            sku=d.get("sku"),
            transaction_id=d.get("transactionId"),
            xbox_product_id=d.get("xboxProductId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.iap_order_status is not None:
            out["iapOrderStatus"] = self.iap_order_status
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.sku is not None:
            out["sku"] = self.sku
        if self.transaction_id is not None:
            out["transactionId"] = self.transaction_id
        if self.xbox_product_id is not None:
            out["xboxProductId"] = self.xbox_product_id
        return out
