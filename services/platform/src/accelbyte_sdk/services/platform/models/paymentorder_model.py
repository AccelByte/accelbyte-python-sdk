# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .currencysummary_model import CurrencySummary
from .paymentorderneonpayconfig_model import PaymentOrderNeonPayConfig
from .paymentdata_model import PaymentData
from .transaction_model import Transaction


@dataclass(kw_only=True)
class PaymentOrder:
    """Full payment order record with status, pricing, and provider details."""

    authorised_time: str | None = None
    """Timestamp when the order was authorised. Format: ISO 8601 (RFC 3339)."""
    channel: str | None = None
    """Channel through which the user placed the order. Valid values: EXTERNAL, INTERNAL."""
    chargeback_reversed_time: str | None = None
    """Timestamp when the chargeback was reversed. Format: ISO 8601 (RFC 3339)."""
    chargeback_time: str | None = None
    """Timestamp when the chargeback was initiated. Format: ISO 8601 (RFC 3339)."""
    charged_time: str | None = None
    """Timestamp when the order was charged. Format: ISO 8601 (RFC 3339)."""
    charging: bool | None = None
    """Whether the order charge is in progress."""
    checkout_url: str | None = None
    """URL for the payment checkout page."""
    checkout_url_expired_at: str | None = None
    """Timestamp when the checkout URL expires. Format: ISO 8601 (RFC 3339)."""
    checkout_url_valid: bool | None = None
    """Whether the checkout URL is still valid."""
    created_at: str | None = None
    """Timestamp when the order was created. Format: ISO 8601 (RFC 3339)."""
    created_time: str | None = None
    """Timestamp when the order was created. Format: ISO 8601 (RFC 3339)."""
    currency: CurrencySummary | None = None
    custom_parameters: dict[str, Any] | None = None
    """User-defined parameters attached to this order."""
    description: str | None = None
    ext_order_no: str | None = None
    """External order number from the calling system."""
    ext_user_id: str | None = None
    """Optional external user identifier, such as a character ID."""
    item_type: str | None = None
    """Type of item associated with this payment order."""
    language: str | None = None
    """Language tag for the order, for example en or en-US."""
    metadata: dict[str, str] | None = None
    """Arbitrary metadata attached to this order."""
    namespace: str | None = None
    """Game namespace."""
    neon_pay_config: PaymentOrderNeonPayConfig | None = None
    notify_url: str | None = None
    """Custom URL to receive payment event notifications."""
    omit_notification: bool | None = None
    """Whether to suppress async notification delivery. For testing purposes only."""
    payment_data: PaymentData | None = None
    payment_method: str | None = None
    """Payment method used for this order."""
    payment_method_fee: int | None = None
    """Fee charged by the payment method."""
    payment_order_no: str | None = None
    """Unique payment order number."""
    payment_provider: str | None = None
    """Payment service provider used for this order."""
    payment_provider_fee: int | None = None
    """Fee charged by the payment provider."""
    payment_station_url: str | None = None
    """URL of the payment station where the user completes payment."""
    platform: str | None = None
    """Platform on which the user placed this order."""
    price: int | None = None
    """Order price."""
    recurring_payment_order_no: str | None = None
    """Order number of the recurring payment that holds the saved payment token."""
    refunded_time: str | None = None
    """Timestamp when the order was refunded. Format: ISO 8601 (RFC 3339)."""
    region: str | None = None
    """ISO country code for the user's region."""
    return_url: str | None = None
    """URL to redirect the user to after payment is complete."""
    rvn: int | None = None
    """Record version number used for optimistic concurrency control."""
    sales_tax: int | None = None
    """Sales tax amount applied to this order."""
    sandbox: bool | None = None
    """Whether the user placed this order in sandbox mode."""
    sku: str | None = None
    """Optional unique SKU for the item."""
    state: str | None = None
    """Internal state of the payment order."""
    status: str | None = None
    """Current status of the payment order."""
    status_reason: str | None = None
    """Reason for the current order status."""
    subscription_id: str | None = None
    """Subscription ID for recurring payment orders; the system saves the payment token under this ID."""
    subtotal_price: int | None = None
    """Order subtotal before tax and fees."""
    target_namespace: str | None = None
    """Game namespace for external in-game purchases."""
    target_user_id: str | None = None
    """User ID in the game namespace for external in-game purchases."""
    tax: int | None = None
    """Tax amount applied to this order."""
    title: str | None = None
    """Title of the order."""
    total_price: int | None = None
    """Total order price including all fees and taxes."""
    total_tax: int | None = None
    """Total tax amount applied to this order."""
    transactions: list[Transaction] | None = None
    """List of transactions associated with this payment order."""
    updated_at: str | None = None
    """Timestamp when the order was last updated. Format: ISO 8601 (RFC 3339)."""
    user_id: str | None = None
    """AccelByte user ID."""
    vat: int | None = None
    """VAT amount applied to this order."""
    zip_code: str | None = None
    """Postal code for the billing address."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PaymentOrder":
        return cls(
            authorised_time=d.get("authorisedTime"),
            channel=d.get("channel"),
            chargeback_reversed_time=d.get("chargebackReversedTime"),
            chargeback_time=d.get("chargebackTime"),
            charged_time=d.get("chargedTime"),
            charging=d.get("charging"),
            checkout_url=d.get("checkoutUrl"),
            checkout_url_expired_at=d.get("checkoutUrlExpiredAt"),
            checkout_url_valid=d.get("checkoutUrlValid"),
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
            neon_pay_config=PaymentOrderNeonPayConfig.from_dict(d["neonPayConfig"])
            if d.get("neonPayConfig")
            else None,
            notify_url=d.get("notifyUrl"),
            omit_notification=d.get("omitNotification"),
            payment_data=PaymentData.from_dict(d["paymentData"])
            if d.get("paymentData")
            else None,
            payment_method=d.get("paymentMethod"),
            payment_method_fee=d.get("paymentMethodFee"),
            payment_order_no=d.get("paymentOrderNo"),
            payment_provider=d.get("paymentProvider"),
            payment_provider_fee=d.get("paymentProviderFee"),
            payment_station_url=d.get("paymentStationUrl"),
            platform=d.get("platform"),
            price=d.get("price"),
            recurring_payment_order_no=d.get("recurringPaymentOrderNo"),
            refunded_time=d.get("refundedTime"),
            region=d.get("region"),
            return_url=d.get("returnUrl"),
            rvn=d.get("rvn"),
            sales_tax=d.get("salesTax"),
            sandbox=d.get("sandbox"),
            sku=d.get("sku"),
            state=d.get("state"),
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
            zip_code=d.get("zipCode"),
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
        if self.checkout_url is not None:
            out["checkoutUrl"] = self.checkout_url
        if self.checkout_url_expired_at is not None:
            out["checkoutUrlExpiredAt"] = self.checkout_url_expired_at
        if self.checkout_url_valid is not None:
            out["checkoutUrlValid"] = self.checkout_url_valid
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
        if self.neon_pay_config is not None:
            out["neonPayConfig"] = self.neon_pay_config.to_dict()
        if self.notify_url is not None:
            out["notifyUrl"] = self.notify_url
        if self.omit_notification is not None:
            out["omitNotification"] = self.omit_notification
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
        if self.platform is not None:
            out["platform"] = self.platform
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
        if self.rvn is not None:
            out["rvn"] = self.rvn
        if self.sales_tax is not None:
            out["salesTax"] = self.sales_tax
        if self.sandbox is not None:
            out["sandbox"] = self.sandbox
        if self.sku is not None:
            out["sku"] = self.sku
        if self.state is not None:
            out["state"] = self.state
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
        if self.zip_code is not None:
            out["zipCode"] = self.zip_code
        return out
