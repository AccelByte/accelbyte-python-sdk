# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CreatePolicyRequest:
    """Request body for creating a country-specific policy under a base policy."""

    countries: list[str] | None = None
    """List of country codes included in this policy."""
    country_code: str | None = None
    """ISO 3166-1 alpha-2 country code this policy applies to."""
    country_group_name: str | None = None
    """Name of the country group, applicable when country type is COUNTRY_GROUP."""
    country_type: str | None = None
    """Country type, only accept COUNTRY or COUNTRY_GROUP"""
    description: str | None = None
    """Human-readable description of the policy."""
    is_default_selection: bool | None = None
    """Whether this policy defaults to selected when no country-specific policy matches."""
    is_mandatory: bool | None = None
    """Whether acceptance of this policy is mandatory for users."""
    policy_name: str | None = None
    """The name used to identify this policy."""
    should_notify_on_update: bool | None = None
    """Whether users receive notifications on policy updates."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CreatePolicyRequest":
        return cls(
            countries=d.get("countries", []),
            country_code=d.get("countryCode"),
            country_group_name=d.get("countryGroupName"),
            country_type=d.get("countryType"),
            description=d.get("description"),
            is_default_selection=d.get("isDefaultSelection"),
            is_mandatory=d.get("isMandatory"),
            policy_name=d.get("policyName"),
            should_notify_on_update=d.get("shouldNotifyOnUpdate"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.countries is not None:
            out["countries"] = self.countries
        if self.country_code is not None:
            out["countryCode"] = self.country_code
        if self.country_group_name is not None:
            out["countryGroupName"] = self.country_group_name
        if self.country_type is not None:
            out["countryType"] = self.country_type
        if self.description is not None:
            out["description"] = self.description
        if self.is_default_selection is not None:
            out["isDefaultSelection"] = self.is_default_selection
        if self.is_mandatory is not None:
            out["isMandatory"] = self.is_mandatory
        if self.policy_name is not None:
            out["policyName"] = self.policy_name
        if self.should_notify_on_update is not None:
            out["shouldNotifyOnUpdate"] = self.should_notify_on_update
        return out
