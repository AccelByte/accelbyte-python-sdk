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
class RetrieveUserEligibilitiesResponse:
    """User eligibility status for a policy, including acceptance state and available policy versions."""

    base_urls: list[str] | None = None
    """List of base URLs used for content delivery for this policy."""
    country_code: str
    """ISO 3166-1 alpha-2 country code this policy applies to."""
    country_group_code: str | None = None
    """Code identifying the country group this policy belongs to."""
    description: str | None = None
    is_accepted: bool
    """Whether the user has accepted this policy."""
    is_hidden_public: bool | None = None
    """Hide the policy from public(e.g. legal website), it will NOT affect user's eligibility status check"""
    is_mandatory: bool
    """Whether acceptance of this policy is mandatory."""
    namespace: str
    """Namespace the policy belongs to."""
    policy_id: str
    """Unique identifier for the policy."""
    policy_name: str
    """The name used to identify this policy."""
    policy_type: str
    """Type classification of the policy."""
    policy_versions: list[PolicyVersionWithLocalizedVersionObject] | None = None
    """List of policy versions associated with this policy."""
    readable_id: str | None = None
    """Human-readable unique identifier for the policy."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RetrieveUserEligibilitiesResponse":
        return cls(
            base_urls=d.get("baseUrls", []),
            country_code=d.get("countryCode"),
            country_group_code=d.get("countryGroupCode"),
            description=d.get("description"),
            is_accepted=d.get("isAccepted"),
            is_hidden_public=d.get("isHiddenPublic"),
            is_mandatory=d.get("isMandatory"),
            namespace=d.get("namespace"),
            policy_id=d.get("policyId"),
            policy_name=d.get("policyName"),
            policy_type=d.get("policyType"),
            policy_versions=[
                PolicyVersionWithLocalizedVersionObject.from_dict(x)
                for x in d.get("policyVersions") or []
            ],
            readable_id=d.get("readableId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.base_urls is not None:
            out["baseUrls"] = self.base_urls
        if self.country_code is not None:
            out["countryCode"] = self.country_code
        if self.country_group_code is not None:
            out["countryGroupCode"] = self.country_group_code
        if self.description is not None:
            out["description"] = self.description
        if self.is_accepted is not None:
            out["isAccepted"] = self.is_accepted
        if self.is_hidden_public is not None:
            out["isHiddenPublic"] = self.is_hidden_public
        if self.is_mandatory is not None:
            out["isMandatory"] = self.is_mandatory
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.policy_id is not None:
            out["policyId"] = self.policy_id
        if self.policy_name is not None:
            out["policyName"] = self.policy_name
        if self.policy_type is not None:
            out["policyType"] = self.policy_type
        if self.policy_versions is not None:
            out["policyVersions"] = [x.to_dict() for x in self.policy_versions]
        if self.readable_id is not None:
            out["readableId"] = self.readable_id
        return out
