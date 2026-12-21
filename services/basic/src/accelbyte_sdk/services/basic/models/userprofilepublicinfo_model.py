# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class UserProfilePublicInfo:
    """Publicly visible user profile data including avatar URLs and custom attributes."""

    avatar_large_url: str | None = None
    """URL of the user's large avatar image. Must conform to the OWASP URL format."""
    avatar_small_url: str | None = None
    """URL of the user's small avatar image. Must conform to the OWASP URL format."""
    avatar_url: str | None = None
    """URL of the user's avatar image. Must conform to the OWASP URL format."""
    custom_attributes: dict[str, Any] | None = None
    """Custom attributes for the user profile, stored as key-value pairs."""
    namespace: str | None = None
    """Namespace the user profile belongs to."""
    public_id: str | None = None
    """Public identifier for the user profile."""
    time_zone: str | None = None
    """User's time zone in IANA format, e.g. Asia/Shanghai."""
    user_id: str | None = None
    """AccelByte user ID."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "UserProfilePublicInfo":
        return cls(
            avatar_large_url=d.get("avatarLargeUrl"),
            avatar_small_url=d.get("avatarSmallUrl"),
            avatar_url=d.get("avatarUrl"),
            custom_attributes=d.get("customAttributes"),
            namespace=d.get("namespace"),
            public_id=d.get("publicId"),
            time_zone=d.get("timeZone"),
            user_id=d.get("userId"),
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
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.public_id is not None:
            out["publicId"] = self.public_id
        if self.time_zone is not None:
            out["timeZone"] = self.time_zone
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
