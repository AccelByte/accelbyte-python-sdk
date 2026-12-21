# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .countryobject_model import CountryObject


@dataclass(kw_only=True)
class RetrieveCountryGroupResponse:
    """Country group details returned from a retrieval operation."""

    countries: list[CountryObject] | None = None
    """List of countries in the group."""
    country_group_code: str | None = None
    """Unique code identifying the country group."""
    country_group_name: str | None = None
    """Display name of the country group."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RetrieveCountryGroupResponse":
        return cls(
            countries=[CountryObject.from_dict(x) for x in d.get("countries") or []],
            country_group_code=d.get("countryGroupCode"),
            country_group_name=d.get("countryGroupName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.countries is not None:
            out["countries"] = [x.to_dict() for x in self.countries]
        if self.country_group_code is not None:
            out["countryGroupCode"] = self.country_group_code
        if self.country_group_name is not None:
            out["countryGroupName"] = self.country_group_name
        return out
