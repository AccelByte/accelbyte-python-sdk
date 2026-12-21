# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ThirdPartySubscriptionGroupInfo:
    """Details of a third-party subscription group."""

    sku: str | None = None
    """Subscription group sku, unique identification"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ThirdPartySubscriptionGroupInfo":
        return cls(
            sku=d.get("sku"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.sku is not None:
            out["sku"] = self.sku
        return out
