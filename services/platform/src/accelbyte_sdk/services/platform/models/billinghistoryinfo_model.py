# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .billingaccount_model import BillingAccount
from .currencysummary_model import CurrencySummary


@dataclass(kw_only=True)
class BillingHistoryInfo:
    """Billing history record for a subscription charge attempt, including status, amounts, and payment details."""

    amount: int
    """Charge amount"""
    billing_account: BillingAccount | None = None
    """Payment account and method used for this billing attempt."""
    change_billing_account: bool | None = None
    """Is this payment for billing account change"""
    created_at: str
    """Timestamp when this billing record was created. Format: ISO 8601."""
    currency: CurrencySummary
    """Currency details for this billing transaction."""
    description: str | None = None
    """Subscription description"""
    ext_tx_id: str | None = None
    """External transaction id"""
    item_id: str
    """Unique identifier for the item in this billing record."""
    namespace: str
    """Game namespace"""
    payment_order_no: str | None = None
    """Payment order number associated with this billing record."""
    recurring_order_no: str
    """Recurring order No for this billing"""
    retry_attempted: int | None = None
    """Already retry attempted No"""
    sandbox: bool
    """Whether this billing occurred in a sandbox (test) environment. Defaults to false."""
    sku: str | None = None
    """Subscription sku"""
    status: str
    """Billing history status"""
    status_reason: str | None = None
    """Human-readable reason for the current billing status."""
    subscription_id: str
    """Unique identifier for the subscription this billing belongs to."""
    subtotal_price: int | None = None
    """Subtotal amount before tax, in the smallest currency unit."""
    title: str
    """Subscription title"""
    total_price: int | None = None
    """Total charged amount including tax, in the smallest currency unit."""
    total_tax: int | None = None
    """Total tax amount, in the smallest currency unit."""
    tx_end_time: str | None = None
    """Transaction end time"""
    updated_at: str
    """Timestamp when this billing record was last updated. Format: ISO 8601."""
    user_id: str
    """AccelByte user ID"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "BillingHistoryInfo":
        return cls(
            amount=d.get("amount"),
            billing_account=BillingAccount.from_dict(d["billingAccount"])
            if d.get("billingAccount")
            else None,
            change_billing_account=d.get("changeBillingAccount"),
            created_at=d.get("createdAt"),
            currency=CurrencySummary.from_dict(d["currency"])
            if d.get("currency")
            else None,
            description=d.get("description"),
            ext_tx_id=d.get("extTxId"),
            item_id=d.get("itemId"),
            namespace=d.get("namespace"),
            payment_order_no=d.get("paymentOrderNo"),
            recurring_order_no=d.get("recurringOrderNo"),
            retry_attempted=d.get("retryAttempted"),
            sandbox=d.get("sandbox"),
            sku=d.get("sku"),
            status=d.get("status"),
            status_reason=d.get("statusReason"),
            subscription_id=d.get("subscriptionId"),
            subtotal_price=d.get("subtotalPrice"),
            title=d.get("title"),
            total_price=d.get("totalPrice"),
            total_tax=d.get("totalTax"),
            tx_end_time=d.get("txEndTime"),
            updated_at=d.get("updatedAt"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.amount is not None:
            out["amount"] = self.amount
        if self.billing_account is not None:
            out["billingAccount"] = self.billing_account.to_dict()
        if self.change_billing_account is not None:
            out["changeBillingAccount"] = self.change_billing_account
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.currency is not None:
            out["currency"] = self.currency.to_dict()
        if self.description is not None:
            out["description"] = self.description
        if self.ext_tx_id is not None:
            out["extTxId"] = self.ext_tx_id
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.payment_order_no is not None:
            out["paymentOrderNo"] = self.payment_order_no
        if self.recurring_order_no is not None:
            out["recurringOrderNo"] = self.recurring_order_no
        if self.retry_attempted is not None:
            out["retryAttempted"] = self.retry_attempted
        if self.sandbox is not None:
            out["sandbox"] = self.sandbox
        if self.sku is not None:
            out["sku"] = self.sku
        if self.status is not None:
            out["status"] = self.status
        if self.status_reason is not None:
            out["statusReason"] = self.status_reason
        if self.subscription_id is not None:
            out["subscriptionId"] = self.subscription_id
        if self.subtotal_price is not None:
            out["subtotalPrice"] = self.subtotal_price
        if self.title is not None:
            out["title"] = self.title
        if self.total_price is not None:
            out["totalPrice"] = self.total_price
        if self.total_tax is not None:
            out["totalTax"] = self.total_tax
        if self.tx_end_time is not None:
            out["txEndTime"] = self.tx_end_time
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
