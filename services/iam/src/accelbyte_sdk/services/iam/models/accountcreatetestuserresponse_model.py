# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AccountCreateTestUserResponse:
    """Response body for a newly created test user account."""

    auth_type: str
    """Authentication method for the account."""
    country: str
    """Country code. Format: ISO 3166-1 alpha-2."""
    date_of_birth: str
    """Date of birth. Format: YYYY-MM-DD."""
    display_name: str
    """Display name shown to other users."""
    email_address: str
    """Email address for the account."""
    namespace: str
    """Namespace the account belongs to."""
    password: str
    """Account password in plaintext."""
    unique_display_name: str | None = None
    """Unique display name distinct across the namespace."""
    user_id: str
    """Unique identifier for the user."""
    username: str
    """Login username for the account."""
    verified: bool
    """Whether the account started in a verified state."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountCreateTestUserResponse":
        return cls(
            auth_type=d.get("authType"),
            country=d.get("country"),
            date_of_birth=d.get("dateOfBirth"),
            display_name=d.get("displayName"),
            email_address=d.get("emailAddress"),
            namespace=d.get("namespace"),
            password=d.get("password"),
            unique_display_name=d.get("uniqueDisplayName"),
            user_id=d.get("userId"),
            username=d.get("username"),
            verified=d.get("verified"),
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
        if self.password is not None:
            out["password"] = self.password
        if self.unique_display_name is not None:
            out["uniqueDisplayName"] = self.unique_display_name
        if self.user_id is not None:
            out["userId"] = self.user_id
        if self.username is not None:
            out["username"] = self.username
        if self.verified is not None:
            out["verified"] = self.verified
        return out
