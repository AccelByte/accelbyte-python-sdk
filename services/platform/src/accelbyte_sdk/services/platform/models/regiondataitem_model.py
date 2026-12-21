# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RegionDataItem:
    """Pricing and availability data for an item in a specific region."""

    currency_code: str
    """ISO 4217 currency code for this region's pricing."""
    currency_namespace: str
    """Namespace that defines the currency."""
    currency_type: str
    """Type of currency (real money or virtual)."""
    discount_amount: int | None = None
    """Discount amount, min is 0, max is price"""
    discount_expire_at: str | None = None
    """Discount expire date time"""
    discount_percentage: int | None = None
    """Discount percentage，default is 0, if this value is not 0, it will override the discountAmount"""
    discount_purchase_at: str | None = None
    """Timestamp when the discounted price becomes available for purchase. Format: ISO 8601 (RFC 3339)."""
    discounted_price: int | None = None
    """Price after applying the discount."""
    expire_at: str | None = None
    """Timestamp when this price expires. Format: ISO 8601 (RFC 3339)."""
    price: int | None = None
    """Item price. Set to 0 for free items, or -1 for dynamic pricing."""
    purchase_at: str | None = None
    """Timestamp when the item becomes available for purchase. Format: ISO 8601 (RFC 3339)."""
    trial_price: int | None = None
    """Trial price, required while fixedTrialCycles set, should >=0 and <= price, default same as trialPrice"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RegionDataItem":
        return cls(
            currency_code=d.get("currencyCode"),
            currency_namespace=d.get("currencyNamespace"),
            currency_type=d.get("currencyType"),
            discount_amount=d.get("discountAmount"),
            discount_expire_at=d.get("discountExpireAt"),
            discount_percentage=d.get("discountPercentage"),
            discount_purchase_at=d.get("discountPurchaseAt"),
            discounted_price=d.get("discountedPrice"),
            expire_at=d.get("expireAt"),
            price=d.get("price"),
            purchase_at=d.get("purchaseAt"),
            trial_price=d.get("trialPrice"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.currency_namespace is not None:
            out["currencyNamespace"] = self.currency_namespace
        if self.currency_type is not None:
            out["currencyType"] = self.currency_type
        if self.discount_amount is not None:
            out["discountAmount"] = self.discount_amount
        if self.discount_expire_at is not None:
            out["discountExpireAt"] = self.discount_expire_at
        if self.discount_percentage is not None:
            out["discountPercentage"] = self.discount_percentage
        if self.discount_purchase_at is not None:
            out["discountPurchaseAt"] = self.discount_purchase_at
        if self.discounted_price is not None:
            out["discountedPrice"] = self.discounted_price
        if self.expire_at is not None:
            out["expireAt"] = self.expire_at
        if self.price is not None:
            out["price"] = self.price
        if self.purchase_at is not None:
            out["purchaseAt"] = self.purchase_at
        if self.trial_price is not None:
            out["trialPrice"] = self.trial_price
        return out
