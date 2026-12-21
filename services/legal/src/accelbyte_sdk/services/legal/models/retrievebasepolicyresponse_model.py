# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .policyobject_model import PolicyObject


@dataclass(kw_only=True)
class RetrieveBasePolicyResponse:
    """Base policy details including its country-specific policies and type information."""

    affected_client_ids: list[str] | None = None
    """List of OAuth client IDs this policy applies to."""
    base_policy_name: str
    """The name used to identify this base policy."""
    created_at: str | None = None
    """Creation timestamp for the base policy. Format: ISO 8601 (RFC 3339)."""
    description: str | None = None
    """Human-readable description of the base policy."""
    id_: str
    """Unique identifier for the base policy."""
    is_hidden: bool | None = None
    """Active status of this policy, it will affect user's eligibility status check"""
    is_hidden_public: bool | None = None
    """Hide the policy from public(e.g. legal website), it will NOT affect user's eligibility status check"""
    namespace: str
    """Namespace the base policy belongs to."""
    policies: list[PolicyObject] | None = None
    """List of country-specific policies under this base policy."""
    policy_type_id: str | None = None
    """Unique identifier for the policy type."""
    policy_type_name: str | None = None
    """The name used to identify the policy type."""
    tags: list[str] | None = None
    """List of tags associated with the base policy."""
    updated_at: str | None = None
    """Timestamp when the base policy was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RetrieveBasePolicyResponse":
        return cls(
            affected_client_ids=d.get("affectedClientIds", []),
            base_policy_name=d.get("basePolicyName"),
            created_at=d.get("createdAt"),
            description=d.get("description"),
            id_=d.get("id"),
            is_hidden=d.get("isHidden"),
            is_hidden_public=d.get("isHiddenPublic"),
            namespace=d.get("namespace"),
            policies=[PolicyObject.from_dict(x) for x in d.get("policies") or []],
            policy_type_id=d.get("policyTypeId"),
            policy_type_name=d.get("policyTypeName"),
            tags=d.get("tags", []),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.affected_client_ids is not None:
            out["affectedClientIds"] = self.affected_client_ids
        if self.base_policy_name is not None:
            out["basePolicyName"] = self.base_policy_name
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.description is not None:
            out["description"] = self.description
        if self.id_ is not None:
            out["id"] = self.id_
        if self.is_hidden is not None:
            out["isHidden"] = self.is_hidden
        if self.is_hidden_public is not None:
            out["isHiddenPublic"] = self.is_hidden_public
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.policies is not None:
            out["policies"] = [x.to_dict() for x in self.policies]
        if self.policy_type_id is not None:
            out["policyTypeId"] = self.policy_type_id
        if self.policy_type_name is not None:
            out["policyTypeName"] = self.policy_type_name
        if self.tags is not None:
            out["tags"] = self.tags
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
