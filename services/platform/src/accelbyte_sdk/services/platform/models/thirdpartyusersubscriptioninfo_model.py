# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ThirdPartyUserSubscriptionInfo:
    """Third-party subscription information for a user."""

    active: bool
    """User subscription whether active"""
    created_at: str | None = None
    """Created Time"""
    expired_at: str
    """Current Third Party Subscription expired date"""
    id_: str
    """Unique Id"""
    last_transaction_id: str | None = None
    """Last AGS Third Party Subscription id"""
    namespace: str
    """Third Party user subscription namespace"""
    platform: str
    """Third Party user subscription platform"""
    start_at: str | None = None
    """Current Third Party Subscription start at"""
    status: str
    """Current Third Party user Subscription status"""
    subscription_group_id: str | None = None
    """Current Third Party Subscription group id"""
    subscription_product_id: str
    """Current Third Party Subscription product id"""
    updated_at: str | None = None
    """Updated Time"""
    user_id: str
    """Third Party user subscription user"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ThirdPartyUserSubscriptionInfo":
        return cls(
            active=d.get("active"),
            created_at=d.get("createdAt"),
            expired_at=d.get("expiredAt"),
            id_=d.get("id"),
            last_transaction_id=d.get("lastTransactionId"),
            namespace=d.get("namespace"),
            platform=d.get("platform"),
            start_at=d.get("startAt"),
            status=d.get("status"),
            subscription_group_id=d.get("subscriptionGroupId"),
            subscription_product_id=d.get("subscriptionProductId"),
            updated_at=d.get("updatedAt"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.active is not None:
            out["active"] = self.active
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.expired_at is not None:
            out["expiredAt"] = self.expired_at
        if self.id_ is not None:
            out["id"] = self.id_
        if self.last_transaction_id is not None:
            out["lastTransactionId"] = self.last_transaction_id
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.platform is not None:
            out["platform"] = self.platform
        if self.start_at is not None:
            out["startAt"] = self.start_at
        if self.status is not None:
            out["status"] = self.status
        if self.subscription_group_id is not None:
            out["subscriptionGroupId"] = self.subscription_group_id
        if self.subscription_product_id is not None:
            out["subscriptionProductId"] = self.subscription_product_id
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
