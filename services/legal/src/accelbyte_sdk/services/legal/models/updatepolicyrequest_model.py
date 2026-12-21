# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class UpdatePolicyRequest:
    """Fields to update on a country-specific policy, including name, compliance settings, and country assignments."""

    countries: list[str] | None = None
    """List of country codes this policy applies to."""
    country_group_name: str | None = None
    """Updated name of the country group for this policy."""
    description: str | None = None
    is_default_opted: bool
    """Whether the user opts in to this policy by default."""
    is_mandatory: bool
    """Whether acceptance of this policy is mandatory."""
    policy_name: str
    """Updated name of the policy."""
    readable_id: str | None = None
    """Updated human-readable unique identifier for the policy."""
    should_notify_on_update: bool
    """Whether users receive notifications on policy updates."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "UpdatePolicyRequest":
        return cls(
            countries=d.get("countries", []),
            country_group_name=d.get("countryGroupName"),
            description=d.get("description"),
            is_default_opted=d.get("isDefaultOpted"),
            is_mandatory=d.get("isMandatory"),
            policy_name=d.get("policyName"),
            readable_id=d.get("readableId"),
            should_notify_on_update=d.get("shouldNotifyOnUpdate"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.countries is not None:
            out["countries"] = self.countries
        if self.country_group_name is not None:
            out["countryGroupName"] = self.country_group_name
        if self.description is not None:
            out["description"] = self.description
        if self.is_default_opted is not None:
            out["isDefaultOpted"] = self.is_default_opted
        if self.is_mandatory is not None:
            out["isMandatory"] = self.is_mandatory
        if self.policy_name is not None:
            out["policyName"] = self.policy_name
        if self.readable_id is not None:
            out["readableId"] = self.readable_id
        if self.should_notify_on_update is not None:
            out["shouldNotifyOnUpdate"] = self.should_notify_on_update
        return out
