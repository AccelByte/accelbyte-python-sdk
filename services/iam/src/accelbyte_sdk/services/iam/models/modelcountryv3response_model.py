# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelCountryV3Response:
    """Country configuration with age restriction and registration status."""

    age_restriction: int
    """Required registration age for this country."""
    country_code: str
    """Country code. Format: ISO 3166-1 alpha-2."""
    country_name: str
    """Full display name of the country."""
    enable: bool
    """Whether registration is active for this country."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelCountryV3Response":
        return cls(
            age_restriction=d.get("ageRestriction"),
            country_code=d.get("countryCode"),
            country_name=d.get("countryName"),
            enable=d.get("enable"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.age_restriction is not None:
            out["ageRestriction"] = self.age_restriction
        if self.country_code is not None:
            out["countryCode"] = self.country_code
        if self.country_name is not None:
            out["countryName"] = self.country_name
        if self.enable is not None:
            out["enable"] = self.enable
        return out
