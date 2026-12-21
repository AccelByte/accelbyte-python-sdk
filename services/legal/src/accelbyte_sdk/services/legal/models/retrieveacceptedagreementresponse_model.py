# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .localizedpolicyversionobject_model import LocalizedPolicyVersionObject


@dataclass(kw_only=True)
class RetrieveAcceptedAgreementResponse:
    """Record of a user's accepted agreement, including the policy version and acceptance metadata."""

    country_code: str | None = None
    """ISO 3166-1 alpha-2 country code associated with the accepted policy."""
    country_group_name: str | None = None
    """Name of the country group associated with the accepted policy."""
    country_type: str | None = None
    """Whether the policy applies to an individual country or a country group. Valid values: COUNTRY, COUNTRY_GROUP."""
    created_at: str | None = None
    """Creation timestamp for this acceptance record. Format: ISO 8601 (RFC 3339)."""
    description: str | None = None
    """Human-readable description of the accepted policy."""
    display_version: str | None = None
    """Display label of the accepted policy version."""
    id_: str
    """Unique identifier for this acceptance record."""
    is_accepted: bool | None = None
    """Whether the user has accepted the policy version."""
    localized_policy_version: LocalizedPolicyVersionObject | None = None
    namespace: str | None = None
    """Namespace where the user accepted the policy."""
    policy_id: str | None = None
    """ID of the accepted policy."""
    policy_name: str | None = None
    """Name of the accepted policy."""
    policy_type: str | None = None
    """Category for the accepted policy."""
    signing_date: str | None = None
    """Date when the user signed or accepted the policy. Format: ISO 8601 (RFC 3339)."""
    tags: list[str] | None = None
    """Tags associated with the accepted policy."""
    updated_at: str | None = None
    """Timestamp when this acceptance record was last updated. Format: ISO 8601 (RFC 3339)."""
    user_id: str | None = None
    """AccelByte user ID of the user who accepted the policy."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RetrieveAcceptedAgreementResponse":
        return cls(
            country_code=d.get("countryCode"),
            country_group_name=d.get("countryGroupName"),
            country_type=d.get("countryType"),
            created_at=d.get("createdAt"),
            description=d.get("description"),
            display_version=d.get("displayVersion"),
            id_=d.get("id"),
            is_accepted=d.get("isAccepted"),
            localized_policy_version=LocalizedPolicyVersionObject.from_dict(
                d["localizedPolicyVersion"]
            )
            if d.get("localizedPolicyVersion")
            else None,
            namespace=d.get("namespace"),
            policy_id=d.get("policyId"),
            policy_name=d.get("policyName"),
            policy_type=d.get("policyType"),
            signing_date=d.get("signingDate"),
            tags=d.get("tags", []),
            updated_at=d.get("updatedAt"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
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
        if self.display_version is not None:
            out["displayVersion"] = self.display_version
        if self.id_ is not None:
            out["id"] = self.id_
        if self.is_accepted is not None:
            out["isAccepted"] = self.is_accepted
        if self.localized_policy_version is not None:
            out["localizedPolicyVersion"] = self.localized_policy_version.to_dict()
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.policy_id is not None:
            out["policyId"] = self.policy_id
        if self.policy_name is not None:
            out["policyName"] = self.policy_name
        if self.policy_type is not None:
            out["policyType"] = self.policy_type
        if self.signing_date is not None:
            out["signingDate"] = self.signing_date
        if self.tags is not None:
            out["tags"] = self.tags
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
