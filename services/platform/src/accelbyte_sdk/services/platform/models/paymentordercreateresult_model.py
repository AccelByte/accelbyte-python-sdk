# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PaymentOrderCreateResult:
    """Result of creating a payment order, including the order number and payment URL."""

    created_time: str
    """The time of the order created"""
    namespace: str
    """Payment order namespace"""
    payment_order_no: str
    """Unique identifier for the payment order."""
    payment_station_url: str | None = None
    """URL for the payment station where the user completes the payment."""
    status: str
    """Payment order status"""
    target_namespace: str | None = None
    """Game namespace"""
    target_user_id: str | None = None
    """User id in game namespace"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PaymentOrderCreateResult":
        return cls(
            created_time=d.get("createdTime"),
            namespace=d.get("namespace"),
            payment_order_no=d.get("paymentOrderNo"),
            payment_station_url=d.get("paymentStationUrl"),
            status=d.get("status"),
            target_namespace=d.get("targetNamespace"),
            target_user_id=d.get("targetUserId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_time is not None:
            out["createdTime"] = self.created_time
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.payment_order_no is not None:
            out["paymentOrderNo"] = self.payment_order_no
        if self.payment_station_url is not None:
            out["paymentStationUrl"] = self.payment_station_url
        if self.status is not None:
            out["status"] = self.status
        if self.target_namespace is not None:
            out["targetNamespace"] = self.target_namespace
        if self.target_user_id is not None:
            out["targetUserId"] = self.target_user_id
        return out
