# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .ordercreationoptions_model import OrderCreationOptions
from .currencysummary_model import CurrencySummary
from .deductiondetail_model import DeductionDetail
from .itemsnapshot_model import ItemSnapshot
from .orderbundleiteminfo_model import OrderBundleItemInfo


@dataclass(kw_only=True)
class OrderInfo:
    """Order record with payment details, status tracking, and fulfillment information."""

    chargeback_reversed_time: str | None = None
    """The time of the order chargeback reversed"""
    chargeback_time: str | None = None
    """The time of the order chargeback"""
    charged_time: str | None = None
    """The time of the order charged"""
    created_at: str
    """Timestamp when the order was created. Format: ISO 8601 (RFC 3339)."""
    created_time: str | None = None
    """The time of the order created"""
    creation_options: OrderCreationOptions | None = None
    """The creation options of this order"""
    currency: CurrencySummary
    """Currency details for this order."""
    deduction: int
    """Total deduction amount; the order final price equals the discounted price minus this value."""
    deduction_details: list[DeductionDetail] | None = None
    """Deduction details, include every discount code actual deducted value"""
    discounted_price: int
    """Order discounted price"""
    expire_time: str | None = None
    """Payment expire time"""
    ext: dict[str, Any] | None = None
    """Extra field to store external order information"""
    fulfilled_time: str | None = None
    """The time of the order fulfilled"""
    fulfillment_transaction_id: str | None = None
    """Transaction ID used by V3 fulfillment and revocation"""
    fulfillment_version: int | None = None
    """Fulfillment version. Missing or legacy versions use legacy revocation; 3 uses transactional V3 revocation."""
    item_id: str
    """Unique identifier for the item in this order."""
    item_snapshot: ItemSnapshot | None = None
    """Snapshot of the item details at the time the user placed the order."""
    language: str | None = None
    """Order created language"""
    namespace: str
    """Order namespace"""
    order_bundle_item_infos: list[OrderBundleItemInfo] | None = None
    """Order information of flexible bundle item price details, include item owned info."""
    order_no: str
    """Unique order number identifying this transaction."""
    payment_method: str | None = None
    """Payment method used for this order."""
    payment_method_fee: int | None = None
    """Fee charged by the payment method."""
    payment_order_no: str | None = None
    """Order number assigned by the payment provider."""
    payment_provider: str | None = None
    """Payment service provider used to process this order."""
    payment_provider_fee: int | None = None
    """Fee charged by the payment provider."""
    payment_remain_seconds: int
    """Seconds remaining before the payment window expires."""
    payment_station_url: str | None = None
    """URL of the payment station where the user completes payment."""
    price: int
    """Order price"""
    quantity: int
    """Order quantity"""
    refunded_time: str | None = None
    """The time of the order refunded"""
    region: str | None = None
    """Order created region"""
    sales_tax: int | None = None
    """Order sales tax"""
    sandbox: bool
    """Whether the user placed this order in sandbox mode."""
    status: str
    """Order status"""
    status_reason: str | None = None
    """Order status reason"""
    subtotal_price: int | None = None
    """Order subtotal before tax and fees."""
    tax: int | None = None
    """Order total tax"""
    total_price: int | None = None
    """Total price of the order including all fees and taxes."""
    total_tax: int | None = None
    """Total tax amount applied to this order."""
    updated_at: str
    """Timestamp when the order was last updated. Format: ISO 8601 (RFC 3339)."""
    user_id: str
    """AccelByte user ID."""
    vat: int | None = None
    """Order VAT"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OrderInfo":
        return cls(
            chargeback_reversed_time=d.get("chargebackReversedTime"),
            chargeback_time=d.get("chargebackTime"),
            charged_time=d.get("chargedTime"),
            created_at=d.get("createdAt"),
            created_time=d.get("createdTime"),
            creation_options=OrderCreationOptions.from_dict(d["creationOptions"])
            if d.get("creationOptions")
            else None,
            currency=CurrencySummary.from_dict(d["currency"])
            if d.get("currency")
            else None,
            deduction=d.get("deduction"),
            deduction_details=[
                DeductionDetail.from_dict(x) for x in d.get("deductionDetails") or []
            ],
            discounted_price=d.get("discountedPrice"),
            expire_time=d.get("expireTime"),
            ext=d.get("ext"),
            fulfilled_time=d.get("fulfilledTime"),
            fulfillment_transaction_id=d.get("fulfillmentTransactionId"),
            fulfillment_version=d.get("fulfillmentVersion"),
            item_id=d.get("itemId"),
            item_snapshot=ItemSnapshot.from_dict(d["itemSnapshot"])
            if d.get("itemSnapshot")
            else None,
            language=d.get("language"),
            namespace=d.get("namespace"),
            order_bundle_item_infos=[
                OrderBundleItemInfo.from_dict(x)
                for x in d.get("orderBundleItemInfos") or []
            ],
            order_no=d.get("orderNo"),
            payment_method=d.get("paymentMethod"),
            payment_method_fee=d.get("paymentMethodFee"),
            payment_order_no=d.get("paymentOrderNo"),
            payment_provider=d.get("paymentProvider"),
            payment_provider_fee=d.get("paymentProviderFee"),
            payment_remain_seconds=d.get("paymentRemainSeconds"),
            payment_station_url=d.get("paymentStationUrl"),
            price=d.get("price"),
            quantity=d.get("quantity"),
            refunded_time=d.get("refundedTime"),
            region=d.get("region"),
            sales_tax=d.get("salesTax"),
            sandbox=d.get("sandbox"),
            status=d.get("status"),
            status_reason=d.get("statusReason"),
            subtotal_price=d.get("subtotalPrice"),
            tax=d.get("tax"),
            total_price=d.get("totalPrice"),
            total_tax=d.get("totalTax"),
            updated_at=d.get("updatedAt"),
            user_id=d.get("userId"),
            vat=d.get("vat"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.chargeback_reversed_time is not None:
            out["chargebackReversedTime"] = self.chargeback_reversed_time
        if self.chargeback_time is not None:
            out["chargebackTime"] = self.chargeback_time
        if self.charged_time is not None:
            out["chargedTime"] = self.charged_time
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.created_time is not None:
            out["createdTime"] = self.created_time
        if self.creation_options is not None:
            out["creationOptions"] = self.creation_options.to_dict()
        if self.currency is not None:
            out["currency"] = self.currency.to_dict()
        if self.deduction is not None:
            out["deduction"] = self.deduction
        if self.deduction_details is not None:
            out["deductionDetails"] = [x.to_dict() for x in self.deduction_details]
        if self.discounted_price is not None:
            out["discountedPrice"] = self.discounted_price
        if self.expire_time is not None:
            out["expireTime"] = self.expire_time
        if self.ext is not None:
            out["ext"] = self.ext
        if self.fulfilled_time is not None:
            out["fulfilledTime"] = self.fulfilled_time
        if self.fulfillment_transaction_id is not None:
            out["fulfillmentTransactionId"] = self.fulfillment_transaction_id
        if self.fulfillment_version is not None:
            out["fulfillmentVersion"] = self.fulfillment_version
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.item_snapshot is not None:
            out["itemSnapshot"] = self.item_snapshot.to_dict()
        if self.language is not None:
            out["language"] = self.language
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.order_bundle_item_infos is not None:
            out["orderBundleItemInfos"] = [
                x.to_dict() for x in self.order_bundle_item_infos
            ]
        if self.order_no is not None:
            out["orderNo"] = self.order_no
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
        if self.payment_remain_seconds is not None:
            out["paymentRemainSeconds"] = self.payment_remain_seconds
        if self.payment_station_url is not None:
            out["paymentStationUrl"] = self.payment_station_url
        if self.price is not None:
            out["price"] = self.price
        if self.quantity is not None:
            out["quantity"] = self.quantity
        if self.refunded_time is not None:
            out["refundedTime"] = self.refunded_time
        if self.region is not None:
            out["region"] = self.region
        if self.sales_tax is not None:
            out["salesTax"] = self.sales_tax
        if self.sandbox is not None:
            out["sandbox"] = self.sandbox
        if self.status is not None:
            out["status"] = self.status
        if self.status_reason is not None:
            out["statusReason"] = self.status_reason
        if self.subtotal_price is not None:
            out["subtotalPrice"] = self.subtotal_price
        if self.tax is not None:
            out["tax"] = self.tax
        if self.total_price is not None:
            out["totalPrice"] = self.total_price
        if self.total_tax is not None:
            out["totalTax"] = self.total_tax
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        if self.vat is not None:
            out["vat"] = self.vat
        return out
