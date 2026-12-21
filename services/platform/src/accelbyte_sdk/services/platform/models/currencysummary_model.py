# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CurrencySummary:
    """Summary of a currency, including code, symbol, type, decimals, and namespace."""

    currency_code: str
    """Currency code, accept alphabet uppercase and number, must start with alphabet uppercase"""
    currency_symbol: str
    """Currency symbol, max length is 8"""
    currency_type: str
    """Type of currency. Valid values: REAL, VIRTUAL."""
    decimals: int
    """Number of decimal places for this currency."""
    namespace: str
    """Game namespace"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CurrencySummary":
        return cls(
            currency_code=d.get("currencyCode"),
            currency_symbol=d.get("currencySymbol"),
            currency_type=d.get("currencyType"),
            decimals=d.get("decimals"),
            namespace=d.get("namespace"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.currency_symbol is not None:
            out["currencySymbol"] = self.currency_symbol
        if self.currency_type is not None:
            out["currencyType"] = self.currency_type
        if self.decimals is not None:
            out["decimals"] = self.decimals
        if self.namespace is not None:
            out["namespace"] = self.namespace
        return out
