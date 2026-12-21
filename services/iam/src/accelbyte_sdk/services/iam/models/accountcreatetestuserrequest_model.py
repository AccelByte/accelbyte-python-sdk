# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .legalacceptedpoliciesrequest_model import LegalAcceptedPoliciesRequest


@dataclass(kw_only=True)
class AccountCreateTestUserRequest:
    """Request body for creating a test user account."""

    accepted_policies: list[LegalAcceptedPoliciesRequest] | None = None
    """List of policies the user has agreed to."""
    auth_type: str
    """Authentication method for the account. Valid values: EMAILPASSWD."""
    country: str
    """Country code. Format: ISO 3166-1 alpha-2."""
    date_of_birth: str
    """Date of birth. Format: YYYY-MM-DD."""
    display_name: str
    """Display name shown to other users."""
    email_address: str
    """Email address for the account."""
    password: str
    """Account password in plaintext."""
    password_md5_sum: str
    """MD5 hash of the account password."""
    unique_display_name: str | None = None
    """Unique display name distinct across the namespace."""
    username: str
    """Login username for the account."""
    verified: bool
    """Whether the test account should start in a verified state."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountCreateTestUserRequest":
        return cls(
            accepted_policies=[
                LegalAcceptedPoliciesRequest.from_dict(x)
                for x in d.get("acceptedPolicies") or []
            ],
            auth_type=d.get("authType"),
            country=d.get("country"),
            date_of_birth=d.get("dateOfBirth"),
            display_name=d.get("displayName"),
            email_address=d.get("emailAddress"),
            password=d.get("password"),
            password_md5_sum=d.get("passwordMD5Sum"),
            unique_display_name=d.get("uniqueDisplayName"),
            username=d.get("username"),
            verified=d.get("verified"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.accepted_policies is not None:
            out["acceptedPolicies"] = [x.to_dict() for x in self.accepted_policies]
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
        if self.password is not None:
            out["password"] = self.password
        if self.password_md5_sum is not None:
            out["passwordMD5Sum"] = self.password_md5_sum
        if self.unique_display_name is not None:
            out["uniqueDisplayName"] = self.unique_display_name
        if self.username is not None:
            out["username"] = self.username
        if self.verified is not None:
            out["verified"] = self.verified
        return out
