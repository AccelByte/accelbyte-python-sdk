# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class UserProfileCreate:
    """A DTO object for creating user profile API call."""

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
    time_zone: str | None = None
    """Time zone, allowed IANA time zone, e.g.Asia/Shanghai"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "UserProfileCreate":
        return cls(
            avatar_large_url=d.get("avatarLargeUrl"),
            avatar_small_url=d.get("avatarSmallUrl"),
            avatar_url=d.get("avatarUrl"),
            custom_attributes=d.get("customAttributes"),
            date_of_birth=d.get("dateOfBirth"),
            first_name=d.get("firstName"),
            language=d.get("language"),
            last_name=d.get("lastName"),
            time_zone=d.get("timeZone"),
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
        if self.time_zone is not None:
            out["timeZone"] = self.time_zone
        return out
