# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class UserProfilePrivateInfo:
    """Private user profile data including personal details, custom attributes, and account status."""

    avatar_large_url: str | None = None
    """URL of the user's large avatar image. Must conform to the OWASP URL format."""
    avatar_small_url: str | None = None
    """URL of the user's small avatar image. Must conform to the OWASP URL format."""
    avatar_url: str | None = None
    """URL of the user's avatar image. Must conform to the OWASP URL format."""
    custom_attributes: dict[str, Any] | None = None
    """Custom attributes for the user profile, stored as key-value pairs."""
    date_of_birth: str | None = None
    """User's date of birth. Format: yyyy-MM-dd. Valid range: 1905-01-01 to the current date."""
    first_name: str | None = None
    """Deprecated"""
    language: str | None = None
    """User's preferred language. Allowed format: en, en-US. Must conform to RFC 5646 and IETF language tag conventions."""
    last_name: str | None = None
    """Deprecated"""
    namespace: str | None = None
    """Namespace the user profile belongs to."""
    private_custom_attributes: dict[str, Any] | None = None
    """Private custom attributes visible only to the user, stored as key-value pairs."""
    public_id: str | None = None
    """Public identifier for the user profile."""
    status: str | None = None
    """Account status of the user profile. Valid values: ACTIVE, INACTIVE."""
    time_zone: str | None = None
    """User's time zone in IANA format, e.g. Asia/Shanghai."""
    user_id: str | None = None
    """AccelByte user ID."""
    zip_code: str | None = None
    """User's postal ZIP code."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "UserProfilePrivateInfo":
        return cls(
            avatar_large_url=d.get("avatarLargeUrl"),
            avatar_small_url=d.get("avatarSmallUrl"),
            avatar_url=d.get("avatarUrl"),
            custom_attributes=d.get("customAttributes"),
            date_of_birth=d.get("dateOfBirth"),
            first_name=d.get("firstName"),
            language=d.get("language"),
            last_name=d.get("lastName"),
            namespace=d.get("namespace"),
            private_custom_attributes=d.get("privateCustomAttributes"),
            public_id=d.get("publicId"),
            status=d.get("status"),
            time_zone=d.get("timeZone"),
            user_id=d.get("userId"),
            zip_code=d.get("zipCode"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.avatar_large_url is not None:
            out["avatarLargeUrl"] = self.avatar_large_url
        if self.avatar_small_url is not None:
            out["avatarSmallUrl"] = self.avatar_small_url
        if self.avatar_url is not None:
            out["avatarUrl"] = self.avatar_url
        if self.custom_attributes is not None:
            out["customAttributes"] = self.custom_attributes
        if self.date_of_birth is not None:
            out["dateOfBirth"] = self.date_of_birth
        if self.first_name is not None:
            out["firstName"] = self.first_name
        if self.language is not None:
            out["language"] = self.language
        if self.last_name is not None:
            out["lastName"] = self.last_name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.private_custom_attributes is not None:
            out["privateCustomAttributes"] = self.private_custom_attributes
        if self.public_id is not None:
            out["publicId"] = self.public_id
        if self.status is not None:
            out["status"] = self.status
        if self.time_zone is not None:
            out["timeZone"] = self.time_zone
        if self.user_id is not None:
            out["userId"] = self.user_id
        if self.zip_code is not None:
            out["zipCode"] = self.zip_code
        return out
