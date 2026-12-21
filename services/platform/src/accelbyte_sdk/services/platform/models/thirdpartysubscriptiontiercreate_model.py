# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ThirdPartySubscriptionTierCreate:
    """Request to create a tier within a third-party subscription group."""

    group_sku: str | None = None
    """SKU of the subscription group this tier belongs to."""
    sku: str | None = None
    """Tier sku, allowed characters from a-zA-Z0-9_:- and start/end in alphanumeric, max length is 32"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ThirdPartySubscriptionTierCreate":
        return cls(
            group_sku=d.get("groupSku"),
            sku=d.get("sku"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.group_sku is not None:
            out["groupSku"] = self.group_sku
        if self.sku is not None:
            out["sku"] = self.sku
        return out
