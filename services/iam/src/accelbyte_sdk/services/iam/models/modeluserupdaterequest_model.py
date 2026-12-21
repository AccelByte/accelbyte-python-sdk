# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelUserUpdateRequest:
    """Fields available for updating a user profile (v3)."""

    avatar_url: str | None = None
    """URL of the user's avatar image."""
    country: str | None = None
    """ISO 3166-1 alpha-2 country code for the user's account."""
    date_of_birth: str | None = None
    """User's date of birth. Format: ISO 8601 (RFC 3339)."""
    display_name: str | None = None
    """User's display name."""
    language_tag: str | None = None
    """BCP 47 language tag representing the preferred language."""
    skip_login_queue: bool | None = None
    """Whether the user bypasses the login queue."""
    tags: list[str] | None = None
    """List of tags for the account. Between 0 and 5 tags."""
    unique_display_name: str | None = None
    """User's unique display name."""
    user_name: str | None = None
    """User's login username."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUserUpdateRequest":
        return cls(
            avatar_url=d.get("avatarUrl"),
            country=d.get("country"),
            date_of_birth=d.get("dateOfBirth"),
            display_name=d.get("displayName"),
            language_tag=d.get("languageTag"),
            skip_login_queue=d.get("skipLoginQueue"),
            tags=d.get("tags", []),
            unique_display_name=d.get("uniqueDisplayName"),
            user_name=d.get("userName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.avatar_url is not None:
            out["avatarUrl"] = self.avatar_url
        if self.country is not None:
            out["country"] = self.country
        if self.date_of_birth is not None:
            out["dateOfBirth"] = self.date_of_birth
        if self.display_name is not None:
            out["displayName"] = self.display_name
        if self.language_tag is not None:
            out["languageTag"] = self.language_tag
        if self.skip_login_queue is not None:
            out["skipLoginQueue"] = self.skip_login_queue
        if self.tags is not None:
            out["tags"] = self.tags
        if self.unique_display_name is not None:
            out["uniqueDisplayName"] = self.unique_display_name
        if self.user_name is not None:
            out["userName"] = self.user_name
        return out
