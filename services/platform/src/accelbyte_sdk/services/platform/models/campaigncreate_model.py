# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .discountconfig_model import DiscountConfig
from .redeemableitem_model import RedeemableItem


@dataclass(kw_only=True)
class CampaignCreate:
    """A DTO object for creating campaign API call."""

    description: str | None = None
    """The description of the campaign, max length is 1024 characters"""
    discount_config: DiscountConfig | None = None
    """Discount configuration to apply when users redeem codes in this campaign."""
    items: list[RedeemableItem] | None = None
    """Redeemable items"""
    max_redeem_count_per_campaign_per_user: int | None = None
    """Maximum times a single user can redeem codes across this campaign. Must be -1 or greater; -1 means unlimited. Defaults to 1."""
    max_redeem_count_per_code: int | None = None
    """Maximum times a user can redeem a single code. Must be -1 or greater; -1 means unlimited. Defaults to 1."""
    max_redeem_count_per_code_per_user: int | None = None
    """Maximum times a single user can redeem the same code. Must be -1 or greater; -1 means unlimited. Defaults to 1."""
    max_sale_count: int | None = None
    """Max sale count, -1 means UNLIMITED"""
    name: str
    """The name of the campaign, it should starts and ends with alphabets uppercase/lowercase or numeric Allowed separators ',.- and white-space, max length is 48"""
    redeem_end: str | None = None
    """Redeem end time in yyyy-MM-dd'T'HH:mm:ss.SSS'Z'"""
    redeem_start: str | None = None
    """Redeem start time in yyyy-MM-dd'T'HH:mm:ss.SSS'Z'"""
    redeem_type: str | None = None
    """Redeem Type. Allowed values: ITEM. ITEM for default"""
    status: str | None = None
    """The status of the campaign, default ACTIVE"""
    tags: list[str] | None = None
    """The tags of the campaign"""
    type_: str | None = None
    """Campaign type. Allowed values: REDEMPTION. REDEMPTION for default"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CampaignCreate":
        return cls(
            description=d.get("description"),
            discount_config=DiscountConfig.from_dict(d["discountConfig"])
            if d.get("discountConfig")
            else None,
            items=[RedeemableItem.from_dict(x) for x in d.get("items") or []],
            max_redeem_count_per_campaign_per_user=d.get(
                "maxRedeemCountPerCampaignPerUser"
            ),
            max_redeem_count_per_code=d.get("maxRedeemCountPerCode"),
            max_redeem_count_per_code_per_user=d.get("maxRedeemCountPerCodePerUser"),
            max_sale_count=d.get("maxSaleCount"),
            name=d.get("name"),
            redeem_end=d.get("redeemEnd"),
            redeem_start=d.get("redeemStart"),
            redeem_type=d.get("redeemType"),
            status=d.get("status"),
            tags=d.get("tags", []),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.description is not None:
            out["description"] = self.description
        if self.discount_config is not None:
            out["discountConfig"] = self.discount_config.to_dict()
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
        return out
