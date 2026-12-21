# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modeluserplatforminfo_model import ModelUserPlatformInfo


@dataclass(kw_only=True)
class ModelUserPlatformInfos:
    """User profile and linked platform account information, including display name, avatar, and per-platform details."""

    avatar_url: str | None = None
    """User's avatar URL."""
    created_at: str
    """User account creation timestamp, in ISO 8601 (RFC 3339) format."""
    display_name: str | None = None
    """User's display name."""
    platform_infos: list[ModelUserPlatformInfo]
    """List of linked platform account details."""
    unique_display_name: str | None = None
    """User's unique display name."""
    user_id: str
    """Unique identifier for the user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUserPlatformInfos":
        return cls(
            avatar_url=d.get("avatarUrl"),
            created_at=d.get("createdAt"),
            display_name=d.get("displayName"),
            platform_infos=[
                ModelUserPlatformInfo.from_dict(x) for x in d.get("platformInfos") or []
            ],
            unique_display_name=d.get("uniqueDisplayName"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.avatar_url is not None:
            out["avatarUrl"] = self.avatar_url
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.display_name is not None:
            out["displayName"] = self.display_name
        if self.platform_infos is not None:
            out["platformInfos"] = [x.to_dict() for x in self.platform_infos]
        if self.unique_display_name is not None:
            out["uniqueDisplayName"] = self.unique_display_name
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
