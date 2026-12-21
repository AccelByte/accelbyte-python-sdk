# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonplatformuserinformation_model import (
    AccountcommonPlatformUserInformation,
)


@dataclass(kw_only=True)
class AccountcommonUserInformation:
    """User profile and platform account information."""

    country: str | None = None
    """Country code. Format: ISO 3166-1 alpha-2."""
    display_name: str | None = None
    """Display name shown to other users."""
    email_addresses: list[str]
    """List of email addresses associated with the account."""
    phone_number: str | None = None
    """Phone number associated with the account."""
    platform_users: list[AccountcommonPlatformUserInformation]
    """List of linked third-party platform accounts."""
    unique_display_name: str | None = None
    """Unique display name distinct across the namespace."""
    username: str | None = None
    """Login username for the account."""
    xbox_user_id: str | None = None
    """Xbox user identifier for the linked Xbox account."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonUserInformation":
        return cls(
            country=d.get("country"),
            display_name=d.get("displayName"),
            email_addresses=d.get("emailAddresses", []),
            phone_number=d.get("phoneNumber"),
            platform_users=[
                AccountcommonPlatformUserInformation.from_dict(x)
                for x in d.get("platformUsers") or []
            ],
            unique_display_name=d.get("uniqueDisplayName"),
            username=d.get("username"),
            xbox_user_id=d.get("xboxUserId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.country is not None:
            out["country"] = self.country
        if self.display_name is not None:
            out["displayName"] = self.display_name
        if self.email_addresses is not None:
            out["emailAddresses"] = self.email_addresses
        if self.phone_number is not None:
            out["phoneNumber"] = self.phone_number
        if self.platform_users is not None:
            out["platformUsers"] = [x.to_dict() for x in self.platform_users]
        if self.unique_display_name is not None:
            out["uniqueDisplayName"] = self.unique_display_name
        if self.username is not None:
            out["username"] = self.username
        if self.xbox_user_id is not None:
            out["xboxUserId"] = self.xbox_user_id
        return out
