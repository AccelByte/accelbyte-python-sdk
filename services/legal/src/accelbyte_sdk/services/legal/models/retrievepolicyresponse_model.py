# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .policyversionobject_model import PolicyVersionObject


@dataclass(kw_only=True)
class RetrievePolicyResponse:
    """Policy details including country assignments, versions, and compliance settings."""

    countries: list[str] | None = None
    """List of country codes included in this policy."""
    country_code: str
    """ISO 3166-1 alpha-2 country code this policy applies to."""
    country_group_code: str | None = None
    """Code identifying the country group this policy belongs to."""
    country_group_name: str | None = None
    """Name of the country group, when the policy targets a country group."""
    country_type: str | None = None
    """Whether the policy applies to an individual country or a country group. Valid values: COUNTRY, COUNTRY_GROUP."""
    created_at: str | None = None
    """Creation timestamp for the policy. Format: ISO 8601 (RFC 3339)."""
    description: str | None = None
    id_: str
    """Unique identifier for the policy."""
    is_default_opted: bool
    """Whether the user opts in to this policy by default."""
    is_default_selection: bool
    """Whether this policy defaults to selected when many policies are available."""
    is_mandatory: bool
    """Whether acceptance of this policy is mandatory."""
    policy_name: str
    """The name used to identify this policy."""
    policy_versions: list[PolicyVersionObject] | None = None
    """List of policy versions associated with this policy."""
    readable_id: str | None = None
    """Human-readable unique identifier for the policy."""
    should_notify_on_update: bool
    """Whether users receive notifications on policy updates."""
    updated_at: str | None = None
    """Timestamp when the policy was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RetrievePolicyResponse":
        return cls(
            countries=d.get("countries", []),
            country_code=d.get("countryCode"),
            country_group_code=d.get("countryGroupCode"),
            country_group_name=d.get("countryGroupName"),
            country_type=d.get("countryType"),
            created_at=d.get("createdAt"),
            description=d.get("description"),
            id_=d.get("id"),
            is_default_opted=d.get("isDefaultOpted"),
            is_default_selection=d.get("isDefaultSelection"),
            is_mandatory=d.get("isMandatory"),
            policy_name=d.get("policyName"),
            policy_versions=[
                PolicyVersionObject.from_dict(x) for x in d.get("policyVersions") or []
            ],
            readable_id=d.get("readableId"),
            should_notify_on_update=d.get("shouldNotifyOnUpdate"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.countries is not None:
            out["countries"] = self.countries
        if self.country_code is not None:
            out["countryCode"] = self.country_code
        if self.country_group_code is not None:
            out["countryGroupCode"] = self.country_group_code
        if self.country_group_name is not None:
            out["countryGroupName"] = self.country_group_name
        if self.country_type is not None:
            out["countryType"] = self.country_type
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.description is not None:
            out["description"] = self.description
        if self.id_ is not None:
            out["id"] = self.id_
        if self.is_default_opted is not None:
            out["isDefaultOpted"] = self.is_default_opted
        if self.is_default_selection is not None:
            out["isDefaultSelection"] = self.is_default_selection
        if self.is_mandatory is not None:
            out["isMandatory"] = self.is_mandatory
        if self.policy_name is not None:
            out["policyName"] = self.policy_name
        if self.policy_versions is not None:
            out["policyVersions"] = [x.to_dict() for x in self.policy_versions]
        if self.readable_id is not None:
            out["readableId"] = self.readable_id
        if self.should_notify_on_update is not None:
            out["shouldNotifyOnUpdate"] = self.should_notify_on_update
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
