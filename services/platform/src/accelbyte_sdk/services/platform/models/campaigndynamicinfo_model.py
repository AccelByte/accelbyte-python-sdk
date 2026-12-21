# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CampaignDynamicInfo:
    """Real-time statistics for a campaign, including remaining codes and sale progress."""

    available_sale_count: int
    """The available sale count, -1 means UNLIMITED"""
    last_batch_no: int
    """The batch number marks the manually code generation"""
    quantity: int
    """The total quantity of this campaign has"""
    remainder: int
    """Number of codes in this campaign that users have not yet redeemed."""
    sale_count: int
    """Total number of codes redeemed so far in this campaign."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CampaignDynamicInfo":
        return cls(
            available_sale_count=d.get("availableSaleCount"),
            last_batch_no=d.get("lastBatchNo"),
            quantity=d.get("quantity"),
            remainder=d.get("remainder"),
            sale_count=d.get("saleCount"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.available_sale_count is not None:
            out["availableSaleCount"] = self.available_sale_count
        if self.last_batch_no is not None:
            out["lastBatchNo"] = self.last_batch_no
        if self.quantity is not None:
            out["quantity"] = self.quantity
        if self.remainder is not None:
            out["remainder"] = self.remainder
        if self.sale_count is not None:
            out["saleCount"] = self.sale_count
        return out
