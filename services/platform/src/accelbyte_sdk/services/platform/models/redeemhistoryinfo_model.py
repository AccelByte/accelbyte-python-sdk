# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RedeemHistoryInfo:
    """Historical record of a code redemption event."""

    campaign_id: str
    """Unique identifier of the campaign this code belongs to."""
    code: str
    """Redemption code used in this redemption event."""
    created_at: str
    """Timestamp when the redemption record was created. Format: ISO 8601 (RFC 3339)."""
    id_: str
    """Unique identifier for this redemption history record."""
    namespace: str
    """Game namespace."""
    order_no: str | None = None
    """Order number generated from this redemption."""
    redeemed_at: str | None = None
    """Timestamp of code redemption. Format: ISO 8601 (RFC 3339)."""
    updated_at: str
    """Timestamp when the record was last updated. Format: ISO 8601 (RFC 3339)."""
    user_id: str
    """Redeem user id"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RedeemHistoryInfo":
        return cls(
            campaign_id=d.get("campaignId"),
            code=d.get("code"),
            created_at=d.get("createdAt"),
            id_=d.get("id"),
            namespace=d.get("namespace"),
            order_no=d.get("orderNo"),
            redeemed_at=d.get("redeemedAt"),
            updated_at=d.get("updatedAt"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.campaign_id is not None:
            out["campaignId"] = self.campaign_id
        if self.code is not None:
            out["code"] = self.code
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.id_ is not None:
            out["id"] = self.id_
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.order_no is not None:
            out["orderNo"] = self.order_no
        if self.redeemed_at is not None:
            out["redeemedAt"] = self.redeemed_at
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
