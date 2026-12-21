# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class OauthmodelCountryLocationResponse:
    """Country and region location detected from the request."""

    city: str
    """City name detected from the request origin."""
    country_code: str
    """ISO 3166-1 alpha-2 country code detected from the request origin."""
    country_name: str
    """Full country name detected from the request origin."""
    state: str
    """State or province detected from the request origin."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OauthmodelCountryLocationResponse":
        return cls(
            city=d.get("city"),
            country_code=d.get("countryCode"),
            country_name=d.get("countryName"),
            state=d.get("state"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.city is not None:
            out["city"] = self.city
        if self.country_code is not None:
            out["countryCode"] = self.country_code
        if self.country_name is not None:
            out["countryName"] = self.country_name
        if self.state is not None:
            out["state"] = self.state
        return out
