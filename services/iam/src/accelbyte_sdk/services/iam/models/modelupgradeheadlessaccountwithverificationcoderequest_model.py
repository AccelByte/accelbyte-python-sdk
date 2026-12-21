# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelUpgradeHeadlessAccountWithVerificationCodeRequest:
    """Request to upgrade a headless account with full profile information and a verification code."""

    code: str
    """Verification code sent to the email address."""
    country: str | None = None
    """ISO 3166-1 alpha-2 country code."""
    date_of_birth: str | None = None
    """User date of birth. Format: ISO 8601 (RFC 3339)."""
    display_name: str | None = None
    """Display name shown in the UI and friend lists."""
    email_address: str
    """Email address to associate with the upgraded account."""
    password: str
    """Password to set for the upgraded account."""
    unique_display_name: str | None = None
    """Unique display name that distinguishes the user from others with the same display name."""
    validate_only: bool | None = None
    """When true, validates the request without making changes."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ModelUpgradeHeadlessAccountWithVerificationCodeRequest":
        return cls(
            code=d.get("code"),
            country=d.get("country"),
            date_of_birth=d.get("dateOfBirth"),
            display_name=d.get("displayName"),
            email_address=d.get("emailAddress"),
            password=d.get("password"),
            unique_display_name=d.get("uniqueDisplayName"),
            validate_only=d.get("validateOnly"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.code is not None:
            out["code"] = self.code
        if self.country is not None:
            out["country"] = self.country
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
        if self.validate_only is not None:
            out["validateOnly"] = self.validate_only
        return out
