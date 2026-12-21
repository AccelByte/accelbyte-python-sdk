# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .localizedpolicyversionobject_model import LocalizedPolicyVersionObject


@dataclass(kw_only=True)
class RetrieveUserAcceptedAgreementResponse:
    """A record of a user's acceptance of a specific policy, including user details and acceptance metadata."""

    created_at: str | None = None
    """Creation timestamp for the acceptance record. Format: ISO 8601 (RFC 3339)."""
    display_name: str | None = None
    """Display name of the user who accepted the policy."""
    email: str | None = None
    """Email address of the user who accepted the policy."""
    id_: str
    """Unique identifier for the acceptance record."""
    is_accepted: bool | None = None
    """Whether the user has accepted this policy."""
    localized_policy_version: LocalizedPolicyVersionObject | None = None
    namespace: str | None = None
    """Namespace the policy belongs to."""
    policy_name: str | None = None
    """Name of the accepted policy."""
    policy_type: str | None = None
    """Type classification of the accepted policy."""
    publisher_user_id: str | None = None
    """User ID of the user in the publisher namespace."""
    signing_date: str | None = None
    """Timestamp when the user accepted the policy. Format: ISO 8601 (RFC 3339)."""
    updated_at: str | None = None
    """Timestamp when the acceptance record was last updated. Format: ISO 8601 (RFC 3339)."""
    user_id: str | None = None
    """AccelByte user ID."""
    username: str | None = None
    """Username of the user who accepted the policy."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RetrieveUserAcceptedAgreementResponse":
        return cls(
            created_at=d.get("createdAt"),
            display_name=d.get("displayName"),
            email=d.get("email"),
            id_=d.get("id"),
            is_accepted=d.get("isAccepted"),
            localized_policy_version=LocalizedPolicyVersionObject.from_dict(
                d["localizedPolicyVersion"]
            )
            if d.get("localizedPolicyVersion")
            else None,
            namespace=d.get("namespace"),
            policy_name=d.get("policyName"),
            policy_type=d.get("policyType"),
            publisher_user_id=d.get("publisherUserId"),
            signing_date=d.get("signingDate"),
            updated_at=d.get("updatedAt"),
            user_id=d.get("userId"),
            username=d.get("username"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.display_name is not None:
            out["displayName"] = self.display_name
        if self.email is not None:
            out["email"] = self.email
        if self.id_ is not None:
            out["id"] = self.id_
        if self.is_accepted is not None:
            out["isAccepted"] = self.is_accepted
        if self.localized_policy_version is not None:
            out["localizedPolicyVersion"] = self.localized_policy_version.to_dict()
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.policy_name is not None:
            out["policyName"] = self.policy_name
        if self.policy_type is not None:
            out["policyType"] = self.policy_type
        if self.publisher_user_id is not None:
            out["publisherUserId"] = self.publisher_user_id
        if self.signing_date is not None:
            out["signingDate"] = self.signing_date
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        if self.username is not None:
            out["username"] = self.username
        return out
