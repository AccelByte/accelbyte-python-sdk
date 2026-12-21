# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class SteamSyncRequest:
    """Request to sync Steam IAP entitlements for a user."""

    app_id: str
    """Steam app id"""
    currency_code: str | None = None
    """Product price currency"""
    language: str | None = None
    """Language value from language tag. Allowed format: en, en-US. Supported language tags follow RFC5646 and IETF standards."""
    price: float | None = None
    """Product price"""
    product_id: str | None = None
    """Steamdefid"""
    region: str | None = None
    """Country value from ISO countries"""
    steam_id: str
    """Steam ID of the user"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "SteamSyncRequest":
        return cls(
            app_id=d.get("appId"),
            currency_code=d.get("currencyCode"),
            language=d.get("language"),
            price=d.get("price"),
            product_id=d.get("productId"),
            region=d.get("region"),
            steam_id=d.get("steamId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_id is not None:
            out["appId"] = self.app_id
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.language is not None:
            out["language"] = self.language
        if self.price is not None:
            out["price"] = self.price
        if self.product_id is not None:
            out["productId"] = self.product_id
        if self.region is not None:
            out["region"] = self.region
        if self.steam_id is not None:
            out["steamId"] = self.steam_id
        return out
