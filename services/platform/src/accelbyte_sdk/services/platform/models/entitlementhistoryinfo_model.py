# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class EntitlementHistoryInfo:
    """History record of an entitlement action, including the action type, usage count change, and operator."""

    action: str
    """The action of entitlement, like GRANT, REVOKE"""
    clazz: str | None = None
    """The clazz of entitlement"""
    created_at: str
    """History create time"""
    entitlement_id: str
    """Unique identifier for the entitlement."""
    item_id: str | None = None
    """The item id of entitlement"""
    namespace: str
    """The namespace of entitlement"""
    operator: str
    """User ID or client ID of the operator who performed the action."""
    origin: str | None = None
    """Platform that originally granted this entitlement."""
    reason: str | None = None
    """Reason for the entitlement action."""
    sku: str | None = None
    """The sku of entitlement"""
    updated_at: str
    """History update time"""
    use_count: int | None = None
    """The reminder use count of a consumable entitlement."""
    use_count_change: int | None = None
    """Changed use count."""
    user_id: str
    """The owner id of entitlement"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "EntitlementHistoryInfo":
        return cls(
            action=d.get("action"),
            clazz=d.get("clazz"),
            created_at=d.get("createdAt"),
            entitlement_id=d.get("entitlementId"),
            item_id=d.get("itemId"),
            namespace=d.get("namespace"),
            operator=d.get("operator"),
            origin=d.get("origin"),
            reason=d.get("reason"),
            sku=d.get("sku"),
            updated_at=d.get("updatedAt"),
            use_count=d.get("useCount"),
            use_count_change=d.get("useCountChange"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.action is not None:
            out["action"] = self.action
        if self.clazz is not None:
            out["clazz"] = self.clazz
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.entitlement_id is not None:
            out["entitlementId"] = self.entitlement_id
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.operator is not None:
            out["operator"] = self.operator
        if self.origin is not None:
            out["origin"] = self.origin
        if self.reason is not None:
            out["reason"] = self.reason
        if self.sku is not None:
            out["sku"] = self.sku
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.use_count is not None:
            out["useCount"] = self.use_count
        if self.use_count_change is not None:
            out["useCountChange"] = self.use_count_change
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
