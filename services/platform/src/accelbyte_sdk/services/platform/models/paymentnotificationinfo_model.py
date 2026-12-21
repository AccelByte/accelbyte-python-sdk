# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PaymentNotificationInfo:
    """Notification record for a payment event from an external payment provider."""

    created_at: str
    """Timestamp when the notification was created. Format: ISO 8601 (RFC 3339)."""
    external_id: str | None = None
    """Unique identifier assigned by the external payment provider."""
    id_: str
    """Unique identifier for this notification record."""
    namespace: str
    """Game namespace."""
    notification: dict[str, Any]
    """Raw notification data received from the payment provider."""
    notification_source: str
    """Payment provider"""
    notification_type: str
    """Type of payment event reported in this notification."""
    payment_order_no: str
    """Payment order number this notification is associated with."""
    status: str
    """Processing status of this notification."""
    status_reason: str | None = None
    """Reason for the current notification processing status."""
    updated_at: str
    """Timestamp when the notification was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PaymentNotificationInfo":
        return cls(
            created_at=d.get("createdAt"),
            external_id=d.get("externalId"),
            id_=d.get("id"),
            namespace=d.get("namespace"),
            notification=d.get("notification"),
            notification_source=d.get("notificationSource"),
            notification_type=d.get("notificationType"),
            payment_order_no=d.get("paymentOrderNo"),
            status=d.get("status"),
            status_reason=d.get("statusReason"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.external_id is not None:
            out["externalId"] = self.external_id
        if self.id_ is not None:
            out["id"] = self.id_
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.notification is not None:
            out["notification"] = self.notification
        if self.notification_source is not None:
            out["notificationSource"] = self.notification_source
        if self.notification_type is not None:
            out["notificationType"] = self.notification_type
        if self.payment_order_no is not None:
            out["paymentOrderNo"] = self.payment_order_no
        if self.status is not None:
            out["status"] = self.status
        if self.status_reason is not None:
            out["statusReason"] = self.status_reason
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
