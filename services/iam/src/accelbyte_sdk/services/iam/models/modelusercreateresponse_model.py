# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelUserCreateResponse:
    """Newly created user account details."""

    auth_type: str
    """Authentication method for the account."""
    country: str
    """ISO 3166-1 alpha-2 country code."""
    date_of_birth: str
    """User date of birth. Format: ISO 8601 (RFC 3339)."""
    display_name: str
    """Display name shown in the UI and friend lists."""
    email_address: str
    """Email address of the new account."""
    namespace: str
    """Namespace of the newly created user."""
    unique_display_name: str | None = None
    """Unique display name that distinguishes the user from others with the same display name."""
    user_id: str
    """AccelByte user ID."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUserCreateResponse":
        return cls(
            auth_type=d.get("authType"),
            country=d.get("country"),
            date_of_birth=d.get("dateOfBirth"),
            display_name=d.get("displayName"),
            email_address=d.get("emailAddress"),
            namespace=d.get("namespace"),
            unique_display_name=d.get("uniqueDisplayName"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.auth_type is not None:
            out["authType"] = self.auth_type
        if self.country is not None:
            out["country"] = self.country
        if self.date_of_birth is not None:
            out["dateOfBirth"] = self.date_of_birth
        if self.display_name is not None:
            out["displayName"] = self.display_name
        if self.email_address is not None:
            out["emailAddress"] = self.email_address
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.unique_display_name is not None:
            out["uniqueDisplayName"] = self.unique_display_name
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
