# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class FulfillmentV2RequestItem:
    """A DTO object for fulfillment v2 request item."""

    duration: int | None = None
    """Duration in seconds, ignored if the endDate is present"""
    end_date: str | None = None
    """End date time"""
    entitlement_collection_id: str | None = None
    """Entitlement collection id, length 1-128"""
    entitlement_origin: str | None = None
    """Platform origin for the entitlement grant. Valid values: Epic, GooglePlay, IOS, Nintendo, Oculus, Other, Playstation, Steam, System, Twitch, Xbox."""
    item_id: str | None = None
    """Unique identifier for the item to fulfill."""
    item_sku: str | None = None
    """Stock-keeping unit identifier for the item to fulfill."""
    language: str | None = None
    """Language tag for the fulfillment. Allowed formats: en, en-US."""
    metadata: dict[str, Any] | None = None
    """Additional key-value metadata for the fulfillment."""
    order_no: str | None = None
    """Order number associated with this fulfillment."""
    origin: str | None = None
    """Platform origin for the fulfillment. Valid values: Epic, GooglePlay, IOS, Nintendo, Oculus, Other, Playstation, Steam, System, Twitch, Xbox."""
    override_bundle_item_qty: dict[str, int] | None = None
    """Bundle component quantities per bundle, keyed by component item ID. Zero excludes a component; omitted components use catalog quantities. Applied before multiplying by quantity. Retries and revocations use the saved component quantities."""
    quantity: int
    """Number of items to fulfill."""
    region: str | None = None
    """Region for the fulfillment."""
    source: str | None = None
    """Source of the fulfillment. Valid values: ACHIEVEMENT, CONSUME_ENTITLEMENT, DLC, EXPIRATION, GIFT, IAP, IAP_CHARGEBACK_REVERSED, ORDER_REVOCATION, OTHER, PAYMENT, PROMOTION, PURCHASE, REDEEM_CODE, REFERRAL_BONUS, REWARD, SELL_BACK."""
    start_date: str | None = None
    """Start date time"""
    store_id: str | None = None
    """Unique identifier for the store."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "FulfillmentV2RequestItem":
        return cls(
            duration=d.get("duration"),
            end_date=d.get("endDate"),
            entitlement_collection_id=d.get("entitlementCollectionId"),
            entitlement_origin=d.get("entitlementOrigin"),
            item_id=d.get("itemId"),
            item_sku=d.get("itemSku"),
            language=d.get("language"),
            metadata=d.get("metadata"),
            order_no=d.get("orderNo"),
            origin=d.get("origin"),
            override_bundle_item_qty=d.get("overrideBundleItemQty"),
            quantity=d.get("quantity"),
            region=d.get("region"),
            source=d.get("source"),
            start_date=d.get("startDate"),
            store_id=d.get("storeId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.duration is not None:
            out["duration"] = self.duration
        if self.end_date is not None:
            out["endDate"] = self.end_date
        if self.entitlement_collection_id is not None:
            out["entitlementCollectionId"] = self.entitlement_collection_id
        if self.entitlement_origin is not None:
            out["entitlementOrigin"] = self.entitlement_origin
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.item_sku is not None:
            out["itemSku"] = self.item_sku
        if self.language is not None:
            out["language"] = self.language
        if self.metadata is not None:
            out["metadata"] = self.metadata
        if self.order_no is not None:
            out["orderNo"] = self.order_no
        if self.origin is not None:
            out["origin"] = self.origin
        if self.override_bundle_item_qty is not None:
            out["overrideBundleItemQty"] = self.override_bundle_item_qty
        if self.quantity is not None:
            out["quantity"] = self.quantity
        if self.region is not None:
            out["region"] = self.region
        if self.source is not None:
            out["source"] = self.source
        if self.start_date is not None:
            out["startDate"] = self.start_date
        if self.store_id is not None:
            out["storeId"] = self.store_id
        return out
