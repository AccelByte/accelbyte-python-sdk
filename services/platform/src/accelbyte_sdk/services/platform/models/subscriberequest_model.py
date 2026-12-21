# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class SubscribeRequest:
    """Request to create a subscription for an item."""

    currency_code: str
    """Currency code, should match currency code in item region data"""
    item_id: str
    """Unique identifier for the item to subscribe to."""
    language: str | None = None
    """Language value from language tag. Allowed format: en, en-US. Supported language tags follow RFC5646 and IETF standards."""
    region: str | None = None
    """Country value from ISO countries"""
    return_url: str | None = None
    """Custom return URL for real payments. Users are redirected to this URL after payment completes."""
    source: str | None = None
    """Subscription source"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "SubscribeRequest":
        return cls(
            currency_code=d.get("currencyCode"),
            item_id=d.get("itemId"),
            language=d.get("language"),
            region=d.get("region"),
            return_url=d.get("returnUrl"),
            source=d.get("source"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.language is not None:
            out["language"] = self.language
        if self.region is not None:
            out["region"] = self.region
        if self.return_url is not None:
            out["returnUrl"] = self.return_url
        if self.source is not None:
            out["source"] = self.source
        return out
