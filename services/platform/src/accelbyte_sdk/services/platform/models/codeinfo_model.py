# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .campaignifc_model import CampaignIfc
from .discountconfig_model import DiscountConfig
from .redeemableitem_model import RedeemableItem


@dataclass(kw_only=True)
class CodeInfo:
    """Redemption code details including campaign association, usage limits, and redemption history."""

    acquire_order_no: str | None = None
    """Order No. that grant this code"""
    acquire_user_id: str | None = None
    """User Id who get this code"""
    batch_name: str | None = None
    """Name of the code batch this code belongs to."""
    batch_no: int
    """Sequential number of the batch that generated this code."""
    campaign: CampaignIfc | None = None
    """Summary information for the campaign this code belongs to."""
    campaign_id: str
    """Unique identifier of the campaign this code belongs to."""
    created_at: str
    """Timestamp when this code was created. Format: ISO 8601."""
    discount_config: DiscountConfig | None = None
    """Discount configuration applied when a user redeems this code."""
    id_: str
    """Code id"""
    items: list[RedeemableItem] | None = None
    """Redeem items"""
    max_redeem_count_per_campaign_per_user: int
    """Maximum times a single user can redeem codes across the campaign. -1 means unlimited."""
    max_redeem_count_per_code: int
    """Maximum times a user can redeem this code. -1 means unlimited."""
    max_redeem_count_per_code_per_user: int
    """Maximum times a single user can redeem this code. -1 means unlimited."""
    namespace: str
    """Game namespace"""
    redeem_end: str | None = None
    """Cutoff timestamp after which users can no longer redeem this code. Format: ISO 8601."""
    redeem_start: str | None = None
    """Timestamp when this code becomes available for redemption. Format: ISO 8601."""
    redeem_type: str
    """Type of reward the user receives when redeeming this code."""
    redeemed_count: int
    """Total number of times users have redeemed this code."""
    remainder: int
    """Number of remaining redemptions available for this code. -1 means unlimited."""
    status: str
    """Code status"""
    type_: str
    """Campaign type"""
    updated_at: str
    """Timestamp when this code record was last updated. Format: ISO 8601."""
    value: str
    """Code value"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CodeInfo":
        return cls(
            acquire_order_no=d.get("acquireOrderNo"),
            acquire_user_id=d.get("acquireUserId"),
            batch_name=d.get("batchName"),
            batch_no=d.get("batchNo"),
            campaign=CampaignIfc.from_dict(d["campaign"])
            if d.get("campaign")
            else None,
            campaign_id=d.get("campaignId"),
            created_at=d.get("createdAt"),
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
            namespace=d.get("namespace"),
            redeem_end=d.get("redeemEnd"),
            redeem_start=d.get("redeemStart"),
            redeem_type=d.get("redeemType"),
            redeemed_count=d.get("redeemedCount"),
            remainder=d.get("remainder"),
            status=d.get("status"),
            type_=d.get("type"),
            updated_at=d.get("updatedAt"),
            value=d.get("value"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.acquire_order_no is not None:
            out["acquireOrderNo"] = self.acquire_order_no
        if self.acquire_user_id is not None:
            out["acquireUserId"] = self.acquire_user_id
        if self.batch_name is not None:
            out["batchName"] = self.batch_name
        if self.batch_no is not None:
            out["batchNo"] = self.batch_no
        if self.campaign is not None:
            out["campaign"] = self.campaign.to_dict()
        if self.campaign_id is not None:
            out["campaignId"] = self.campaign_id
        if self.created_at is not None:
            out["createdAt"] = self.created_at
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
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.redeem_end is not None:
            out["redeemEnd"] = self.redeem_end
        if self.redeem_start is not None:
            out["redeemStart"] = self.redeem_start
        if self.redeem_type is not None:
            out["redeemType"] = self.redeem_type
        if self.redeemed_count is not None:
            out["redeemedCount"] = self.redeemed_count
        if self.remainder is not None:
            out["remainder"] = self.remainder
        if self.status is not None:
            out["status"] = self.status
        if self.type_ is not None:
            out["type"] = self.type_
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.value is not None:
            out["value"] = self.value
        return out
