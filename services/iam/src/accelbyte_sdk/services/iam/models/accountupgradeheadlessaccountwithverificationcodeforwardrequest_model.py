# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .legalacceptedpoliciesrequest_model import LegalAcceptedPoliciesRequest


@dataclass(kw_only=True)
class AccountUpgradeHeadlessAccountWithVerificationCodeForwardRequest:
    """Request body for upgrading a headless account with email verification using a forward redirect."""

    accepted_policies: list[LegalAcceptedPoliciesRequest] | None = None
    """List of policies the user has agreed to."""
    client_id: str | None = None
    """OAuth client ID of the login website. Optional, only used to redirect to the login website of the client's studio when the upgrade code is not found or expired."""
    code: str
    """Email verification code."""
    country: str | None = None
    """Country code. Format: ISO 3166-1 alpha-2."""
    date_of_birth: str | None = None
    """Date of birth. Format: YYYY-MM-DD."""
    display_name: str | None = None
    """Display name shown to other users."""
    email_address: str
    """Email address to link to the account."""
    password: str
    """Password for the upgraded account."""
    reach_minimum_age: bool | None = None
    """Whether the user has confirmed they meet the age requirement."""
    unique_display_name: str | None = None
    """Unique display name distinct across the namespace."""
    username: str
    """Login username for the upgraded account."""
    validate_only: bool | None = None
    """When true, validates the request without performing the upgrade."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "AccountUpgradeHeadlessAccountWithVerificationCodeForwardRequest":
        return cls(
            accepted_policies=[
                LegalAcceptedPoliciesRequest.from_dict(x)
                for x in d.get("acceptedPolicies") or []
            ],
            client_id=d.get("clientId"),
            code=d.get("code"),
            country=d.get("country"),
            date_of_birth=d.get("dateOfBirth"),
            display_name=d.get("displayName"),
            email_address=d.get("emailAddress"),
            password=d.get("password"),
            reach_minimum_age=d.get("reachMinimumAge"),
            unique_display_name=d.get("uniqueDisplayName"),
            username=d.get("username"),
            validate_only=d.get("validateOnly"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.accepted_policies is not None:
            out["acceptedPolicies"] = [x.to_dict() for x in self.accepted_policies]
        if self.client_id is not None:
            out["clientId"] = self.client_id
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
        if self.username is not None:
            out["username"] = self.username
        if self.validate_only is not None:
            out["validateOnly"] = self.validate_only
        return out
