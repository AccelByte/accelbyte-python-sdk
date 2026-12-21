# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .billingaccount_model import BillingAccount
from .currencysummary_model import CurrencySummary
from .entitlementsummary_model import EntitlementSummary
from .itemsnapshot_model import ItemSnapshot
from .recurring_model import Recurring


@dataclass(kw_only=True)
class SubscriptionInfo:
    """Full details of a user subscription, including billing cycle, status, and payment information."""

    billing_account: BillingAccount | None = None
    """Saved payment method used for recurring charges."""
    charge_status: str
    """Current charge status of the subscription. Valid values: CHARGED, CHARGE_FAILED, NEVER, RECURRING_CHARGING, SETUP."""
    charged_cycles: int | None = None
    """Already charged cycles"""
    created_at: str
    """Timestamp when the subscription was created. Format: ISO 8601."""
    currency: CurrencySummary | None = None
    """Currency code used for subscription billing."""
    current_cycle: int | None = None
    """Current billing cycle number."""
    current_period_end: str | None = None
    """End date of the current billing period. Format: ISO 8601."""
    current_period_start: str | None = None
    """Start date of the current billing period. Format: ISO 8601."""
    description: str | None = None
    """description"""
    end: str | None = None
    """End date time if exist, at current it's not used"""
    entitlements: list[EntitlementSummary] | None = None
    """Granted entitlement summary"""
    first_subscribe: bool | None = None
    """Is first subscribe, will enjoy trial if trial available if it's first time subscribe"""
    id_: str
    """Unique identifier for the subscription."""
    in_fixed_cycle_trial: bool
    """Whether in fixed cycle trial"""
    in_fixed_free_days: bool
    """Whether in fixed free days"""
    item_id: str
    """Unique identifier for the subscribed item."""
    item_snapshot: ItemSnapshot | None = None
    """Snapshot of the item details at the time of subscription."""
    language: str | None = None
    """Created language"""
    namespace: str
    """Game namespace."""
    next_billing_date: str | None = None
    """Date of the next scheduled billing charge. Format: ISO 8601."""
    paid: bool | None = None
    """Whether user paid from the subscription start"""
    payment_flow_required: bool
    """Whether need to go to payment station for payment"""
    payment_order_no: str | None = None
    """Order number of the most recent payment transaction."""
    payment_station_url: str | None = None
    """URL of the payment station for processing payments."""
    price: int | None = None
    """Normal price"""
    recurring: Recurring
    """Recurring billing configuration for the subscription."""
    region: str | None = None
    """Created region"""
    retry_attempted: int | None = None
    """Payment retry attempted"""
    return_url: str | None = None
    """Payment returnUrl for payment station"""
    sandbox: bool | None = None
    """Is sandbox mode"""
    sku: str | None = None
    """Item SKU associated with the subscription."""
    source: str | None = None
    """Source that initiated the subscription."""
    start: str | None = None
    """Start date time, it will record the first time subscribed"""
    status: str
    """Current status of the subscription. Valid values: ACTIVE, CANCELLED, EXPIRED, INIT."""
    subscribed_at: str | None = None
    """Subscribed date time"""
    subscribed_by: str | None = None
    """Subscribed by PLATFORM(system granted) or USER(subscribed by userself)"""
    title: str | None = None
    """Display title of the subscribed item."""
    trial_price: int | None = None
    """Price during the trial period."""
    trialed_cycles: int | None = None
    """Already trialed cycles if exist fixedCycleTrial"""
    unsubscribe_reason: str | None = None
    """Reason provided when the user unsubscribed."""
    unsubscribed_at: str | None = None
    """Unsubscribed date time"""
    updated_at: str
    """Timestamp when the subscription was last updated. Format: ISO 8601."""
    user_id: str
    """AccelByte user ID of the subscriber."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "SubscriptionInfo":
        return cls(
            billing_account=BillingAccount.from_dict(d["billingAccount"])
            if d.get("billingAccount")
            else None,
            charge_status=d.get("chargeStatus"),
            charged_cycles=d.get("chargedCycles"),
            created_at=d.get("createdAt"),
            currency=CurrencySummary.from_dict(d["currency"])
            if d.get("currency")
            else None,
            current_cycle=d.get("currentCycle"),
            current_period_end=d.get("currentPeriodEnd"),
            current_period_start=d.get("currentPeriodStart"),
            description=d.get("description"),
            end=d.get("end"),
            entitlements=[
                EntitlementSummary.from_dict(x) for x in d.get("entitlements") or []
            ],
            first_subscribe=d.get("firstSubscribe"),
            id_=d.get("id"),
            in_fixed_cycle_trial=d.get("inFixedCycleTrial"),
            in_fixed_free_days=d.get("inFixedFreeDays"),
            item_id=d.get("itemId"),
            item_snapshot=ItemSnapshot.from_dict(d["itemSnapshot"])
            if d.get("itemSnapshot")
            else None,
            language=d.get("language"),
            namespace=d.get("namespace"),
            next_billing_date=d.get("nextBillingDate"),
            paid=d.get("paid"),
            payment_flow_required=d.get("paymentFlowRequired"),
            payment_order_no=d.get("paymentOrderNo"),
            payment_station_url=d.get("paymentStationUrl"),
            price=d.get("price"),
            recurring=Recurring.from_dict(d["recurring"])
            if d.get("recurring")
            else None,
            region=d.get("region"),
            retry_attempted=d.get("retryAttempted"),
            return_url=d.get("returnUrl"),
            sandbox=d.get("sandbox"),
            sku=d.get("sku"),
            source=d.get("source"),
            start=d.get("start"),
            status=d.get("status"),
            subscribed_at=d.get("subscribedAt"),
            subscribed_by=d.get("subscribedBy"),
            title=d.get("title"),
            trial_price=d.get("trialPrice"),
            trialed_cycles=d.get("trialedCycles"),
            unsubscribe_reason=d.get("unsubscribeReason"),
            unsubscribed_at=d.get("unsubscribedAt"),
            updated_at=d.get("updatedAt"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.billing_account is not None:
            out["billingAccount"] = self.billing_account.to_dict()
        if self.charge_status is not None:
            out["chargeStatus"] = self.charge_status
        if self.charged_cycles is not None:
            out["chargedCycles"] = self.charged_cycles
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.currency is not None:
            out["currency"] = self.currency.to_dict()
        if self.current_cycle is not None:
            out["currentCycle"] = self.current_cycle
        if self.current_period_end is not None:
            out["currentPeriodEnd"] = self.current_period_end
        if self.current_period_start is not None:
            out["currentPeriodStart"] = self.current_period_start
        if self.description is not None:
            out["description"] = self.description
        if self.end is not None:
            out["end"] = self.end
        if self.entitlements is not None:
            out["entitlements"] = [x.to_dict() for x in self.entitlements]
        if self.first_subscribe is not None:
            out["firstSubscribe"] = self.first_subscribe
        if self.id_ is not None:
            out["id"] = self.id_
        if self.in_fixed_cycle_trial is not None:
            out["inFixedCycleTrial"] = self.in_fixed_cycle_trial
        if self.in_fixed_free_days is not None:
            out["inFixedFreeDays"] = self.in_fixed_free_days
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.item_snapshot is not None:
            out["itemSnapshot"] = self.item_snapshot.to_dict()
        if self.language is not None:
            out["language"] = self.language
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.next_billing_date is not None:
            out["nextBillingDate"] = self.next_billing_date
        if self.paid is not None:
            out["paid"] = self.paid
        if self.payment_flow_required is not None:
            out["paymentFlowRequired"] = self.payment_flow_required
        if self.payment_order_no is not None:
            out["paymentOrderNo"] = self.payment_order_no
        if self.payment_station_url is not None:
            out["paymentStationUrl"] = self.payment_station_url
        if self.price is not None:
            out["price"] = self.price
        if self.recurring is not None:
            out["recurring"] = self.recurring.to_dict()
        if self.region is not None:
            out["region"] = self.region
        if self.retry_attempted is not None:
            out["retryAttempted"] = self.retry_attempted
        if self.return_url is not None:
            out["returnUrl"] = self.return_url
        if self.sandbox is not None:
            out["sandbox"] = self.sandbox
        if self.sku is not None:
            out["sku"] = self.sku
        if self.source is not None:
            out["source"] = self.source
        if self.start is not None:
            out["start"] = self.start
        if self.status is not None:
            out["status"] = self.status
        if self.subscribed_at is not None:
            out["subscribedAt"] = self.subscribed_at
        if self.subscribed_by is not None:
            out["subscribedBy"] = self.subscribed_by
        if self.title is not None:
            out["title"] = self.title
        if self.trial_price is not None:
            out["trialPrice"] = self.trial_price
        if self.trialed_cycles is not None:
            out["trialedCycles"] = self.trialed_cycles
        if self.unsubscribe_reason is not None:
            out["unsubscribeReason"] = self.unsubscribe_reason
        if self.unsubscribed_at is not None:
            out["unsubscribedAt"] = self.unsubscribed_at
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
