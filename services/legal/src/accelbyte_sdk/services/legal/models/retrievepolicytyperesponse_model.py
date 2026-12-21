# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RetrievePolicyTypeResponse:
    """Policy type configuration defining whether a supporting document is mandatory."""

    created_at: str | None = None
    """Creation timestamp for the policy type. Format: ISO 8601 (RFC 3339)."""
    description: str | None = None
    id_: str
    """Unique identifier for the policy type."""
    is_need_document: bool
    """Whether this policy type requires a supporting document."""
    policy_type_name: str
    """The name used to identify this policy type."""
    updated_at: str | None = None
    """Timestamp when the policy type was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RetrievePolicyTypeResponse":
        return cls(
            created_at=d.get("createdAt"),
            description=d.get("description"),
            id_=d.get("id"),
            is_need_document=d.get("isNeedDocument"),
            policy_type_name=d.get("policyTypeName"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.description is not None:
            out["description"] = self.description
        if self.id_ is not None:
            out["id"] = self.id_
        if self.is_need_document is not None:
            out["isNeedDocument"] = self.is_need_document
        if self.policy_type_name is not None:
            out["policyTypeName"] = self.policy_type_name
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
