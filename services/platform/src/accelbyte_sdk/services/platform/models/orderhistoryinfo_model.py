# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class OrderHistoryInfo:
    """History record of an order status change or action."""

    action: str
    """The action of the order"""
    created_at: str
    """Timestamp when this history entry was recorded. Format: ISO 8601."""
    namespace: str
    """The namespace of this order"""
    operator: str
    """The operator to this order"""
    order_no: str
    """Order number this history entry belongs to."""
    reason: str | None = None
    """The reason of this operation"""
    updated_at: str
    """Timestamp when this history entry was last updated. Format: ISO 8601."""
    user_id: str
    """The owner of the order"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OrderHistoryInfo":
        return cls(
            action=d.get("action"),
            created_at=d.get("createdAt"),
            namespace=d.get("namespace"),
            operator=d.get("operator"),
            order_no=d.get("orderNo"),
            reason=d.get("reason"),
            updated_at=d.get("updatedAt"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.action is not None:
            out["action"] = self.action
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.operator is not None:
            out["operator"] = self.operator
        if self.order_no is not None:
            out["orderNo"] = self.order_no
        if self.reason is not None:
            out["reason"] = self.reason
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
