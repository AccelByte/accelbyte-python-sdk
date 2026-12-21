# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .currencysummary_model import CurrencySummary
from .transaction_model import Transaction


@dataclass(kw_only=True)
class PaymentOrderInfo:
    """Detailed information about a payment order, including payment method, provider, and pricing."""

    authorised_time: str | None = None
    """The time of the order authorised"""
    channel: str
    """Payment order channel: EXTERNAL or INTERNAL"""
    chargeback_reversed_time: str | None = None
    """The time of the order chargeback reversed time"""
    chargeback_time: str | None = None
    """The time of the order chargeback time"""
    charged_time: str | None = None
    """The time of the order charged"""
    charging: bool | None = None
    """If charging is true, means user have finished transaction, platform is waiting for payment notification"""
    created_at: str
    """Timestamp when the order was created. Format: ISO 8601."""
    created_time: str | None = None
    """The time of the order created"""
    currency: CurrencySummary
    """Payment order currency info"""
    custom_parameters: dict[str, Any] | None = None
    """User custom parameters"""
    description: str | None = None
    """Order description"""
    ext_order_no: str
    """External order number"""
    ext_user_id: str | None = None
    """Optional, external user id, can be the character id"""
    item_type: str | None = None
    """Order item type"""
    language: str | None = None
    """Payment user language"""
    metadata: dict[str, str] | None = None
    """Additional key-value metadata attached to the payment order."""
    namespace: str
    """Payment order namespace"""
    notify_url: str | None = None
    """The notify url if customized"""
    omit_notification: bool | None = None
    """TEST PURPOSE, if set it will not send async notification to the API invoker, only can set true while this payment is sandbox"""
    payment_method: str | None = None
    """Payment method used for the order."""
    payment_method_fee: int | None = None
    """Fee charged by the payment method provider."""
    payment_order_no: str
    """Unique identifier for the payment order."""
    payment_provider: str | None = None
    """Payment service provider handling the order."""
    payment_provider_fee: int | None = None
    """Fee charged by the payment provider."""
    payment_station_url: str | None = None
    """URL for the payment station where the user completes the payment."""
    price: int
    """Payment order price"""
    recurring_payment_order_no: str | None = None
    """Recurring payment order which has recurring token, will do recurring payment if present, otherwise start normal payment flow"""
    refunded_time: str | None = None
    """The time of the order refunded"""
    region: str | None = None
    """Payment user region"""
    return_url: str | None = None
    """The return url if customized"""
    sales_tax: int | None = None
    """Payment order sales tax"""
    sandbox: bool
    """Whether this order was placed in sandbox mode."""
    sku: str | None = None
    """Optional, unique identity for the item"""
    status: str
    """Payment order status"""
    status_reason: str | None = None
    """Payment order status reason"""
    subscription_id: str | None = None
    """Subscription ID for recurring payments; the system saves the payment token under this ID."""
    subtotal_price: int | None = None
    """Order price before taxes and fees, in the smallest currency unit."""
    target_namespace: str | None = None
    """The game namespace if it's an external in-game-purchase that resides in publisher namespace"""
    target_user_id: str | None = None
    """The user id in game namespace if it's an external in-game-purchase that resides in publisher namespace"""
    tax: int | None = None
    """Payment total tax"""
    title: str
    """Order title"""
    total_price: int | None = None
    """Total order price including taxes and fees, in the smallest currency unit."""
    total_tax: int | None = None
    """Total tax amount for the order, in the smallest currency unit."""
    transactions: list[Transaction] | None = None
    """Payment order transactions"""
    updated_at: str
    """Timestamp when the order was last updated. Format: ISO 8601."""
    user_id: str
    """AccelByte user ID."""
    vat: int | None = None
    """Payment order VAT"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PaymentOrderInfo":
        return cls(
            authorised_time=d.get("authorisedTime"),
            channel=d.get("channel"),
            chargeback_reversed_time=d.get("chargebackReversedTime"),
            chargeback_time=d.get("chargebackTime"),
            charged_time=d.get("chargedTime"),
            charging=d.get("charging"),
            created_at=d.get("createdAt"),
            created_time=d.get("createdTime"),
            currency=CurrencySummary.from_dict(d["currency"])
            if d.get("currency")
            else None,
            custom_parameters=d.get("customParameters"),
            description=d.get("description"),
            ext_order_no=d.get("extOrderNo"),
            ext_user_id=d.get("extUserId"),
            item_type=d.get("itemType"),
            language=d.get("language"),
            metadata=d.get("metadata"),
            namespace=d.get("namespace"),
            notify_url=d.get("notifyUrl"),
            omit_notification=d.get("omitNotification"),
            payment_method=d.get("paymentMethod"),
            payment_method_fee=d.get("paymentMethodFee"),
            payment_order_no=d.get("paymentOrderNo"),
            payment_provider=d.get("paymentProvider"),
            payment_provider_fee=d.get("paymentProviderFee"),
            payment_station_url=d.get("paymentStationUrl"),
            price=d.get("price"),
            recurring_payment_order_no=d.get("recurringPaymentOrderNo"),
            refunded_time=d.get("refundedTime"),
            region=d.get("region"),
            return_url=d.get("returnUrl"),
            sales_tax=d.get("salesTax"),
            sandbox=d.get("sandbox"),
            sku=d.get("sku"),
            status=d.get("status"),
            status_reason=d.get("statusReason"),
            subscription_id=d.get("subscriptionId"),
            subtotal_price=d.get("subtotalPrice"),
            target_namespace=d.get("targetNamespace"),
            target_user_id=d.get("targetUserId"),
            tax=d.get("tax"),
            title=d.get("title"),
            total_price=d.get("totalPrice"),
            total_tax=d.get("totalTax"),
            transactions=[
                Transaction.from_dict(x) for x in d.get("transactions") or []
            ],
            updated_at=d.get("updatedAt"),
            user_id=d.get("userId"),
            vat=d.get("vat"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.authorised_time is not None:
            out["authorisedTime"] = self.authorised_time
        if self.channel is not None:
            out["channel"] = self.channel
        if self.chargeback_reversed_time is not None:
            out["chargebackReversedTime"] = self.chargeback_reversed_time
        if self.chargeback_time is not None:
            out["chargebackTime"] = self.chargeback_time
        if self.charged_time is not None:
            out["chargedTime"] = self.charged_time
        if self.charging is not None:
            out["charging"] = self.charging
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.created_time is not None:
            out["createdTime"] = self.created_time
        if self.currency is not None:
            out["currency"] = self.currency.to_dict()
        if self.custom_parameters is not None:
            out["customParameters"] = self.custom_parameters
        if self.description is not None:
            out["description"] = self.description
        if self.ext_order_no is not None:
            out["extOrderNo"] = self.ext_order_no
        if self.ext_user_id is not None:
            out["extUserId"] = self.ext_user_id
        if self.item_type is not None:
            out["itemType"] = self.item_type
        if self.language is not None:
            out["language"] = self.language
        if self.metadata is not None:
            out["metadata"] = self.metadata
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.notify_url is not None:
            out["notifyUrl"] = self.notify_url
        if self.omit_notification is not None:
            out["omitNotification"] = self.omit_notification
        if self.payment_method is not None:
            out["paymentMethod"] = self.payment_method
        if self.payment_method_fee is not None:
            out["paymentMethodFee"] = self.payment_method_fee
        if self.payment_order_no is not None:
            out["paymentOrderNo"] = self.payment_order_no
        if self.payment_provider is not None:
            out["paymentProvider"] = self.payment_provider
        if self.payment_provider_fee is not None:
            out["paymentProviderFee"] = self.payment_provider_fee
        if self.payment_station_url is not None:
            out["paymentStationUrl"] = self.payment_station_url
        if self.price is not None:
            out["price"] = self.price
        if self.recurring_payment_order_no is not None:
            out["recurringPaymentOrderNo"] = self.recurring_payment_order_no
        if self.refunded_time is not None:
            out["refundedTime"] = self.refunded_time
        if self.region is not None:
            out["region"] = self.region
        if self.return_url is not None:
            out["returnUrl"] = self.return_url
        if self.sales_tax is not None:
            out["salesTax"] = self.sales_tax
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
        if self.target_namespace is not None:
            out["targetNamespace"] = self.target_namespace
        if self.target_user_id is not None:
            out["targetUserId"] = self.target_user_id
        if self.tax is not None:
            out["tax"] = self.tax
        if self.title is not None:
            out["title"] = self.title
        if self.total_price is not None:
            out["totalPrice"] = self.total_price
        if self.total_tax is not None:
            out["totalTax"] = self.total_tax
        if self.transactions is not None:
            out["transactions"] = [x.to_dict() for x in self.transactions]
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        if self.vat is not None:
            out["vat"] = self.vat
        return out
