# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelInviteUserRequest:
    """Request to invite users with role assignment."""

    assigned_namespaces: list[str]
    """Namespaces in which the role assignment is active."""
    email_addresses: list[str]
    """List of email addresses to invite."""
    is_admin: bool
    """Whether the invited users receive admin access."""
    is_new_studio: bool | None = None
    """Whether this invitation creates a new studio namespace."""
    language_tag: str | None = None
    """Language tag for the invitation email content."""
    namespace: str | None = None
    """Multi tenant studio namespace"""
    role_id: str | None = None
    """IAM role ID to assign to the invited users."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelInviteUserRequest":
        return cls(
            assigned_namespaces=d.get("assignedNamespaces", []),
            email_addresses=d.get("emailAddresses", []),
            is_admin=d.get("isAdmin"),
            is_new_studio=d.get("isNewStudio"),
            language_tag=d.get("languageTag"),
            namespace=d.get("namespace"),
            role_id=d.get("roleId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.assigned_namespaces is not None:
            out["assignedNamespaces"] = self.assigned_namespaces
        if self.email_addresses is not None:
            out["emailAddresses"] = self.email_addresses
        if self.is_admin is not None:
            out["isAdmin"] = self.is_admin
        if self.is_new_studio is not None:
            out["isNewStudio"] = self.is_new_studio
        if self.language_tag is not None:
            out["languageTag"] = self.language_tag
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.role_id is not None:
            out["roleId"] = self.role_id
        return out
