# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .subitemavailableprice_model import SubItemAvailablePrice


@dataclass(kw_only=True)
class AvailablePrice:
    """Current effective price for an item, including discounted price and applicable currency."""

    currency_code: str
    """ISO 4217 currency code for this price (e.g., USD)."""
    currency_namespace: str
    """Namespace of the currency used for this price."""
    discount_expire_at: str | None = None
    """Discount expire date time"""
    discount_purchase_at: str | None = None
    """Timestamp when the discounted price becomes available for purchase. Format: ISO 8601."""
    discounted_price: int
    """Current available discounted price, only calc total discounted price with un-owned durable items if it's a flexible bundle item."""
    expire_at: str | None = None
    """Timestamp when this price expires. Format: ISO 8601."""
    price: int
    """Current full price, only calc total price with un-owned durable items if it's a flexible bundle item."""
    price_details: list[SubItemAvailablePrice] | None = None
    """Only have value when item is flexible bundle and the price is within the effective range"""
    purchase_at: str | None = None
    """Timestamp when the price becomes available for purchase. Format: ISO 8601."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AvailablePrice":
        return cls(
            currency_code=d.get("currencyCode"),
            currency_namespace=d.get("currencyNamespace"),
            discount_expire_at=d.get("discountExpireAt"),
            discount_purchase_at=d.get("discountPurchaseAt"),
            discounted_price=d.get("discountedPrice"),
            expire_at=d.get("expireAt"),
            price=d.get("price"),
            price_details=[
                SubItemAvailablePrice.from_dict(x) for x in d.get("priceDetails") or []
            ],
            purchase_at=d.get("purchaseAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.currency_namespace is not None:
            out["currencyNamespace"] = self.currency_namespace
        if self.discount_expire_at is not None:
            out["discountExpireAt"] = self.discount_expire_at
        if self.discount_purchase_at is not None:
            out["discountPurchaseAt"] = self.discount_purchase_at
        if self.discounted_price is not None:
            out["discountedPrice"] = self.discounted_price
        if self.expire_at is not None:
            out["expireAt"] = self.expire_at
        if self.price is not None:
            out["price"] = self.price
        if self.price_details is not None:
            out["priceDetails"] = [x.to_dict() for x in self.price_details]
        if self.purchase_at is not None:
            out["purchaseAt"] = self.purchase_at
        return out
