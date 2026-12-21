# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .creditsummary_model import CreditSummary
from .entitlementsummary_model import EntitlementSummary
from .extensionfulfillmentsummary_model import ExtensionFulfillmentSummary
from .fulfillmentitem_model import FulfillmentItem
from .fulfillmenterror_model import FulfillmentError
from .subscriptionsummary_model import SubscriptionSummary
from .userseasonsummary_model import UserSeasonSummary


@dataclass(kw_only=True)
class FulfillmentHistoryInfo:
    """Historical record of a fulfillment operation, including items granted and current status."""

    code: str | None = None
    """Redeemed code"""
    created_at: str
    """Timestamp when the fulfillment was created. Format: ISO 8601 (RFC 3339)."""
    credit_summaries: list[CreditSummary] | None = None
    """Credit granted"""
    entitlement_origin: str | None = None
    """Platform origin for the granted entitlements. Valid values: Epic, GooglePlay, IOS, Nintendo, Oculus, Other, Playstation, Steam, System, Twitch, Xbox."""
    entitlement_summaries: list[EntitlementSummary] | None = None
    """Entitlement granted"""
    extension_fulfillment_summaries: list[ExtensionFulfillmentSummary] | None = None
    """Extension fulfillment granted"""
    fulfill_items: list[FulfillmentItem] | None = None
    """Items should do fulfillment"""
    fulfillment_error: FulfillmentError | None = None
    """Error details from a failed fulfillment, if applicable."""
    granted_item_ids: list[str] | None = None
    """Item ids already granted"""
    id_: str
    """Unique identifier for the fulfillment history record."""
    namespace: str
    """Game namespace"""
    order_no: str | None = None
    """Order number associated with this fulfillment."""
    status: str
    """Fulfillment status"""
    subscription_summaries: list[SubscriptionSummary] | None = None
    """subscriptions granted"""
    updated_at: str
    """Timestamp when the fulfillment was last updated. Format: ISO 8601 (RFC 3339)."""
    user_id: str
    """AccelByte user ID"""
    user_season_summaries: list[UserSeasonSummary] | None = None
    """user seasons granted"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "FulfillmentHistoryInfo":
        return cls(
            code=d.get("code"),
            created_at=d.get("createdAt"),
            credit_summaries=[
                CreditSummary.from_dict(x) for x in d.get("creditSummaries") or []
            ],
            entitlement_origin=d.get("entitlementOrigin"),
            entitlement_summaries=[
                EntitlementSummary.from_dict(x)
                for x in d.get("entitlementSummaries") or []
            ],
            extension_fulfillment_summaries=[
                ExtensionFulfillmentSummary.from_dict(x)
                for x in d.get("extensionFulfillmentSummaries") or []
            ],
            fulfill_items=[
                FulfillmentItem.from_dict(x) for x in d.get("fulfillItems") or []
            ],
            fulfillment_error=FulfillmentError.from_dict(d["fulfillmentError"])
            if d.get("fulfillmentError")
            else None,
            granted_item_ids=d.get("grantedItemIds", []),
            id_=d.get("id"),
            namespace=d.get("namespace"),
            order_no=d.get("orderNo"),
            status=d.get("status"),
            subscription_summaries=[
                SubscriptionSummary.from_dict(x)
                for x in d.get("subscriptionSummaries") or []
            ],
            updated_at=d.get("updatedAt"),
            user_id=d.get("userId"),
            user_season_summaries=[
                UserSeasonSummary.from_dict(x)
                for x in d.get("userSeasonSummaries") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.code is not None:
            out["code"] = self.code
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.credit_summaries is not None:
            out["creditSummaries"] = [x.to_dict() for x in self.credit_summaries]
        if self.entitlement_origin is not None:
            out["entitlementOrigin"] = self.entitlement_origin
        if self.entitlement_summaries is not None:
            out["entitlementSummaries"] = [
                x.to_dict() for x in self.entitlement_summaries
            ]
        if self.extension_fulfillment_summaries is not None:
            out["extensionFulfillmentSummaries"] = [
                x.to_dict() for x in self.extension_fulfillment_summaries
            ]
        if self.fulfill_items is not None:
            out["fulfillItems"] = [x.to_dict() for x in self.fulfill_items]
        if self.fulfillment_error is not None:
            out["fulfillmentError"] = self.fulfillment_error.to_dict()
        if self.granted_item_ids is not None:
            out["grantedItemIds"] = self.granted_item_ids
        if self.id_ is not None:
            out["id"] = self.id_
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.order_no is not None:
            out["orderNo"] = self.order_no
        if self.status is not None:
            out["status"] = self.status
        if self.subscription_summaries is not None:
            out["subscriptionSummaries"] = [
                x.to_dict() for x in self.subscription_summaries
            ]
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        if self.user_season_summaries is not None:
            out["userSeasonSummaries"] = [
                x.to_dict() for x in self.user_season_summaries
            ]
        return out
