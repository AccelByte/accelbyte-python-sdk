# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RevokeItemSummary:
    """Summary of a single item revocation outcome."""

    item_id: str | None = None
    """Unique identifier of the revoked item."""
    item_sku: str | None = None
    """SKU of the revoked item."""
    item_type: str | None = None
    """Type of the revoked item."""
    revoke_status: str | None = None
    """Status of this item revocation."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RevokeItemSummary":
        return cls(
            item_id=d.get("itemId"),
            item_sku=d.get("itemSku"),
            item_type=d.get("itemType"),
            revoke_status=d.get("revokeStatus"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.item_sku is not None:
            out["itemSku"] = self.item_sku
        if self.item_type is not None:
            out["itemType"] = self.item_type
        if self.revoke_status is not None:
            out["revokeStatus"] = self.revoke_status
        return out
