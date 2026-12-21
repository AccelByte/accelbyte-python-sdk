# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .legalacceptedpoliciesrequest_model import LegalAcceptedPoliciesRequest


@dataclass(kw_only=True)
class ModelUserCreateRequest:
    """Request to register a new user account."""

    password_md5_sum: str | None = None
    """MD5 hash of the password as an alternative to the plaintext password field."""
    accepted_policies: list[LegalAcceptedPoliciesRequest] | None = None
    """Legal policies accepted by the user during registration."""
    auth_type: str
    """Authentication method for the new account."""
    code: str
    """Invitation or referral code, if applicable."""
    country: str
    """ISO 3166-1 alpha-2 country code."""
    date_of_birth: str | None = None
    """User date of birth. Format: ISO 8601 (RFC 3339)."""
    display_name: str
    """Display name shown in the UI and friend lists."""
    email_address: str
    """Email address for the new account."""
    password: str
    """Password for the new account."""
    reach_minimum_age: bool
    """Whether the user has confirmed they meet the age requirement."""
    unique_display_name: str | None = None
    """Unique display name that distinguishes the user from others with the same display name."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUserCreateRequest":
        return cls(
            password_md5_sum=d.get("PasswordMD5Sum"),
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
            reach_minimum_age=d.get("reachMinimumAge"),
            unique_display_name=d.get("uniqueDisplayName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.password_md5_sum is not None:
            out["PasswordMD5Sum"] = self.password_md5_sum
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
        if self.reach_minimum_age is not None:
            out["reachMinimumAge"] = self.reach_minimum_age
        if self.unique_display_name is not None:
            out["uniqueDisplayName"] = self.unique_display_name
        return out
