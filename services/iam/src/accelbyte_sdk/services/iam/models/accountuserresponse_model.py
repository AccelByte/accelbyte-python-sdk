# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountuseractivebanresponse_model import AccountUserActiveBanResponse
from .accountuserpermissionsresponse_model import AccountUserPermissionsResponse


@dataclass(kw_only=True)
class AccountUserResponse:
    """User account details."""

    auth_type: str
    """Authentication method used for this account."""
    bans: list[AccountUserActiveBanResponse]
    """List of active bans on this account."""
    country: str
    """Country code for the user. Format: ISO 3166-1 alpha-2."""
    created_at: str
    """Account creation timestamp, in ISO 8601 (RFC 3339) format."""
    date_of_birth: str
    """Date of birth. Format: YYYY-MM-DD."""
    deletion_status: bool
    """Whether the account is pending deletion."""
    display_name: str
    """Display name shown to other users."""
    email_address: str
    """Email address associated with the account."""
    email_verified: bool
    """Whether the user has verified their email address."""
    enabled: bool
    """Whether the account is active."""
    last_date_of_birth_changed_time: str
    """Timestamp when the date of birth was last updated. Format: ISO 8601 (RFC 3339)."""
    last_enabled_changed_time: str
    """Timestamp when the account enabled status was last changed. Format: ISO 8601 (RFC 3339)."""
    namespace: str
    """Namespace the account belongs to."""
    new_email_address: str | None = None
    """New email address pending verification."""
    old_email_address: str
    """Previous email address before the update."""
    permissions: list[AccountUserPermissionsResponse]
    """List of permissions assigned to the user."""
    phone_number: str | None = None
    """Phone number associated with the account."""
    phone_verified: bool
    """Whether the user has verified their phone number."""
    platform_id: str | None = None
    """Third-party platform identifier."""
    platform_user_id: str | None = None
    """User identifier on the third-party platform."""
    roles: list[str]
    """List of roles assigned to the user."""
    unique_display_name: str | None = None
    """Unique display name that is distinct across the namespace."""
    user_id: str
    """Unique identifier for the user."""
    username: str | None = None
    """Login username for the account."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountUserResponse":
        return cls(
            auth_type=d.get("authType"),
            bans=[
                AccountUserActiveBanResponse.from_dict(x) for x in d.get("bans") or []
            ],
            country=d.get("country"),
            created_at=d.get("createdAt"),
            date_of_birth=d.get("dateOfBirth"),
            deletion_status=d.get("deletionStatus"),
            display_name=d.get("displayName"),
            email_address=d.get("emailAddress"),
            email_verified=d.get("emailVerified"),
            enabled=d.get("enabled"),
            last_date_of_birth_changed_time=d.get("lastDateOfBirthChangedTime"),
            last_enabled_changed_time=d.get("lastEnabledChangedTime"),
            namespace=d.get("namespace"),
            new_email_address=d.get("newEmailAddress"),
            old_email_address=d.get("oldEmailAddress"),
            permissions=[
                AccountUserPermissionsResponse.from_dict(x)
                for x in d.get("permissions") or []
            ],
            phone_number=d.get("phoneNumber"),
            phone_verified=d.get("phoneVerified"),
            platform_id=d.get("platformId"),
            platform_user_id=d.get("platformUserId"),
            roles=d.get("roles", []),
            unique_display_name=d.get("uniqueDisplayName"),
            user_id=d.get("userId"),
            username=d.get("username"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.auth_type is not None:
            out["authType"] = self.auth_type
        if self.bans is not None:
            out["bans"] = [x.to_dict() for x in self.bans]
        if self.country is not None:
            out["country"] = self.country
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.date_of_birth is not None:
            out["dateOfBirth"] = self.date_of_birth
        if self.deletion_status is not None:
            out["deletionStatus"] = self.deletion_status
        if self.display_name is not None:
            out["displayName"] = self.display_name
        if self.email_address is not None:
            out["emailAddress"] = self.email_address
        if self.email_verified is not None:
            out["emailVerified"] = self.email_verified
        if self.enabled is not None:
            out["enabled"] = self.enabled
        if self.last_date_of_birth_changed_time is not None:
            out["lastDateOfBirthChangedTime"] = self.last_date_of_birth_changed_time
        if self.last_enabled_changed_time is not None:
            out["lastEnabledChangedTime"] = self.last_enabled_changed_time
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.new_email_address is not None:
            out["newEmailAddress"] = self.new_email_address
        if self.old_email_address is not None:
            out["oldEmailAddress"] = self.old_email_address
        if self.permissions is not None:
            out["permissions"] = [x.to_dict() for x in self.permissions]
        if self.phone_number is not None:
            out["phoneNumber"] = self.phone_number
        if self.phone_verified is not None:
            out["phoneVerified"] = self.phone_verified
        if self.platform_id is not None:
            out["platformId"] = self.platform_id
        if self.platform_user_id is not None:
            out["platformUserId"] = self.platform_user_id
        if self.roles is not None:
            out["roles"] = self.roles
        if self.unique_display_name is not None:
            out["uniqueDisplayName"] = self.unique_display_name
        if self.user_id is not None:
            out["userId"] = self.user_id
        if self.username is not None:
            out["username"] = self.username
        return out
