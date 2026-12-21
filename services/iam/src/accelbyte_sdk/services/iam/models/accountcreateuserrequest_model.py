# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .legalacceptedpoliciesrequest_model import LegalAcceptedPoliciesRequest


@dataclass(kw_only=True)
class AccountCreateUserRequest:
    """Request body for creating a new user account."""

    accepted_policies: list[LegalAcceptedPoliciesRequest] | None = None
    """List of policies the user has agreed to."""
    auth_type: str
    """Authentication method for the account. Valid values: EMAILPASSWD."""
    code: str | None = None
    """Email verification code, required when mandatoryEmailVerificationEnabled is true."""
    country: str
    """Country code. Format: ISO 3166-1 alpha-2."""
    date_of_birth: str | None = None
    """Date of birth. Format: YYYY-MM-DD."""
    display_name: str | None = None
    """Display name shown to other users."""
    email_address: str
    """Email address for the account."""
    password: str | None = None
    """Account password."""
    password_md5_sum: str | None = None
    """MD5 hash of the account password."""
    reach_minimum_age: bool | None = None
    """Whether the user has confirmed they meet the age requirement."""
    unique_display_name: str | None = None
    """Unique display name distinct across the namespace."""
    username: str
    """Login username for the account."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountCreateUserRequest":
        return cls(
            accepted_policies=[
                LegalAcceptedPoliciesRequest.from_dict(x)
                for x in d.get("acceptedPolicies") or []
            ],
            auth_type=d.get("authType"),
            code=d.get("code"),
            country=d.get("country"),
            date_of_birth=d.get("dateOfBirth"),
            display_name=d.get("displayName"),
            email_address=d.get("emailAddress"),
            password=d.get("password"),
            password_md5_sum=d.get("passwordMD5Sum"),
            reach_minimum_age=d.get("reachMinimumAge"),
            unique_display_name=d.get("uniqueDisplayName"),
            username=d.get("username"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.accepted_policies is not None:
            out["acceptedPolicies"] = [x.to_dict() for x in self.accepted_policies]
        if self.auth_type is not None:
            out["authType"] = self.auth_type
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
        if self.password_md5_sum is not None:
            out["passwordMD5Sum"] = self.password_md5_sum
        if self.reach_minimum_age is not None:
            out["reachMinimumAge"] = self.reach_minimum_age
        if self.unique_display_name is not None:
            out["uniqueDisplayName"] = self.unique_display_name
        if self.username is not None:
            out["username"] = self.username
        return out
