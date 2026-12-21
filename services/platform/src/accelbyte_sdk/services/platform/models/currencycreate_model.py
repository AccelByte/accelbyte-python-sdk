# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CurrencyCreate:
    """A DTO for creating currency"""

    currency_code: str
    """Currency code, accept alphabet uppercase, number, underscore and dash, must starts with alphabet uppercase and end with alphabet uppercase or numeric"""
    currency_symbol: str | None = None
    """Currency symbol, max length is 8"""
    currency_type: str | None = None
    """Type of currency. Valid values: REAL, VIRTUAL."""
    decimals: int | None = None
    """Decimals, commonly set 2 if real currency or 0 if virtual currency"""
    localization_descriptions: dict[str, str] | None = None
    """Description, key is language, value is description max length is 255"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CurrencyCreate":
        return cls(
            currency_code=d.get("currencyCode"),
            currency_symbol=d.get("currencySymbol"),
            currency_type=d.get("currencyType"),
            decimals=d.get("decimals"),
            localization_descriptions=d.get("localizationDescriptions"),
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
        if self.localization_descriptions is not None:
            out["localizationDescriptions"] = self.localization_descriptions
        return out
