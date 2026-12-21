# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .discountconfig_model import DiscountConfig


@dataclass(kw_only=True)
class DiscountCodeInfo:
    """Information about a discount code, including its campaign and configured discount."""

    campaign_id: str | None = None
    """Unique identifier for the campaign this discount code belongs to."""
    campaign_name: str | None = None
    """Name of the campaign this discount code belongs to."""
    code: str | None = None
    """Discount code string value."""
    deduction: int | None = None
    """Actual deduction"""
    discount_config: DiscountConfig | None = None
    """Discount configuration applied when a user redeems this code."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DiscountCodeInfo":
        return cls(
            campaign_id=d.get("campaignId"),
            campaign_name=d.get("campaignName"),
            code=d.get("code"),
            deduction=d.get("deduction"),
            discount_config=DiscountConfig.from_dict(d["discountConfig"])
            if d.get("discountConfig")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.campaign_id is not None:
            out["campaignId"] = self.campaign_id
        if self.campaign_name is not None:
            out["campaignName"] = self.campaign_name
        if self.code is not None:
            out["code"] = self.code
        if self.deduction is not None:
            out["deduction"] = self.deduction
        if self.discount_config is not None:
            out["discountConfig"] = self.discount_config.to_dict()
        return out
