# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ExtensionFulfillmentSummary:
    """Summary of an extension item fulfillment, including the item, quantity, and grant details."""

    granted_at: str | None = None
    """Timestamp when the system granted the fulfillment. Format: ISO 8601 (RFC 3339)."""
    item_clazz: str | None = None
    """Customized item sub type"""
    item_ext: dict[str, Any] | None = None
    """Customized item properties"""
    item_id: str | None = None
    """Unique identifier for the fulfilled item."""
    item_type: str | None = None
    """Type of the fulfilled item. Valid values: APP, BUNDLE, CODE, COINS, EXTENSION, INGAMEITEM, LOOTBOX, MEDIA, OPTIONBOX, SEASON, SUBSCRIPTION."""
    metadata: dict[str, Any] | None = None
    """Customized external fulfillment results"""
    namespace: str | None = None
    """Game namespace"""
    quantity: int
    """Number of items fulfilled."""
    user_id: str | None = None
    """AccelByte user ID"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ExtensionFulfillmentSummary":
        return cls(
            granted_at=d.get("grantedAt"),
            item_clazz=d.get("itemClazz"),
            item_ext=d.get("itemExt"),
            item_id=d.get("itemId"),
            item_type=d.get("itemType"),
            metadata=d.get("metadata"),
            namespace=d.get("namespace"),
            quantity=d.get("quantity"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.granted_at is not None:
            out["grantedAt"] = self.granted_at
        if self.item_clazz is not None:
            out["itemClazz"] = self.item_clazz
        if self.item_ext is not None:
            out["itemExt"] = self.item_ext
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.item_type is not None:
            out["itemType"] = self.item_type
        if self.metadata is not None:
            out["metadata"] = self.metadata
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.quantity is not None:
            out["quantity"] = self.quantity
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
