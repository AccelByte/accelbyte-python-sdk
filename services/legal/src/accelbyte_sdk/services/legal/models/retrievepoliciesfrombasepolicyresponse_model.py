# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .policyversionobject_model import PolicyVersionObject


@dataclass(kw_only=True)
class RetrievePoliciesFromBasePolicyResponse:
    """Country-specific policy derived from a base policy, with version and publication status."""

    active_version: str | None = None
    """The currently active version of this policy."""
    countries: list[str] | None = None
    """List of country codes included in this policy."""
    country_code: str
    """ISO 3166-1 alpha-2 country code this policy applies to."""
    country_group_name: str | None = None
    """Name of the country group, when the policy targets a country group."""
    country_type: str | None = None
    """Whether the policy applies to an individual country or a country group. Valid values: COUNTRY, COUNTRY_GROUP."""
    created_at: str | None = None
    """Creation timestamp for the policy. Format: ISO 8601 (RFC 3339)."""
    description: str | None = None
    """Human-readable description of the policy."""
    id_: str
    """Unique identifier for the policy."""
    is_active: list[str] | None = None
    """Whether this policy is currently active."""
    last_published: str | None = None
    """Timestamp of the most recent version publication. Format: ISO 8601 (RFC 3339)."""
    policy_name: str
    """The name used to identify this policy."""
    policy_versions: list[PolicyVersionObject] | None = None
    """List of policy versions associated with this policy."""
    updated_at: str | None = None
    """Timestamp when the policy was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RetrievePoliciesFromBasePolicyResponse":
        return cls(
            active_version=d.get("activeVersion"),
            countries=d.get("countries", []),
            country_code=d.get("countryCode"),
            country_group_name=d.get("countryGroupName"),
            country_type=d.get("countryType"),
            created_at=d.get("createdAt"),
            description=d.get("description"),
            id_=d.get("id"),
            is_active=d.get("isActive", []),
            last_published=d.get("lastPublished"),
            policy_name=d.get("policyName"),
            policy_versions=[
                PolicyVersionObject.from_dict(x) for x in d.get("policyVersions") or []
            ],
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.active_version is not None:
            out["activeVersion"] = self.active_version
        if self.countries is not None:
            out["countries"] = self.countries
        if self.country_code is not None:
            out["countryCode"] = self.country_code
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
        if self.is_active is not None:
            out["isActive"] = self.is_active
        if self.last_published is not None:
            out["lastPublished"] = self.last_published
        if self.policy_name is not None:
            out["policyName"] = self.policy_name
        if self.policy_versions is not None:
            out["policyVersions"] = [x.to_dict() for x in self.policy_versions]
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
