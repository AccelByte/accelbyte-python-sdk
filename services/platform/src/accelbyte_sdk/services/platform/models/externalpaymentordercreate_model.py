# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ExternalPaymentOrderCreate:
    """Request to create a payment order for an external payment provider."""

    currency_code: str | None = None
    """Currency code, default is USD"""
    currency_namespace: str | None = None
    """Currency namespace, default is publisher namespace"""
    custom_parameters: dict[str, Any] | None = None
    """Additional custom parameters to pass to the payment provider."""
    description: str
    """Order desc, max length 2000"""
    ext_order_no: str
    """External order id"""
    ext_user_id: str | None = None
    """Optional, external user id, can be the character id"""
    item_type: str | None = None
    """Type of item being purchased. Valid values: APP, BUNDLE, CODE, COINS, EXTENSION, INGAMEITEM, LOOTBOX, MEDIA, OPTIONBOX, SEASON, SUBSCRIPTION."""
    language: str | None = None
    """Language tag for the order. Allowed formats: en, en-US."""
    metadata: dict[str, str] | None = None
    """Additional key-value metadata for the payment order."""
    notify_url: str | None = None
    """Custom callback URL that receives a notification when the payment completes."""
    omit_notification: bool | None = None
    """TEST PURPOSE, if set it will not send async notification to the API invoker, only can set true while this payment is sandbox"""
    platform: str | None = None
    """Platform identifier for the payment."""
    price: int
    """Price of order"""
    recurring_payment_order_no: str | None = None
    """Recurring payment order which has recurring token, will do recurring payment if present, otherwise start normal payment flow"""
    region: str | None = None
    """Country value from ISO countries"""
    return_url: str | None = None
    """Custom URL to redirect the user to after the payment completes."""
    sandbox: bool | None = None
    """TEST PURPOSE, sandbox(Active in real currency mode), default is false"""
    sku: str | None = None
    """Optional, unique identity for the item"""
    subscription_id: str | None = None
    """Subscription ID used to save the payment token for recurring billing."""
    target_namespace: str
    """The game namespace"""
    target_user_id: str
    """The user id in game namespace"""
    title: str
    """Order title"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ExternalPaymentOrderCreate":
        return cls(
            currency_code=d.get("currencyCode"),
            currency_namespace=d.get("currencyNamespace"),
            custom_parameters=d.get("customParameters"),
            description=d.get("description"),
            ext_order_no=d.get("extOrderNo"),
            ext_user_id=d.get("extUserId"),
            item_type=d.get("itemType"),
            language=d.get("language"),
            metadata=d.get("metadata"),
            notify_url=d.get("notifyUrl"),
            omit_notification=d.get("omitNotification"),
            platform=d.get("platform"),
            price=d.get("price"),
            recurring_payment_order_no=d.get("recurringPaymentOrderNo"),
            region=d.get("region"),
            return_url=d.get("returnUrl"),
            sandbox=d.get("sandbox"),
            sku=d.get("sku"),
            subscription_id=d.get("subscriptionId"),
            target_namespace=d.get("targetNamespace"),
            target_user_id=d.get("targetUserId"),
            title=d.get("title"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.currency_namespace is not None:
            out["currencyNamespace"] = self.currency_namespace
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
        if self.notify_url is not None:
            out["notifyUrl"] = self.notify_url
        if self.omit_notification is not None:
            out["omitNotification"] = self.omit_notification
        if self.platform is not None:
            out["platform"] = self.platform
        if self.price is not None:
            out["price"] = self.price
        if self.recurring_payment_order_no is not None:
            out["recurringPaymentOrderNo"] = self.recurring_payment_order_no
        if self.region is not None:
            out["region"] = self.region
        if self.return_url is not None:
            out["returnUrl"] = self.return_url
        if self.sandbox is not None:
            out["sandbox"] = self.sandbox
        if self.sku is not None:
            out["sku"] = self.sku
        if self.subscription_id is not None:
            out["subscriptionId"] = self.subscription_id
        if self.target_namespace is not None:
            out["targetNamespace"] = self.target_namespace
        if self.target_user_id is not None:
            out["targetUserId"] = self.target_user_id
        if self.title is not None:
            out["title"] = self.title
        return out
