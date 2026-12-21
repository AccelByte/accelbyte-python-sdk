# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class SaleConfig:
    """Sale price configuration for an item."""

    currency_code: str
    """Currency code, only allow to use current namespace virtual currency"""
    price: int
    """Sale price of the item."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "SaleConfig":
        return cls(
            currency_code=d.get("currencyCode"),
            price=d.get("price"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.price is not None:
            out["price"] = self.price
        return out
