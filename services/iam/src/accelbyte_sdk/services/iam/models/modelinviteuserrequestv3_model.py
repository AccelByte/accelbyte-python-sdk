# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelInviteUserRequestV3:
    """Request to invite users by email address."""

    email_addresses: list[str]
    """List of email addresses to invite."""
    is_admin: bool
    """Whether the invited users receive admin access."""
    language_tag: str | None = None
    """Language tag for the invitation email content."""
    namespace: str | None = None
    """DEPRECATED. multi tenant studio namespace"""
    roles: list[str]
    """Roles to assign to the invited users."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelInviteUserRequestV3":
        return cls(
            email_addresses=d.get("emailAddresses", []),
            is_admin=d.get("isAdmin"),
            language_tag=d.get("languageTag"),
            namespace=d.get("namespace"),
            roles=d.get("roles", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.email_addresses is not None:
            out["emailAddresses"] = self.email_addresses
        if self.is_admin is not None:
            out["isAdmin"] = self.is_admin
        if self.language_tag is not None:
            out["languageTag"] = self.language_tag
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.roles is not None:
            out["roles"] = self.roles
        return out
