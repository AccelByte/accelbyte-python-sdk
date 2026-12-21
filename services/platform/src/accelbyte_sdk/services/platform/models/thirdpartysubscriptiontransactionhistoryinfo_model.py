# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ThirdPartySubscriptionTransactionHistoryInfo:
    """Historical transaction record for a third-party subscription."""

    created_at: str | None = None
    """Created time"""
    expired_at: str | None = None
    """Subscription current expired time"""
    id_: str
    """Unique Id"""
    last_transaction_id: str | None = None
    """The userId of the third party subscription"""
    namespace: str
    """The namespace of the third party subscription"""
    operator: str | None = None
    """User or system that triggered the transaction."""
    reason: str | None = None
    """Reason for the transaction, such as renewal or cancellation."""
    status: str
    """Status of the transaction."""
    subscription_product_id: str | None = None
    """Unique identifier for the subscription product."""
    third_party_subscription_id: str
    """Unique identifier for the third-party subscription."""
    updated_at: str | None = None
    """Updated time"""
    user_id: str
    """The userId of the third party subscription"""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ThirdPartySubscriptionTransactionHistoryInfo":
        return cls(
            created_at=d.get("createdAt"),
            expired_at=d.get("expiredAt"),
            id_=d.get("id"),
            last_transaction_id=d.get("lastTransactionId"),
            namespace=d.get("namespace"),
            operator=d.get("operator"),
            reason=d.get("reason"),
            status=d.get("status"),
            subscription_product_id=d.get("subscriptionProductId"),
            third_party_subscription_id=d.get("thirdPartySubscriptionId"),
            updated_at=d.get("updatedAt"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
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
        if self.operator is not None:
            out["operator"] = self.operator
        if self.reason is not None:
            out["reason"] = self.reason
        if self.status is not None:
            out["status"] = self.status
        if self.subscription_product_id is not None:
            out["subscriptionProductId"] = self.subscription_product_id
        if self.third_party_subscription_id is not None:
            out["thirdPartySubscriptionId"] = self.third_party_subscription_id
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
