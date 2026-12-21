# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class UserProfileAdmin:
    """A DTO object for updating user profile API call."""

    avatar_large_url: str | None = None
    """URL of the user's large avatar image. Must be a valid OWASP-compliant URL."""
    avatar_small_url: str | None = None
    """URL of the user's small avatar image. Must be a valid OWASP-compliant URL."""
    avatar_url: str | None = None
    """URL of the user's avatar image. Must be a valid OWASP-compliant URL."""
    custom_attributes: dict[str, Any] | None = None
    """Freeform custom attributes for the user profile as a JSON object."""
    date_of_birth: str | None = None
    """Date of birth, allowed format: yyyy-MM-dd, valid date range from 1905-01-01 until present"""
    first_name: str | None = None
    """Deprecated"""
    language: str | None = None
    """Preferred language in BCP 47 format, e.g. `en` or `en-US`. Supports RFC 5646 and IETF language tags."""
    last_name: str | None = None
    """Deprecated"""
    private_custom_attributes: dict[str, Any] | None = None
    """Private custom attributes visible only to the user and admins, as a JSON object."""
    status: str | None = None
    """Profile status. Valid values: `ACTIVE`, `INACTIVE`."""
    time_zone: str | None = None
    """Time zone, allowed IANA time zone, e.g.Asia/Shanghai"""
    zip_code: str | None = None
    """User's postal zip code."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "UserProfileAdmin":
        return cls(
            avatar_large_url=d.get("avatarLargeUrl"),
            avatar_small_url=d.get("avatarSmallUrl"),
            avatar_url=d.get("avatarUrl"),
            custom_attributes=d.get("customAttributes"),
            date_of_birth=d.get("dateOfBirth"),
            first_name=d.get("firstName"),
            language=d.get("language"),
            last_name=d.get("lastName"),
            private_custom_attributes=d.get("privateCustomAttributes"),
            status=d.get("status"),
            time_zone=d.get("timeZone"),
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
        if self.private_custom_attributes is not None:
            out["privateCustomAttributes"] = self.private_custom_attributes
        if self.status is not None:
            out["status"] = self.status
        if self.time_zone is not None:
            out["timeZone"] = self.time_zone
        if self.zip_code is not None:
            out["zipCode"] = self.zip_code
        return out
