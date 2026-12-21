# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .policyversionwithlocalizedversionobject_model import (
    PolicyVersionWithLocalizedVersionObject,
)


@dataclass(kw_only=True)
class RetrievePolicyPublicResponse:
    """Publicly accessible policy details including compliance settings and version information."""

    base_policy_id: str
    """Unique identifier for the base policy from which this policy derives."""
    base_urls: list[str] | None = None
    """List of base URLs used for content delivery for this policy."""
    country_code: str
    """ISO 3166-1 alpha-2 country code this policy applies to."""
    country_group_code: str | None = None
    """Code identifying the country group this policy belongs to."""
    created_at: str | None = None
    """Creation timestamp for the policy. Format: ISO 8601 (RFC 3339)."""
    description: str | None = None
    """Human-readable description of the policy."""
    id_: str
    """Unique identifier for the policy."""
    is_default_opted: bool
    """Whether the user opts in to this policy by default."""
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
    policy_versions: list[PolicyVersionWithLocalizedVersionObject] | None = None
    """List of policy versions associated with this policy."""
    readable_id: str | None = None
    """Human-readable unique identifier for the policy."""
    should_notify_on_update: bool
    """Whether users receive notifications on policy updates."""
    tags: list[str] | None = None
    """Tags associated with this policy."""
    updated_at: str | None = None
    """Timestamp when the policy was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RetrievePolicyPublicResponse":
        return cls(
            base_policy_id=d.get("basePolicyId"),
            base_urls=d.get("baseUrls", []),
            country_code=d.get("countryCode"),
            country_group_code=d.get("countryGroupCode"),
            created_at=d.get("createdAt"),
            description=d.get("description"),
            id_=d.get("id"),
            is_default_opted=d.get("isDefaultOpted"),
            is_default_selection=d.get("isDefaultSelection"),
            is_mandatory=d.get("isMandatory"),
            namespace=d.get("namespace"),
            policy_name=d.get("policyName"),
            policy_type=d.get("policyType"),
            policy_versions=[
                PolicyVersionWithLocalizedVersionObject.from_dict(x)
                for x in d.get("policyVersions") or []
            ],
            readable_id=d.get("readableId"),
            should_notify_on_update=d.get("shouldNotifyOnUpdate"),
            tags=d.get("tags", []),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.base_policy_id is not None:
            out["basePolicyId"] = self.base_policy_id
        if self.base_urls is not None:
            out["baseUrls"] = self.base_urls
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
        if self.is_default_opted is not None:
            out["isDefaultOpted"] = self.is_default_opted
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
        if self.readable_id is not None:
            out["readableId"] = self.readable_id
        if self.should_notify_on_update is not None:
            out["shouldNotifyOnUpdate"] = self.should_notify_on_update
        if self.tags is not None:
            out["tags"] = self.tags
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
