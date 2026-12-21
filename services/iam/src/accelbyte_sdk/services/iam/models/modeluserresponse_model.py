# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modeluseractivebanresponse_model import ModelUserActiveBanResponse
from .accountcommonnamespacerole_model import AccountcommonNamespaceRole
from .modeluserpermissionsresponse_model import ModelUserPermissionsResponse
from .modeluserplatforminfo_model import ModelUserPlatformInfo
from .modeltagdetail_model import ModelTagDetail


@dataclass(kw_only=True)
class ModelUserResponse:
    """User account details including identity, profile, contact info, linked platforms, and role assignments (v3)."""

    auth_type: str
    """Authentication type used for the account."""
    avatar_url: str | None = None
    """URL of the user's avatar image."""
    bans: list[ModelUserActiveBanResponse]
    """List of active ban records for the user."""
    country: str
    """ISO 3166-1 alpha-2 country code for the user's account."""
    created_at: str
    """User account creation timestamp, in ISO 8601 (RFC 3339) format."""
    date_of_birth: str | None = None
    """User's date of birth. Format: ISO 8601 (RFC 3339)."""
    deletion_date: str | None = None
    """Scheduled deletion date if the account has a pending deletion request. Format: ISO 8601 (RFC 3339)."""
    deletion_status: bool
    """Whether the account is pending deletion."""
    display_name: str
    """User's display name."""
    email_address: str
    """User's primary email address."""
    email_verified: bool
    """Whether the user has verified their email address."""
    enabled: bool
    """Whether the account is active and able to log in."""
    last_date_of_birth_changed_time: str
    """Timestamp when the date of birth was last changed. Format: ISO 8601 (RFC 3339)."""
    last_enabled_changed_time: str
    """Timestamp when the account enabled status was last changed. Format: ISO 8601 (RFC 3339)."""
    namespace: str
    """Namespace the user account belongs to."""
    namespace_roles: list[AccountcommonNamespaceRole]
    """List of namespace-scoped roles assigned to the user."""
    new_email_address: str | None = None
    """Pending new email address awaiting verification."""
    old_email_address: str | None = None
    """Previous email address before the most recent change."""
    permissions: list[ModelUserPermissionsResponse]
    """List of explicit permissions granted to the user."""
    phone_number: str | None = None
    """User's phone number."""
    phone_verified: bool
    """Whether the user has verified their phone number."""
    platform_avatar_url: str | None = None
    """Avatar URL from the linked platform account."""
    platform_display_name: str | None = None
    """Display name from the linked platform account."""
    platform_id: str | None = None
    """Third-party platform identifier."""
    platform_infos: list[ModelUserPlatformInfo] | None = None
    """List of linked platform account details."""
    platform_user_id: str | None = None
    """User identifier on the third-party platform."""
    roles: list[str]
    """List of IAM role IDs assigned to the user."""
    skip_login_queue: bool | None = None
    """Whether the user bypasses the login queue."""
    tags: list[ModelTagDetail] | None = None
    """List of tags associated with the user account."""
    test_account: bool | None = None
    """Whether the account is marked as a test account."""
    unique_display_name: str | None = None
    """User's unique display name."""
    user_id: str
    """Unique identifier for the user."""
    user_name: str | None = None
    """User's login username."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUserResponse":
        return cls(
            auth_type=d.get("authType"),
            avatar_url=d.get("avatarUrl"),
            bans=[ModelUserActiveBanResponse.from_dict(x) for x in d.get("bans") or []],
            country=d.get("country"),
            created_at=d.get("createdAt"),
            date_of_birth=d.get("dateOfBirth"),
            deletion_date=d.get("deletionDate"),
            deletion_status=d.get("deletionStatus"),
            display_name=d.get("displayName"),
            email_address=d.get("emailAddress"),
            email_verified=d.get("emailVerified"),
            enabled=d.get("enabled"),
            last_date_of_birth_changed_time=d.get("lastDateOfBirthChangedTime"),
            last_enabled_changed_time=d.get("lastEnabledChangedTime"),
            namespace=d.get("namespace"),
            namespace_roles=[
                AccountcommonNamespaceRole.from_dict(x)
                for x in d.get("namespaceRoles") or []
            ],
            new_email_address=d.get("newEmailAddress"),
            old_email_address=d.get("oldEmailAddress"),
            permissions=[
                ModelUserPermissionsResponse.from_dict(x)
                for x in d.get("permissions") or []
            ],
            phone_number=d.get("phoneNumber"),
            phone_verified=d.get("phoneVerified"),
            platform_avatar_url=d.get("platformAvatarUrl"),
            platform_display_name=d.get("platformDisplayName"),
            platform_id=d.get("platformId"),
            platform_infos=[
                ModelUserPlatformInfo.from_dict(x) for x in d.get("platformInfos") or []
            ],
            platform_user_id=d.get("platformUserId"),
            roles=d.get("roles", []),
            skip_login_queue=d.get("skipLoginQueue"),
            tags=[ModelTagDetail.from_dict(x) for x in d.get("tags") or []],
            test_account=d.get("testAccount"),
            unique_display_name=d.get("uniqueDisplayName"),
            user_id=d.get("userId"),
            user_name=d.get("userName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.auth_type is not None:
            out["authType"] = self.auth_type
        if self.avatar_url is not None:
            out["avatarUrl"] = self.avatar_url
        if self.bans is not None:
            out["bans"] = [x.to_dict() for x in self.bans]
        if self.country is not None:
            out["country"] = self.country
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.date_of_birth is not None:
            out["dateOfBirth"] = self.date_of_birth
        if self.deletion_date is not None:
            out["deletionDate"] = self.deletion_date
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
        if self.namespace_roles is not None:
            out["namespaceRoles"] = [x.to_dict() for x in self.namespace_roles]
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
        if self.platform_avatar_url is not None:
            out["platformAvatarUrl"] = self.platform_avatar_url
        if self.platform_display_name is not None:
            out["platformDisplayName"] = self.platform_display_name
        if self.platform_id is not None:
            out["platformId"] = self.platform_id
        if self.platform_infos is not None:
            out["platformInfos"] = [x.to_dict() for x in self.platform_infos]
        if self.platform_user_id is not None:
            out["platformUserId"] = self.platform_user_id
        if self.roles is not None:
            out["roles"] = self.roles
        if self.skip_login_queue is not None:
            out["skipLoginQueue"] = self.skip_login_queue
        if self.tags is not None:
            out["tags"] = [x.to_dict() for x in self.tags]
        if self.test_account is not None:
            out["testAccount"] = self.test_account
        if self.unique_display_name is not None:
            out["uniqueDisplayName"] = self.unique_display_name
        if self.user_id is not None:
            out["userId"] = self.user_id
        if self.user_name is not None:
            out["userName"] = self.user_name
        return out
