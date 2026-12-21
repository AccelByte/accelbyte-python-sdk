# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .discountconfig_model import DiscountConfig
from .redeemableitem_model import RedeemableItem


@dataclass(kw_only=True)
class CampaignInfo:
    """Detailed campaign information including redemption limits, status, and timing."""

    booth_name: str
    """Booth name used for ticket generation when item type is CODE."""
    created_at: str
    """Timestamp when this campaign was created. Format: ISO 8601."""
    description: str | None = None
    """Campaign description"""
    discount_config: DiscountConfig | None = None
    """Discount configuration applied when users redeem campaign codes."""
    id_: str
    """Campaign id"""
    items: list[RedeemableItem] | None = None
    """Redeem items"""
    max_redeem_count_per_campaign_per_user: int
    """Maximum times a single user can redeem codes across this campaign. -1 means unlimited."""
    max_redeem_count_per_code: int
    """Maximum times a user can redeem a single code. -1 means unlimited."""
    max_redeem_count_per_code_per_user: int
    """Maximum times a single user can redeem the same code. -1 means unlimited."""
    max_sale_count: int
    """Maximum total code redemptions for this campaign. -1 means unlimited."""
    name: str
    """Campaign name"""
    namespace: str
    """Game namespace"""
    redeem_end: str | None = None
    """Cutoff timestamp after which users can no longer redeem codes. Format: ISO 8601."""
    redeem_start: str | None = None
    """Timestamp when code redemptions become available. Format: ISO 8601."""
    redeem_type: str
    """Type of reward the user receives when redeeming a code."""
    status: str
    """Campaign status"""
    tags: list[str] | None = None
    """Campaign tags"""
    type_: str
    """Campaign type"""
    updated_at: str
    """Update at"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CampaignInfo":
        return cls(
            booth_name=d.get("boothName"),
            created_at=d.get("createdAt"),
            description=d.get("description"),
            discount_config=DiscountConfig.from_dict(d["discountConfig"])
            if d.get("discountConfig")
            else None,
            id_=d.get("id"),
            items=[RedeemableItem.from_dict(x) for x in d.get("items") or []],
            max_redeem_count_per_campaign_per_user=d.get(
                "maxRedeemCountPerCampaignPerUser"
            ),
            max_redeem_count_per_code=d.get("maxRedeemCountPerCode"),
            max_redeem_count_per_code_per_user=d.get("maxRedeemCountPerCodePerUser"),
            max_sale_count=d.get("maxSaleCount"),
            name=d.get("name"),
            namespace=d.get("namespace"),
            redeem_end=d.get("redeemEnd"),
            redeem_start=d.get("redeemStart"),
            redeem_type=d.get("redeemType"),
            status=d.get("status"),
            tags=d.get("tags", []),
            type_=d.get("type"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.booth_name is not None:
            out["boothName"] = self.booth_name
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.description is not None:
            out["description"] = self.description
        if self.discount_config is not None:
            out["discountConfig"] = self.discount_config.to_dict()
        if self.id_ is not None:
            out["id"] = self.id_
        if self.items is not None:
            out["items"] = [x.to_dict() for x in self.items]
        if self.max_redeem_count_per_campaign_per_user is not None:
            out[
                "maxRedeemCountPerCampaignPerUser"
            ] = self.max_redeem_count_per_campaign_per_user
        if self.max_redeem_count_per_code is not None:
            out["maxRedeemCountPerCode"] = self.max_redeem_count_per_code
        if self.max_redeem_count_per_code_per_user is not None:
            out[
                "maxRedeemCountPerCodePerUser"
            ] = self.max_redeem_count_per_code_per_user
        if self.max_sale_count is not None:
            out["maxSaleCount"] = self.max_sale_count
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.redeem_end is not None:
            out["redeemEnd"] = self.redeem_end
        if self.redeem_start is not None:
            out["redeemStart"] = self.redeem_start
        if self.redeem_type is not None:
            out["redeemType"] = self.redeem_type
        if self.status is not None:
            out["status"] = self.status
        if self.tags is not None:
            out["tags"] = self.tags
        if self.type_ is not None:
            out["type"] = self.type_
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
