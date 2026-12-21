# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .fulfillmentv2requestitem_model import FulfillmentV2RequestItem


@dataclass(kw_only=True)
class FulfillmentV3Request:
    """A DTO object for fulfillment v3 request API call."""

    items: list[FulfillmentV2RequestItem] | None = None
    """items"""
    transaction_id: str | None = None
    """transactionId"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "FulfillmentV3Request":
        return cls(
            items=[FulfillmentV2RequestItem.from_dict(x) for x in d.get("items") or []],
            transaction_id=d.get("transactionId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.items is not None:
            out["items"] = [x.to_dict() for x in self.items]
        if self.transaction_id is not None:
            out["transactionId"] = self.transaction_id
        return out
