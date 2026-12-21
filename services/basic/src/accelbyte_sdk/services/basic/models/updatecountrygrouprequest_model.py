# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .countryobject_model import CountryObject


@dataclass(kw_only=True)
class UpdateCountryGroupRequest:
    """Request to update an existing country group's name or member countries."""

    countries: list[CountryObject] | None = None
    """Updated list of member countries. Omit or pass an empty array to leave unchanged."""
    country_group_name: str | None = None
    """New display name for the country group. Omit or pass a blank value to leave unchanged."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "UpdateCountryGroupRequest":
        return cls(
            countries=[CountryObject.from_dict(x) for x in d.get("countries") or []],
            country_group_name=d.get("countryGroupName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.countries is not None:
            out["countries"] = [x.to_dict() for x in self.countries]
        if self.country_group_name is not None:
            out["countryGroupName"] = self.country_group_name
        return out
