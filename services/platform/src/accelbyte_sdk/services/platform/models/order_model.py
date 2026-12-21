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
from .paymentdata_model import PaymentData


@dataclass(kw_only=True)
class Order:
    """Store order record with full pricing, payment, fulfillment, and status history."""

    chargeback_reversed_time: str | None = None
    """Timestamp when the system reversed the chargeback. Format: ISO 8601."""
    chargeback_time: str | None = None
    """Timestamp of when the chargeback occurred. Format: ISO 8601."""
    charged: bool | None = None
    """Whether the order was charged."""
    charged_time: str | None = None
    """Timestamp when the order was charged. Format: ISO 8601."""
    count_item_id: str | None = None
    """Unique identifier for the item used to count purchase limits."""
    count_namespace: str | None = None
    """Namespace used for purchase limit counting."""
    count_user_id: str | None = None
    """AccelByte user ID used for purchase limit counting."""
    created_at: str | None = None
    """Timestamp when the order was created. Format: ISO 8601."""
    created_time: str | None = None
    """Time the user placed the order (same as createdAt). Format: ISO 8601."""
    creation_options: OrderCreationOptions | None = None
    currency: CurrencySummary | None = None
    deduction: int | None = None
    """Total deduction amount applied to this order, in the smallest currency unit."""
    deduction_details: list[DeductionDetail] | None = None
    """Breakdown of deductions applied to this order."""
    discounted_price: int | None = None
    """Price after applying discounts, in the smallest currency unit."""
    expire_time: str | None = None
    """Timestamp after which this order expires if unpaid. Format: ISO 8601."""
    ext: dict[str, Any] | None = None
    """Extension data for this order."""
    final_price: int | None = None
    """Final amount charged for this order after all discounts and deductions, in the smallest currency unit."""
    free: bool | None = None
    """Whether the system fulfilled this order at no charge."""
    fulfilled_time: str | None = None
    """Timestamp when the order was fulfilled. Format: ISO 8601."""
    fulfillment_transaction_id: str | None = None
    fulfillment_version: int | None = None
    item_id: str | None = None
    """Unique identifier for the purchased store item."""
    item_snapshot: ItemSnapshot | None = None
    language: str | None = None
    """BCP 47 language tag for the locale of this order."""
    namespace: str | None = None
    """Game namespace."""
    order_bundle_item_infos: list[OrderBundleItemInfo] | None = None
    """Bundle item details included in this order."""
    order_no: str | None = None
    """Unique order number for this purchase."""
    payment_data: PaymentData | None = None
    payment_method: str | None = None
    """Payment method used for this order."""
    payment_method_fee: int | None = None
    """Fee charged by the payment method, in the smallest currency unit."""
    payment_order_no: str | None = None
    """Order number on the payment provider's system."""
    payment_provider: str | None = None
    """Payment provider used for this order."""
    payment_provider_fee: int | None = None
    """Fee charged by the payment provider, in the smallest currency unit."""
    payment_remain_seconds: int | None = None
    """Number of seconds remaining for the user to complete payment."""
    payment_station_url: str | None = None
    """URL of the payment station where the user completes payment."""
    price: int | None = None
    """Original item price before discounts, in the smallest currency unit."""
    quantity: int | None = None
    """Number of units purchased in this order."""
    refunded_time: str | None = None
    """Timestamp when the order was refunded. Format: ISO 8601."""
    region: str | None = None
    """Store region in which the user placed this order."""
    return_url: str | None = None
    """URL to redirect the user to after payment completes."""
    rvn: int | None = None
    """Record version number for optimistic concurrency control."""
    sales_tax: int | None = None
    """Sales tax amount for this order, in the smallest currency unit."""
    sandbox: bool | None = None
    """Whether the user placed this order in a sandbox (test) environment."""
    status: str | None = None
    """Current status of the order."""
    status_reason: str | None = None
    """Reason code explaining the current order status."""
    subtotal_price: int | None = None
    """Subtotal before tax, in the smallest currency unit."""
    tax: int | None = None
    """Total tax amount for this order, in the smallest currency unit."""
    total_price: int | None = None
    """Total price including tax, in the smallest currency unit."""
    total_tax: int | None = None
    """Total tax across all tax types, in the smallest currency unit."""
    updated_at: str | None = None
    """Timestamp when the order was last updated. Format: ISO 8601."""
    user_id: str | None = None
    """AccelByte user ID of the buyer."""
    vat: int | None = None
    """VAT amount for this order, in the smallest currency unit."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Order":
        return cls(
            chargeback_reversed_time=d.get("chargebackReversedTime"),
            chargeback_time=d.get("chargebackTime"),
            charged=d.get("charged"),
            charged_time=d.get("chargedTime"),
            count_item_id=d.get("countItemId"),
            count_namespace=d.get("countNamespace"),
            count_user_id=d.get("countUserId"),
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
            final_price=d.get("finalPrice"),
            free=d.get("free"),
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
            payment_data=PaymentData.from_dict(d["paymentData"])
            if d.get("paymentData")
            else None,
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
            return_url=d.get("returnUrl"),
            rvn=d.get("rvn"),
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
        if self.charged is not None:
            out["charged"] = self.charged
        if self.charged_time is not None:
            out["chargedTime"] = self.charged_time
        if self.count_item_id is not None:
            out["countItemId"] = self.count_item_id
        if self.count_namespace is not None:
            out["countNamespace"] = self.count_namespace
        if self.count_user_id is not None:
            out["countUserId"] = self.count_user_id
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
        if self.final_price is not None:
            out["finalPrice"] = self.final_price
        if self.free is not None:
            out["free"] = self.free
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
        if self.return_url is not None:
            out["returnUrl"] = self.return_url
        if self.rvn is not None:
            out["rvn"] = self.rvn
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
