# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class IAPOrderConsumeDetailInfo:
    """Detailed record of a consumed or revoked IAP order line item, including quantities and platform identifiers."""

    correlation_id: str | None = None
    """Unique identifier correlating this record to a fulfillment or revocation event."""
    iap_order_no: str | None = None
    """The AGS IAP order number associated with this consumption detail."""
    id_: str | None = None
    """Unique identifier for this consume detail record."""
    item_id: str | None = None
    """Unique identifier for the item involved in this IAP order."""
    item_sku: str | None = None
    """SKU of the item involved in this IAP order."""
    line_item_order_id: str | None = None
    """Unique identifier for the line item order associated with this detail."""
    namespace: str | None = None
    """Game namespace."""
    order_id: str | None = None
    """Unique identifier for the parent IAP order."""
    platform: str | None = None
    """Third-party platform on which the user placed the IAP order."""
    product_id: str | None = None
    """Third-party product identifier for the purchased item."""
    quantity_consumed: int | None = None
    """Number of units consumed in this transaction."""
    quantity_revoked: int | None = None
    """Number of units revoked in this transaction."""
    status: str | None = None
    """Current processing status of this consume detail record."""
    user_id: str | None = None
    """AccelByte user ID of the player who made the IAP order."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "IAPOrderConsumeDetailInfo":
        return cls(
            correlation_id=d.get("correlationId"),
            iap_order_no=d.get("iapOrderNo"),
            id_=d.get("id"),
            item_id=d.get("itemId"),
            item_sku=d.get("itemSku"),
            line_item_order_id=d.get("lineItemOrderId"),
            namespace=d.get("namespace"),
            order_id=d.get("orderId"),
            platform=d.get("platform"),
            product_id=d.get("productId"),
            quantity_consumed=d.get("quantityConsumed"),
            quantity_revoked=d.get("quantityRevoked"),
            status=d.get("status"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.correlation_id is not None:
            out["correlationId"] = self.correlation_id
        if self.iap_order_no is not None:
            out["iapOrderNo"] = self.iap_order_no
        if self.id_ is not None:
            out["id"] = self.id_
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.item_sku is not None:
            out["itemSku"] = self.item_sku
        if self.line_item_order_id is not None:
            out["lineItemOrderId"] = self.line_item_order_id
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.order_id is not None:
            out["orderId"] = self.order_id
        if self.platform is not None:
            out["platform"] = self.platform
        if self.product_id is not None:
            out["productId"] = self.product_id
        if self.quantity_consumed is not None:
            out["quantityConsumed"] = self.quantity_consumed
        if self.quantity_revoked is not None:
            out["quantityRevoked"] = self.quantity_revoked
        if self.status is not None:
            out["status"] = self.status
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
