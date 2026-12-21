# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CreateBasePolicyResponse:
    """Newly created base policy details."""

    affected_client_ids: list[str] | None = None
    """List of OAuth client IDs this policy applies to."""
    affected_countries: list[str] | None = None
    """List of country codes this policy applies to."""
    country_group_name: str | None = None
    """Name of the country group, when the policy targets a country group."""
    country_type: str | None = None
    """Whether the policy applies to an individual country or a country group. Valid values: COUNTRY, COUNTRY_GROUP."""
    created_at: str | None = None
    """Creation timestamp for the policy. Format: ISO 8601 (RFC 3339)."""
    description: str | None = None
    """Human-readable description of the policy."""
    global_policy_name: str | None = None
    """Global name of the base policy."""
    id_: str
    """Unique identifier for the base policy."""
    is_hidden: bool | None = None
    """Active status of this policy, it will affect user's eligibility status check"""
    is_hidden_public: bool | None = None
    """Hide the policy from public(e.g. legal website), it will NOT affect user's eligibility status check"""
    namespace: str | None = None
    """Namespace the policy belongs to."""
    policy_id: str | None = None
    """Unique identifier for the policy."""
    tags: list[str] | None = None
    """List of tags associated with the policy."""
    type_id: str | None = None
    """ID of the policy type."""
    updated_at: str | None = None
    """Timestamp when the policy was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CreateBasePolicyResponse":
        return cls(
            affected_client_ids=d.get("affectedClientIds", []),
            affected_countries=d.get("affectedCountries", []),
            country_group_name=d.get("countryGroupName"),
            country_type=d.get("countryType"),
            created_at=d.get("createdAt"),
            description=d.get("description"),
            global_policy_name=d.get("globalPolicyName"),
            id_=d.get("id"),
            is_hidden=d.get("isHidden"),
            is_hidden_public=d.get("isHiddenPublic"),
            namespace=d.get("namespace"),
            policy_id=d.get("policyId"),
            tags=d.get("tags", []),
            type_id=d.get("typeId"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.affected_client_ids is not None:
            out["affectedClientIds"] = self.affected_client_ids
        if self.affected_countries is not None:
            out["affectedCountries"] = self.affected_countries
        if self.country_group_name is not None:
            out["countryGroupName"] = self.country_group_name
        if self.country_type is not None:
            out["countryType"] = self.country_type
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.description is not None:
            out["description"] = self.description
        if self.global_policy_name is not None:
            out["globalPolicyName"] = self.global_policy_name
        if self.id_ is not None:
            out["id"] = self.id_
        if self.is_hidden is not None:
            out["isHidden"] = self.is_hidden
        if self.is_hidden_public is not None:
            out["isHiddenPublic"] = self.is_hidden_public
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.policy_id is not None:
            out["policyId"] = self.policy_id
        if self.tags is not None:
            out["tags"] = self.tags
        if self.type_id is not None:
            out["typeId"] = self.type_id
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
