# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CreateBasePolicyRequest:
    """Request body for creating a new base policy (v2)."""

    affected_client_ids: list[str] | None = None
    """List of OAuth client IDs this policy applies to."""
    affected_countries: list[str] | None = None
    """List of country codes this policy applies to."""
    base_policy_name: str | None = None
    """The name used to identify this base policy."""
    country_group_name: str | None = None
    """Name of the country group, applicable when country type is COUNTRY_GROUP."""
    country_type: str | None = None
    """Country type, only accept COUNTRY or COUNTRY_GROUP"""
    description: str | None = None
    """Human-readable description of the policy."""
    is_hidden: bool | None = None
    """Active status of this policy, it will affect user's eligibility status check"""
    is_hidden_public: bool | None = None
    """Hide the policy from public(e.g. legal website), it will NOT affect user's eligibility status check"""
    tags: list[str] | None = None
    """List of tags used to filter or categorize the policy."""
    type_id: str | None = None
    """ID of the policy type."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CreateBasePolicyRequest":
        return cls(
            affected_client_ids=d.get("affectedClientIds", []),
            affected_countries=d.get("affectedCountries", []),
            base_policy_name=d.get("basePolicyName"),
            country_group_name=d.get("countryGroupName"),
            country_type=d.get("countryType"),
            description=d.get("description"),
            is_hidden=d.get("isHidden"),
            is_hidden_public=d.get("isHiddenPublic"),
            tags=d.get("tags", []),
            type_id=d.get("typeId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.affected_client_ids is not None:
            out["affectedClientIds"] = self.affected_client_ids
        if self.affected_countries is not None:
            out["affectedCountries"] = self.affected_countries
        if self.base_policy_name is not None:
            out["basePolicyName"] = self.base_policy_name
        if self.country_group_name is not None:
            out["countryGroupName"] = self.country_group_name
        if self.country_type is not None:
            out["countryType"] = self.country_type
        if self.description is not None:
            out["description"] = self.description
        if self.is_hidden is not None:
            out["isHidden"] = self.is_hidden
        if self.is_hidden_public is not None:
            out["isHiddenPublic"] = self.is_hidden_public
        if self.tags is not None:
            out["tags"] = self.tags
        if self.type_id is not None:
            out["typeId"] = self.type_id
        return out
