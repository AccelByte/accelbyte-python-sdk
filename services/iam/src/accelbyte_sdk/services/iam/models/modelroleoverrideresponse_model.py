# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonoverriderolepermission_model import (
    AccountcommonOverrideRolePermission,
)
from .accountcommonreplacerolepermission_model import AccountcommonReplaceRolePermission


@dataclass(kw_only=True)
class ModelRoleOverrideResponse:
    """Role permission override configuration for a namespace or identity."""

    active: bool
    """Whether the override is currently in effect."""
    additions: list[AccountcommonOverrideRolePermission]
    """Permissions added on top of the base role."""
    created_at: str | None = None
    """Override creation timestamp, in ISO 8601 (RFC 3339) format."""
    exclusions: list[AccountcommonOverrideRolePermission]
    """Permissions removed from the base role."""
    identity: str
    """Identity the override applies to."""
    namespace: str
    """Namespace the override belongs to."""
    overrides: list[AccountcommonOverrideRolePermission]
    """Permissions that replace specific base role permissions."""
    replacements: list[AccountcommonReplaceRolePermission]
    """Permissions that fully replace base role permissions."""
    updated_at: str | None = None
    """Timestamp when the override was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelRoleOverrideResponse":
        return cls(
            active=d.get("active"),
            additions=[
                AccountcommonOverrideRolePermission.from_dict(x)
                for x in d.get("additions") or []
            ],
            created_at=d.get("createdAt"),
            exclusions=[
                AccountcommonOverrideRolePermission.from_dict(x)
                for x in d.get("exclusions") or []
            ],
            identity=d.get("identity"),
            namespace=d.get("namespace"),
            overrides=[
                AccountcommonOverrideRolePermission.from_dict(x)
                for x in d.get("overrides") or []
            ],
            replacements=[
                AccountcommonReplaceRolePermission.from_dict(x)
                for x in d.get("replacements") or []
            ],
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.active is not None:
            out["active"] = self.active
        if self.additions is not None:
            out["additions"] = [x.to_dict() for x in self.additions]
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.exclusions is not None:
            out["exclusions"] = [x.to_dict() for x in self.exclusions]
        if self.identity is not None:
            out["identity"] = self.identity
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.overrides is not None:
            out["overrides"] = [x.to_dict() for x in self.overrides]
        if self.replacements is not None:
            out["replacements"] = [x.to_dict() for x in self.replacements]
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
