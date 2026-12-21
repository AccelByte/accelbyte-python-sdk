# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class UserProfileInfo:
    """User profile information including avatar URLs, personal details, custom attributes, and status."""

    avatar_large_url: str | None = None
    """URL of the user's large avatar image."""
    avatar_small_url: str | None = None
    """URL of the user's small avatar image."""
    avatar_url: str | None = None
    """URL of the user's avatar image."""
    custom_attributes: dict[str, Any] | None = None
    """Freeform custom attributes for the user profile as a JSON object."""
    date_of_birth: str | None = None
    """User's date of birth in `YYYY-MM-DD` format."""
    first_name: str | None = None
    """Deprecated"""
    language: str | None = None
    """User's preferred language in BCP 47 format, e.g. `en` or `en-US`."""
    last_name: str | None = None
    """Deprecated"""
    namespace: str | None = None
    """Namespace the user profile belongs to."""
    public_id: str | None = None
    """Publicly shareable identifier for the user profile."""
    status: str | None = None
    """Profile status. Valid values: `ACTIVE`, `INACTIVE`."""
    time_zone: str | None = None
    """User's preferred time zone in IANA format, e.g. `Asia/Shanghai`."""
    user_id: str | None = None
    """AccelByte user ID."""
    zip_code: str | None = None
    """User's postal zip code."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "UserProfileInfo":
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
