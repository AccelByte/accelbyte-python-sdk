# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CreatePolicyVersionResponse:
    """Newly created policy version details."""

    base_policy_id: str | None = None
    """ID of the base policy this version belongs to."""
    created_at: str | None = None
    """Creation timestamp for the policy version. Format: ISO 8601 (RFC 3339)."""
    description: str | None = None
    """Human-readable description of this policy version."""
    display_version: str | None = None
    """Display label for this version shown to users."""
    id_: str
    """Unique identifier for the policy version."""
    is_committed: bool | None = None
    """Whether this version is in the committed state and no longer accepts edits."""
    updated_at: str | None = None
    """Timestamp when the policy version was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CreatePolicyVersionResponse":
        return cls(
            base_policy_id=d.get("basePolicyId"),
            created_at=d.get("createdAt"),
            description=d.get("description"),
            display_version=d.get("displayVersion"),
            id_=d.get("id"),
            is_committed=d.get("isCommitted"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.base_policy_id is not None:
            out["basePolicyId"] = self.base_policy_id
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
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
