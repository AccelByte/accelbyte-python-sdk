# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .creditsummary_model import CreditSummary
from .entitlementsummary_model import EntitlementSummary
from .subscriptionsummary_model import SubscriptionSummary


@dataclass(kw_only=True)
class FulfillmentResult:
    """Summary result of a fulfillment operation, including granted entitlements, credits, and subscriptions."""

    credit_summaries: list[CreditSummary] | None = None
    """Credit granted"""
    entitlement_summaries: list[EntitlementSummary] | None = None
    """Entitlement granted"""
    id_: str | None = None
    """Fulfillment history id, only fulfill rewards will return this filed currently."""
    namespace: str
    """Game namespace"""
    subscription_summaries: list[SubscriptionSummary] | None = None
    """Affected subscriptions"""
    user_id: str
    """AccelByte user ID"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "FulfillmentResult":
        return cls(
            credit_summaries=[
                CreditSummary.from_dict(x) for x in d.get("creditSummaries") or []
            ],
            entitlement_summaries=[
                EntitlementSummary.from_dict(x)
                for x in d.get("entitlementSummaries") or []
            ],
            id_=d.get("id"),
            namespace=d.get("namespace"),
            subscription_summaries=[
                SubscriptionSummary.from_dict(x)
                for x in d.get("subscriptionSummaries") or []
            ],
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.credit_summaries is not None:
            out["creditSummaries"] = [x.to_dict() for x in self.credit_summaries]
        if self.entitlement_summaries is not None:
            out["entitlementSummaries"] = [
                x.to_dict() for x in self.entitlement_summaries
            ]
        if self.id_ is not None:
            out["id"] = self.id_
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.subscription_summaries is not None:
            out["subscriptionSummaries"] = [
                x.to_dict() for x in self.subscription_summaries
            ]
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
