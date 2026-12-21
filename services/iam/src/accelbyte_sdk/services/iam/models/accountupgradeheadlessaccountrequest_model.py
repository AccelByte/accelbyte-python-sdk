# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AccountUpgradeHeadlessAccountRequest:
    """Request body for upgrading a headless account to a full account."""

    date_of_birth: str | None = None
    """Date of birth. Format: YYYY-MM-DD."""
    display_name: str | None = None
    """Display name shown to other users."""
    email_address: str
    """Email address to link to the account."""
    password: str
    """Password for the upgraded account."""
    unique_display_name: str | None = None
    """Unique display name distinct across the namespace."""
    username: str
    """Login username for the upgraded account."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountUpgradeHeadlessAccountRequest":
        return cls(
            date_of_birth=d.get("dateOfBirth"),
            display_name=d.get("displayName"),
            email_address=d.get("emailAddress"),
            password=d.get("password"),
            unique_display_name=d.get("uniqueDisplayName"),
            username=d.get("username"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.date_of_birth is not None:
            out["dateOfBirth"] = self.date_of_birth
        if self.display_name is not None:
            out["displayName"] = self.display_name
        if self.email_address is not None:
            out["emailAddress"] = self.email_address
        if self.password is not None:
            out["password"] = self.password
        if self.unique_display_name is not None:
            out["uniqueDisplayName"] = self.unique_display_name
        if self.username is not None:
            out["username"] = self.username
        return out
