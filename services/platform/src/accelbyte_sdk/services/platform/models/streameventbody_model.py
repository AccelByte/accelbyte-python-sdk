# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .eventadditionaldata_model import EventAdditionalData


@dataclass(kw_only=True)
class StreamEventBody:
    """Body of a payment stream event containing purchase details."""

    account: str | None = None
    """Account identifier associated with the purchase."""
    additional_data: EventAdditionalData | None = None
    original_title_name: str | None = None
    """Original title name of the purchased item before any localization."""
    payment_product_sku: str | None = None
    """SKU of the payment product purchased."""
    purchase_date: str | None = None
    """Date and time of the purchase. Format: ISO 8601."""
    source_order_item_id: str | None = None
    """Unique identifier of the source order line item."""
    title_name: str | None = None
    """Display name of the purchased title."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "StreamEventBody":
        return cls(
            account=d.get("account"),
            additional_data=EventAdditionalData.from_dict(d["additionalData"])
            if d.get("additionalData")
            else None,
            original_title_name=d.get("originalTitleName"),
            payment_product_sku=d.get("paymentProductSKU"),
            purchase_date=d.get("purchaseDate"),
            source_order_item_id=d.get("sourceOrderItemId"),
            title_name=d.get("titleName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.account is not None:
            out["account"] = self.account
        if self.additional_data is not None:
            out["additionalData"] = self.additional_data.to_dict()
        if self.original_title_name is not None:
            out["originalTitleName"] = self.original_title_name
        if self.payment_product_sku is not None:
            out["paymentProductSKU"] = self.payment_product_sku
        if self.purchase_date is not None:
            out["purchaseDate"] = self.purchase_date
        if self.source_order_item_id is not None:
            out["sourceOrderItemId"] = self.source_order_item_id
        if self.title_name is not None:
            out["titleName"] = self.title_name
        return out
