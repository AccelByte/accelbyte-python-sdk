# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .fulfillmentv2requestitem_model import FulfillmentV2RequestItem


@dataclass(kw_only=True)
class FulfillmentV2Request:
    """A DTO object for fulfillment v2 request API call."""

    items: list[FulfillmentV2RequestItem] | None = None
    """List of items to fulfill in this request."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "FulfillmentV2Request":
        return cls(
            items=[FulfillmentV2RequestItem.from_dict(x) for x in d.get("items") or []],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.items is not None:
            out["items"] = [x.to_dict() for x in self.items]
        return out
