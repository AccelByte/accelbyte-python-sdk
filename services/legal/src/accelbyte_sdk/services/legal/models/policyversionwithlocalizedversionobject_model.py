# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .localizedpolicyversionobject_model import LocalizedPolicyVersionObject


@dataclass(kw_only=True)
class PolicyVersionWithLocalizedVersionObject:
    """Policy version with its associated localized versions."""

    created_at: str | None = None
    """Creation timestamp for the policy version. Format: ISO 8601 (RFC 3339)."""
    description: str | None = None
    """Human-readable description of this policy version."""
    display_version: str
    """Display label for this version shown to users."""
    id_: str
    """Unique identifier for the policy version."""
    is_committed: bool
    """Whether this version is in the committed state and no longer accepts edits."""
    is_in_effect: bool
    """Whether this version is currently in effect and presented to users."""
    localized_policy_versions: list[LocalizedPolicyVersionObject] | None = None
    """List of localized versions of this policy version."""
    published_date: str | None = None
    """Publication date for this version. Format: ISO 8601 (RFC 3339)."""
    status: str | None = None
    """Publication status of this policy version."""
    updated_at: str | None = None
    """Timestamp when the policy version was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PolicyVersionWithLocalizedVersionObject":
        return cls(
            created_at=d.get("createdAt"),
            description=d.get("description"),
            display_version=d.get("displayVersion"),
            id_=d.get("id"),
            is_committed=d.get("isCommitted"),
            is_in_effect=d.get("isInEffect"),
            localized_policy_versions=[
                LocalizedPolicyVersionObject.from_dict(x)
                for x in d.get("localizedPolicyVersions") or []
            ],
            published_date=d.get("publishedDate"),
            status=d.get("status"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.description is not None:
            out["description"] = self.description
        if self.display_version is not None:
            out["displayVersion"] = self.display_version
        if self.id_ is not None:
            out["id"] = self.id_
        if self.is_committed is not None:
            out["isCommitted"] = self.is_committed
        if self.is_in_effect is not None:
            out["isInEffect"] = self.is_in_effect
        if self.localized_policy_versions is not None:
            out["localizedPolicyVersions"] = [
                x.to_dict() for x in self.localized_policy_versions
            ]
        if self.published_date is not None:
            out["publishedDate"] = self.published_date
        if self.status is not None:
            out["status"] = self.status
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
