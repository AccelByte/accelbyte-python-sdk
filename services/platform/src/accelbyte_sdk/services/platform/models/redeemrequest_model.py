# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RedeemRequest:
    """Request to redeem a campaign code."""

    code: str
    """The code for campaign"""
    order_no: str | None = None
    """Order number to associate with this redemption."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RedeemRequest":
        return cls(
            code=d.get("code"),
            order_no=d.get("orderNo"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.code is not None:
            out["code"] = self.code
        if self.order_no is not None:
            out["orderNo"] = self.order_no
        return out
