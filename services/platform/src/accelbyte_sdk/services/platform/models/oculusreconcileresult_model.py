# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class OculusReconcileResult:
    """Reconciliation result for an Oculus IAP purchase, including the AGS order status and platform SKU."""

    iap_order_status: str | None = None
    """Processing status of the AGS IAP order."""
    item_identity: str | None = None
    """AGS item identity"""
    item_identity_type: str | None = None
    """AGS item identity type"""
    oculus_item_sku: str | None = None
    """SKU of the reconciled Oculus store item."""
    transaction_id: str | None = None
    """AGS transaction id"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OculusReconcileResult":
        return cls(
            iap_order_status=d.get("iapOrderStatus"),
            item_identity=d.get("itemIdentity"),
            item_identity_type=d.get("itemIdentityType"),
            oculus_item_sku=d.get("oculusItemSku"),
            transaction_id=d.get("transactionId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.iap_order_status is not None:
            out["iapOrderStatus"] = self.iap_order_status
        if self.item_identity is not None:
            out["itemIdentity"] = self.item_identity
        if self.item_identity_type is not None:
            out["itemIdentityType"] = self.item_identity_type
        if self.oculus_item_sku is not None:
            out["oculusItemSku"] = self.oculus_item_sku
        if self.transaction_id is not None:
            out["transactionId"] = self.transaction_id
        return out
