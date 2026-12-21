# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ClientRequestParameter:
    """Client-side request parameters for an item purchase, including currency, language, and price."""

    currency_code: str | None = None
    """ISO 4217 currency code for the transaction."""
    language: str | None = None
    """Language code for this request."""
    price: float | None = None
    """Item price in the smallest currency unit."""
    region: str | None = None
    """Region for price and availability selection."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ClientRequestParameter":
        return cls(
            currency_code=d.get("currencyCode"),
            language=d.get("language"),
            price=d.get("price"),
            region=d.get("region"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.language is not None:
            out["language"] = self.language
        if self.price is not None:
            out["price"] = self.price
        if self.region is not None:
            out["region"] = self.region
        return out
