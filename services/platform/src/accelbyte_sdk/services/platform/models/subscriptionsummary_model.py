# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class SubscriptionSummary:
    """Summary of a user subscription, including billing period, item, and status."""

    current_period_end: str | None = None
    """End date of the current billing period. Format: ISO 8601."""
    current_period_start: str | None = None
    """Start date of the current billing period. Format: ISO 8601."""
    id_: str
    """Subscription id"""
    item_id: str
    """Unique identifier for the subscribed item."""
    namespace: str
    """Game namespace."""
    sku: str | None = None
    """Item SKU associated with the subscription."""
    status: str
    """Current status of the subscription. Valid values: ACTIVE, CANCELLED, EXPIRED, INIT."""
    subscribed_by: str | None = None
    """Subscribed by PLATFORM(system granted) or USER(subscribed by userself)"""
    user_id: str
    """AccelByte user ID of the subscriber."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "SubscriptionSummary":
        return cls(
            current_period_end=d.get("currentPeriodEnd"),
            current_period_start=d.get("currentPeriodStart"),
            id_=d.get("id"),
            item_id=d.get("itemId"),
            namespace=d.get("namespace"),
            sku=d.get("sku"),
            status=d.get("status"),
            subscribed_by=d.get("subscribedBy"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.current_period_end is not None:
            out["currentPeriodEnd"] = self.current_period_end
        if self.current_period_start is not None:
            out["currentPeriodStart"] = self.current_period_start
        if self.id_ is not None:
            out["id"] = self.id_
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.sku is not None:
            out["sku"] = self.sku
        if self.status is not None:
            out["status"] = self.status
        if self.subscribed_by is not None:
            out["subscribedBy"] = self.subscribed_by
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
