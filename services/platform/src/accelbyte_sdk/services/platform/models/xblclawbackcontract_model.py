# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .xblclawbackeventsubscriptiondata_model import XblClawbackEventSubscriptionData


@dataclass(kw_only=True)
class XblClawbackContract:
    """Xbox clawback contract data for a purchase event."""

    event_date: str | None = None
    """Date when the clawback event occurred."""
    event_state: str
    """State of the clawback event."""
    line_item_id: str
    """Unique identifier for the order line item."""
    order_id: str
    """Unique identifier for the Xbox order."""
    product_id: str
    """Unique identifier for the product."""
    product_type: str | None = None
    """Type of the product."""
    purchased_date: str | None = None
    """Date of the product purchase."""
    sandbox_id: str | None = None
    """Sandbox identifier for the environment."""
    sku_id: str | None = None
    """Unique identifier for the product SKU."""
    subscription_data: XblClawbackEventSubscriptionData | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "XblClawbackContract":
        return cls(
            event_date=d.get("eventDate"),
            event_state=d.get("eventState"),
            line_item_id=d.get("lineItemId"),
            order_id=d.get("orderId"),
            product_id=d.get("productId"),
            product_type=d.get("productType"),
            purchased_date=d.get("purchasedDate"),
            sandbox_id=d.get("sandboxId"),
            sku_id=d.get("skuId"),
            subscription_data=XblClawbackEventSubscriptionData.from_dict(
                d["subscriptionData"]
            )
            if d.get("subscriptionData")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.event_date is not None:
            out["eventDate"] = self.event_date
        if self.event_state is not None:
            out["eventState"] = self.event_state
        if self.line_item_id is not None:
            out["lineItemId"] = self.line_item_id
        if self.order_id is not None:
            out["orderId"] = self.order_id
        if self.product_id is not None:
            out["productId"] = self.product_id
        if self.product_type is not None:
            out["productType"] = self.product_type
        if self.purchased_date is not None:
            out["purchasedDate"] = self.purchased_date
        if self.sandbox_id is not None:
            out["sandboxId"] = self.sandbox_id
        if self.sku_id is not None:
            out["skuId"] = self.sku_id
        if self.subscription_data is not None:
            out["subscriptionData"] = self.subscription_data.to_dict()
        return out
