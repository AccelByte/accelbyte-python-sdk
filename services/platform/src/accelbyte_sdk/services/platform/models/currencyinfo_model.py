# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CurrencyInfo:
    """Full details of a currency defined in the namespace, including type, decimals, and timestamps."""

    created_at: str
    """Timestamp when this currency was created. Format: ISO 8601."""
    currency_code: str
    """Currency code, accept alphabet uppercase and number, must start with alphabet uppercase"""
    currency_symbol: str
    """Currency symbol, max length is 8"""
    currency_type: str
    """Type of currency. Valid values: REAL, VIRTUAL."""
    decimals: int
    """Number of decimal places. Typically 2 for real currency and 0 for virtual."""
    localization_descriptions: dict[str, str] | None = None
    """Description, key is language, value is description max length is 255"""
    namespace: str
    """Game namespace"""
    updated_at: str
    """Timestamp when this currency was last updated. Format: ISO 8601."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CurrencyInfo":
        return cls(
            created_at=d.get("createdAt"),
            currency_code=d.get("currencyCode"),
            currency_symbol=d.get("currencySymbol"),
            currency_type=d.get("currencyType"),
            decimals=d.get("decimals"),
            localization_descriptions=d.get("localizationDescriptions"),
            namespace=d.get("namespace"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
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
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
