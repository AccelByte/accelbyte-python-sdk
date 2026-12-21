# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CurrencyConfig:
    """Currency configuration for a namespace, including the display symbol."""

    currency_symbol: str
    """Display symbol for the currency (e.g., $, €)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CurrencyConfig":
        return cls(
            currency_symbol=d.get("currencySymbol"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.currency_symbol is not None:
            out["currencySymbol"] = self.currency_symbol
        return out
