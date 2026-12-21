# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .simplepolicyversionwithlocalizedversionobject_model import (
    SimplePolicyVersionWithLocalizedVersionObject,
)


@dataclass(kw_only=True)
class RetrieveSimplePolicyPublicResponse:
    """Simplified publicly accessible policy details including compliance settings and version information."""

    base_policy_id: str
    """Unique identifier for the base policy from which this policy derives."""
    country_code: str
    """ISO 3166-1 alpha-2 country code this policy applies to."""
    country_group_code: str | None = None
    """Code identifying the country group this policy belongs to."""
    created_at: str | None = None
    """Creation timestamp for the policy. Format: ISO 8601 (RFC 3339)."""
    description: str | None = None
    id_: str
    """Unique identifier for the policy."""
    is_default_selection: bool
    """Whether this policy defaults to selected when many policies are available."""
    is_mandatory: bool
    """Whether acceptance of this policy is mandatory."""
    namespace: str
    """Namespace the policy belongs to."""
    policy_name: str
    """The name used to identify this policy."""
    policy_type: str
    """Type classification of the policy."""
    policy_versions: list[SimplePolicyVersionWithLocalizedVersionObject] | None = None
    """List of policy versions associated with this policy."""
    tags: list[str] | None = None
    """Tags associated with this policy."""
    updated_at: str | None = None
    """Timestamp when the policy was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RetrieveSimplePolicyPublicResponse":
        return cls(
            base_policy_id=d.get("basePolicyId"),
            country_code=d.get("countryCode"),
            country_group_code=d.get("countryGroupCode"),
            created_at=d.get("createdAt"),
            description=d.get("description"),
            id_=d.get("id"),
            is_default_selection=d.get("isDefaultSelection"),
            is_mandatory=d.get("isMandatory"),
            namespace=d.get("namespace"),
            policy_name=d.get("policyName"),
            policy_type=d.get("policyType"),
            policy_versions=[
                SimplePolicyVersionWithLocalizedVersionObject.from_dict(x)
                for x in d.get("policyVersions") or []
            ],
            tags=d.get("tags", []),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.base_policy_id is not None:
            out["basePolicyId"] = self.base_policy_id
        if self.country_code is not None:
            out["countryCode"] = self.country_code
        if self.country_group_code is not None:
            out["countryGroupCode"] = self.country_group_code
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.description is not None:
            out["description"] = self.description
        if self.id_ is not None:
            out["id"] = self.id_
        if self.is_default_selection is not None:
            out["isDefaultSelection"] = self.is_default_selection
        if self.is_mandatory is not None:
            out["isMandatory"] = self.is_mandatory
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.policy_name is not None:
            out["policyName"] = self.policy_name
        if self.policy_type is not None:
            out["policyType"] = self.policy_type
        if self.policy_versions is not None:
            out["policyVersions"] = [x.to_dict() for x in self.policy_versions]
        if self.tags is not None:
            out["tags"] = self.tags
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
