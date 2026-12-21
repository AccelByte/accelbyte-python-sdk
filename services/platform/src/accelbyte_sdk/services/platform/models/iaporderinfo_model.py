# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .creditsummary_model import CreditSummary
from .entitlementsummary_model import EntitlementSummary


@dataclass(kw_only=True)
class IAPOrderInfo:
    """Summary of an IAP order, including pricing, platform, status, and fulfillment metadata."""

    app_id: str | None = None
    """steam only: the steam app id that sold the order. Orders written before multiple app ids was enabled carry no app id and are returned empty: the configured default app id is mutable, so it is not evidence of which app sold an order in the past"""
    created_at: str
    """Timestamp when the IAP order was created. Format: ISO 8601."""
    credits: list[CreditSummary] | None = None
    """Credit summary"""
    currency_code: str | None = None
    """ISO 4217 currency code for the order price."""
    entitlements: list[EntitlementSummary] | None = None
    """Entitlement summary"""
    fulfilled_time: str | None = None
    """Fulfill time if fulfilled"""
    iap_order_no: str
    """The AGS IAP order number."""
    language: str | None = None
    """BCP 47 language tag for the locale in which the user placed the order."""
    namespace: str
    """Game namespace."""
    price: float | None = None
    """Order price in the smallest unit of the currency (e.g. cents)."""
    product_id: str | None = None
    """Third-party product identifier for the purchased item."""
    quantity: int | None = None
    """Number of units purchased in this order."""
    receipt_data: str | None = None
    """Raw receipt data returned by the platform store, used for verification."""
    region: str | None = None
    """Store region in which the user placed the order."""
    retry_count: int | None = None
    """Number of times the system has retried fulfillment for this order."""
    sandbox: bool | None = None
    """Whether the user placed this order in a sandbox (test) environment."""
    status: str
    """Current processing status of the IAP order."""
    status_reason: str | None = None
    """Reason code explaining the current order status."""
    sync_mode: str | None = None
    """Sync mode, only steam have this value currently."""
    transaction_id: str | None = None
    """Unique identifier for the payment transaction from the platform store."""
    type_: str
    """IAP type"""
    updated_at: str
    """Timestamp when the IAP order was last updated. Format: ISO 8601."""
    user_id: str
    """AccelByte user ID of the player who placed the order."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "IAPOrderInfo":
        return cls(
            app_id=d.get("appId"),
            created_at=d.get("createdAt"),
            credits=[CreditSummary.from_dict(x) for x in d.get("credits") or []],
            currency_code=d.get("currencyCode"),
            entitlements=[
                EntitlementSummary.from_dict(x) for x in d.get("entitlements") or []
            ],
            fulfilled_time=d.get("fulfilledTime"),
            iap_order_no=d.get("iapOrderNo"),
            language=d.get("language"),
            namespace=d.get("namespace"),
            price=d.get("price"),
            product_id=d.get("productId"),
            quantity=d.get("quantity"),
            receipt_data=d.get("receiptData"),
            region=d.get("region"),
            retry_count=d.get("retryCount"),
            sandbox=d.get("sandbox"),
            status=d.get("status"),
            status_reason=d.get("statusReason"),
            sync_mode=d.get("syncMode"),
            transaction_id=d.get("transactionId"),
            type_=d.get("type"),
            updated_at=d.get("updatedAt"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_id is not None:
            out["appId"] = self.app_id
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.credits is not None:
            out["credits"] = [x.to_dict() for x in self.credits]
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.entitlements is not None:
            out["entitlements"] = [x.to_dict() for x in self.entitlements]
        if self.fulfilled_time is not None:
            out["fulfilledTime"] = self.fulfilled_time
        if self.iap_order_no is not None:
            out["iapOrderNo"] = self.iap_order_no
        if self.language is not None:
            out["language"] = self.language
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.price is not None:
            out["price"] = self.price
        if self.product_id is not None:
            out["productId"] = self.product_id
        if self.quantity is not None:
            out["quantity"] = self.quantity
        if self.receipt_data is not None:
            out["receiptData"] = self.receipt_data
        if self.region is not None:
            out["region"] = self.region
        if self.retry_count is not None:
            out["retryCount"] = self.retry_count
        if self.sandbox is not None:
            out["sandbox"] = self.sandbox
        if self.status is not None:
            out["status"] = self.status
        if self.status_reason is not None:
            out["statusReason"] = self.status_reason
        if self.sync_mode is not None:
            out["syncMode"] = self.sync_mode
        if self.transaction_id is not None:
            out["transactionId"] = self.transaction_id
        if self.type_ is not None:
            out["type"] = self.type_
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
