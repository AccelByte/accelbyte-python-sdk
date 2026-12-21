# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .additionaldata_model import AdditionalData
from .currencysummary_model import CurrencySummary
from .paymentdata_model import PaymentData


@dataclass(kw_only=True)
class TradeNotification:
    """Payment trade notification sent when a payment order changes state."""

    additional_data: AdditionalData | None = None
    """Extra data attached to the notification."""
    authorised_time: str | None = None
    """The time of the order authorised"""
    chargeback_reversed_time: str | None = None
    """The time of the order chargeback reversed"""
    chargeback_time: str | None = None
    """The time of the order chargeback"""
    charged_time: str | None = None
    """The time of the order charged"""
    created_time: str | None = None
    """The time of the order created"""
    currency: CurrencySummary
    """Currency details for the payment order."""
    custom_parameters: dict[str, Any] | None = None
    """User custom parameters"""
    ext_order_no: str
    """External order number from the payment provider."""
    ext_tx_id: str | None = None
    """External transaction id"""
    ext_user_id: str | None = None
    """Optional, external user id, can be the character id"""
    issued_at: str
    """Event issued at"""
    metadata: dict[str, str] | None = None
    """Additional metadata attached to the notification."""
    namespace: str
    """Namespace which event issues from"""
    nonce_str: str
    """Random string"""
    payment_data: PaymentData | None = None
    """Payment-specific data for the order."""
    payment_method: str | None = None
    """Payment method used for the order."""
    payment_method_fee: int | None = None
    """Fee charged by the payment method."""
    payment_order_no: str
    """Internal payment order number."""
    payment_provider: str
    """Payment provider that processed the order."""
    payment_provider_fee: int | None = None
    """Fee charged by the payment provider."""
    payment_station_url: str | None = None
    """URL of the payment station used for the order."""
    price: int
    """Payment order price"""
    refunded_time: str | None = None
    """The time of the order refunded"""
    sales_tax: int | None = None
    """Payment order sales tax"""
    sandbox: bool
    """Whether the order ran in sandbox mode."""
    sku: str | None = None
    """Optional, unique identity for the item"""
    status: str
    """Payment order status"""
    status_reason: str | None = None
    """Payment order status reason"""
    subscription_id: str | None = None
    """Subscription id if exist"""
    subtotal_price: int | None = None
    """Subtotal price before taxes and fees."""
    target_namespace: str | None = None
    """Target namespace for the notification, typically the game namespace."""
    target_user_id: str | None = None
    """Target user ID for the notification, typically the user ID in the game namespace."""
    tax: int | None = None
    """Payment total tax"""
    total_price: int | None = None
    """Total price including taxes and fees."""
    total_tax: int | None = None
    """Total tax amount applied to the order."""
    tx_end_time: str | None = None
    """Transaction end date time"""
    type_: str
    """Notification type: payment"""
    user_id: str | None = None
    """User id in namespace, will be null if there's targetUserId"""
    vat: int | None = None
    """Payment order VAT"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "TradeNotification":
        return cls(
            additional_data=AdditionalData.from_dict(d["additionalData"])
            if d.get("additionalData")
            else None,
            authorised_time=d.get("authorisedTime"),
            chargeback_reversed_time=d.get("chargebackReversedTime"),
            chargeback_time=d.get("chargebackTime"),
            charged_time=d.get("chargedTime"),
            created_time=d.get("createdTime"),
            currency=CurrencySummary.from_dict(d["currency"])
            if d.get("currency")
            else None,
            custom_parameters=d.get("customParameters"),
            ext_order_no=d.get("extOrderNo"),
            ext_tx_id=d.get("extTxId"),
            ext_user_id=d.get("extUserId"),
            issued_at=d.get("issuedAt"),
            metadata=d.get("metadata"),
            namespace=d.get("namespace"),
            nonce_str=d.get("nonceStr"),
            payment_data=PaymentData.from_dict(d["paymentData"])
            if d.get("paymentData")
            else None,
            payment_method=d.get("paymentMethod"),
            payment_method_fee=d.get("paymentMethodFee"),
            payment_order_no=d.get("paymentOrderNo"),
            payment_provider=d.get("paymentProvider"),
            payment_provider_fee=d.get("paymentProviderFee"),
            payment_station_url=d.get("paymentStationUrl"),
            price=d.get("price"),
            refunded_time=d.get("refundedTime"),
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
            total_price=d.get("totalPrice"),
            total_tax=d.get("totalTax"),
            tx_end_time=d.get("txEndTime"),
            type_=d.get("type"),
            user_id=d.get("userId"),
            vat=d.get("vat"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.additional_data is not None:
            out["additionalData"] = self.additional_data.to_dict()
        if self.authorised_time is not None:
            out["authorisedTime"] = self.authorised_time
        if self.chargeback_reversed_time is not None:
            out["chargebackReversedTime"] = self.chargeback_reversed_time
        if self.chargeback_time is not None:
            out["chargebackTime"] = self.chargeback_time
        if self.charged_time is not None:
            out["chargedTime"] = self.charged_time
        if self.created_time is not None:
            out["createdTime"] = self.created_time
        if self.currency is not None:
            out["currency"] = self.currency.to_dict()
        if self.custom_parameters is not None:
            out["customParameters"] = self.custom_parameters
        if self.ext_order_no is not None:
            out["extOrderNo"] = self.ext_order_no
        if self.ext_tx_id is not None:
            out["extTxId"] = self.ext_tx_id
        if self.ext_user_id is not None:
            out["extUserId"] = self.ext_user_id
        if self.issued_at is not None:
            out["issuedAt"] = self.issued_at
        if self.metadata is not None:
            out["metadata"] = self.metadata
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.nonce_str is not None:
            out["nonceStr"] = self.nonce_str
        if self.payment_data is not None:
            out["paymentData"] = self.payment_data.to_dict()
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
        if self.refunded_time is not None:
            out["refundedTime"] = self.refunded_time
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
        if self.total_price is not None:
            out["totalPrice"] = self.total_price
        if self.total_tax is not None:
            out["totalTax"] = self.total_tax
        if self.tx_end_time is not None:
            out["txEndTime"] = self.tx_end_time
        if self.type_ is not None:
            out["type"] = self.type_
        if self.user_id is not None:
            out["userId"] = self.user_id
        if self.vat is not None:
            out["vat"] = self.vat
        return out
