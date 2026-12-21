# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class SimpleEntitlement:
    """Simplified entitlement record with essential fields."""

    entitlement_id: str | None = None
    """Unique identifier for the entitlement."""
    granted_code: str | None = None
    """Campaign or grant code that created this entitlement."""
    item_id: str | None = None
    """Unique identifier of the item this entitlement grants."""
    item_namespace: str | None = None
    """Namespace where the item is defined."""
    name: str | None = None
    """Display name of the entitlement."""
    namespace: str | None = None
    """Game namespace."""
    origin: str | None = None
    """Platform origin that granted this entitlement."""
    sku: str | None = None
    """SKU of the item this entitlement grants."""
    use_count: int | None = None
    """Remaining use count for consumable entitlements."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "SimpleEntitlement":
        return cls(
            entitlement_id=d.get("entitlementId"),
            granted_code=d.get("grantedCode"),
            item_id=d.get("itemId"),
            item_namespace=d.get("itemNamespace"),
            name=d.get("name"),
            namespace=d.get("namespace"),
            origin=d.get("origin"),
            sku=d.get("sku"),
            use_count=d.get("useCount"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.entitlement_id is not None:
            out["entitlementId"] = self.entitlement_id
        if self.granted_code is not None:
            out["grantedCode"] = self.granted_code
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.item_namespace is not None:
            out["itemNamespace"] = self.item_namespace
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.origin is not None:
            out["origin"] = self.origin
        if self.sku is not None:
            out["sku"] = self.sku
        if self.use_count is not None:
            out["useCount"] = self.use_count
        return out
