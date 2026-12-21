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
from .fulfillmentstateinfo_model import FulfillmentStateInfo
from .subscriptionsummary_model import SubscriptionSummary
from .userseasonsummary_model import UserSeasonSummary


@dataclass(kw_only=True)
class FulfillmentV2Result:
    """Result of a v2 fulfillment operation, including state, items, and granted entitlements."""

    credit_summaries: list[CreditSummary] | None = None
    """Credit granted"""
    entitlement_summaries: list[EntitlementSummary] | None = None
    """Entitlement granted"""
    extension_fulfillment_summaries: list[ExtensionFulfillmentSummary] | None = None
    """extension fulfillment granted"""
    id_: str | None = None
    """Fulfillment id"""
    items: list[FulfillmentItem]
    """Item"""
    namespace: str
    """Game namespace"""
    state: str
    """Current state of the fulfillment. Valid values: FULFILLED, FULFILL_FAILED, REVOKED, REVOKE_FAILED."""
    state_info: FulfillmentStateInfo
    """Additional information about the current fulfillment state."""
    state_reason: str | None = None
    """reason"""
    subscription_summaries: list[SubscriptionSummary] | None = None
    """Affected subscriptions"""
    transaction_id: str
    """Unique identifier for the transaction."""
    user_id: str
    """AccelByte user ID"""
    user_season_summaries: list[UserSeasonSummary] | None = None
    """affected user seasons"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "FulfillmentV2Result":
        return cls(
            credit_summaries=[
                CreditSummary.from_dict(x) for x in d.get("creditSummaries") or []
            ],
            entitlement_summaries=[
                EntitlementSummary.from_dict(x)
                for x in d.get("entitlementSummaries") or []
            ],
            extension_fulfillment_summaries=[
                ExtensionFulfillmentSummary.from_dict(x)
                for x in d.get("extensionFulfillmentSummaries") or []
            ],
            id_=d.get("id"),
            items=[FulfillmentItem.from_dict(x) for x in d.get("items") or []],
            namespace=d.get("namespace"),
            state=d.get("state"),
            state_info=FulfillmentStateInfo.from_dict(d["stateInfo"])
            if d.get("stateInfo")
            else None,
            state_reason=d.get("stateReason"),
            subscription_summaries=[
                SubscriptionSummary.from_dict(x)
                for x in d.get("subscriptionSummaries") or []
            ],
            transaction_id=d.get("transactionId"),
            user_id=d.get("userId"),
            user_season_summaries=[
                UserSeasonSummary.from_dict(x)
                for x in d.get("userSeasonSummaries") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.credit_summaries is not None:
            out["creditSummaries"] = [x.to_dict() for x in self.credit_summaries]
        if self.entitlement_summaries is not None:
            out["entitlementSummaries"] = [
                x.to_dict() for x in self.entitlement_summaries
            ]
        if self.extension_fulfillment_summaries is not None:
            out["extensionFulfillmentSummaries"] = [
                x.to_dict() for x in self.extension_fulfillment_summaries
            ]
        if self.id_ is not None:
            out["id"] = self.id_
        if self.items is not None:
            out["items"] = [x.to_dict() for x in self.items]
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.state is not None:
            out["state"] = self.state
        if self.state_info is not None:
            out["stateInfo"] = self.state_info.to_dict()
        if self.state_reason is not None:
            out["stateReason"] = self.state_reason
        if self.subscription_summaries is not None:
            out["subscriptionSummaries"] = [
                x.to_dict() for x in self.subscription_summaries
            ]
        if self.transaction_id is not None:
            out["transactionId"] = self.transaction_id
        if self.user_id is not None:
            out["userId"] = self.user_id
        if self.user_season_summaries is not None:
            out["userSeasonSummaries"] = [
                x.to_dict() for x in self.user_season_summaries
            ]
        return out
