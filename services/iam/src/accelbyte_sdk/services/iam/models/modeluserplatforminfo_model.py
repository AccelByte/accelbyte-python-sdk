# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelUserPlatformInfo:
    """Platform account information linked to an AccelByte user, including display name and avatar from the third-party platform."""

    platform_avatar_url: str | None = None
    """Avatar URL from the linked platform account."""
    platform_display_name: str | None = None
    """Display name from the linked platform account."""
    platform_group: str | None = None
    """Platform group the linked account belongs to."""
    platform_id: str
    """Third-party platform identifier."""
    platform_user_id: str | None = None
    """User identifier on the third-party platform."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUserPlatformInfo":
        return cls(
            platform_avatar_url=d.get("platformAvatarUrl"),
            platform_display_name=d.get("platformDisplayName"),
            platform_group=d.get("platformGroup"),
            platform_id=d.get("platformId"),
            platform_user_id=d.get("platformUserId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.platform_avatar_url is not None:
            out["platformAvatarUrl"] = self.platform_avatar_url
        if self.platform_display_name is not None:
            out["platformDisplayName"] = self.platform_display_name
        if self.platform_group is not None:
            out["platformGroup"] = self.platform_group
        if self.platform_id is not None:
            out["platformId"] = self.platform_id
        if self.platform_user_id is not None:
            out["platformUserId"] = self.platform_user_id
        return out
