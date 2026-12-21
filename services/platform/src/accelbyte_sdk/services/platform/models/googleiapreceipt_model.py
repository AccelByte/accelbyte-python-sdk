# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class GoogleIAPReceipt:
    """Google Play IAP receipt for verifying and processing an in-app purchase."""

    auto_ack: bool | None = None
    """If invoke Google play's Acknowledge after sync & fulfill item, default: false."""
    auto_consume: bool | None = None
    """If invoke Google play's Consume after sync & fulfill item, default: false."""
    language: str | None = None
    """Language tag for the receipt. Allowed formats: en, en-US."""
    order_id: str
    """OrderId returned from google play"""
    package_name: str
    """App package name"""
    product_id: str | None = None
    """Product SKU as returned by Google Play. Required for in-app products; optional for subscriptions."""
    purchase_time: int | None = None
    """Purchase timestamp from Google Play. Required for in-app products; optional for subscriptions."""
    purchase_token: str
    """Purchase token that Google Play returns after a successful transaction."""
    region: str | None = None
    """Country value from ISO countries"""
    subscription_purchase: bool | None = None
    """Is subscription product"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "GoogleIAPReceipt":
        return cls(
            auto_ack=d.get("autoAck"),
            auto_consume=d.get("autoConsume"),
            language=d.get("language"),
            order_id=d.get("orderId"),
            package_name=d.get("packageName"),
            product_id=d.get("productId"),
            purchase_time=d.get("purchaseTime"),
            purchase_token=d.get("purchaseToken"),
            region=d.get("region"),
            subscription_purchase=d.get("subscriptionPurchase"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.auto_ack is not None:
            out["autoAck"] = self.auto_ack
        if self.auto_consume is not None:
            out["autoConsume"] = self.auto_consume
        if self.language is not None:
            out["language"] = self.language
        if self.order_id is not None:
            out["orderId"] = self.order_id
        if self.package_name is not None:
            out["packageName"] = self.package_name
        if self.product_id is not None:
            out["productId"] = self.product_id
        if self.purchase_time is not None:
            out["purchaseTime"] = self.purchase_time
        if self.purchase_token is not None:
            out["purchaseToken"] = self.purchase_token
        if self.region is not None:
            out["region"] = self.region
        if self.subscription_purchase is not None:
            out["subscriptionPurchase"] = self.subscription_purchase
        return out
