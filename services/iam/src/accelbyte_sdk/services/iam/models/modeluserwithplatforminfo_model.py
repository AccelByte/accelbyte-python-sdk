# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modeluserplatforminfo_model import ModelUserPlatformInfo


@dataclass(kw_only=True)
class ModelUserWithPlatformInfo:
    """User profile with linked platform account details."""

    avatar_url: str | None = None
    """URL of the user's avatar image."""
    display_name: str | None = None
    """User's display name."""
    platform_infos: list[ModelUserPlatformInfo]
    """List of linked platform account details."""
    unique_display_name: str | None = None
    """User's unique display name."""
    user_id: str
    """Unique identifier for the user."""
    username: str | None = None
    """User's login username."""
    xuid: str | None = None
    """Xbox user identifier (XUID) for linked Xbox accounts."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUserWithPlatformInfo":
        return cls(
            avatar_url=d.get("avatarUrl"),
            display_name=d.get("displayName"),
            platform_infos=[
                ModelUserPlatformInfo.from_dict(x) for x in d.get("platformInfos") or []
            ],
            unique_display_name=d.get("uniqueDisplayName"),
            user_id=d.get("userId"),
            username=d.get("username"),
            xuid=d.get("xuid"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.avatar_url is not None:
            out["avatarUrl"] = self.avatar_url
        if self.display_name is not None:
            out["displayName"] = self.display_name
        if self.platform_infos is not None:
            out["platformInfos"] = [x.to_dict() for x in self.platform_infos]
        if self.unique_display_name is not None:
            out["uniqueDisplayName"] = self.unique_display_name
        if self.user_id is not None:
            out["userId"] = self.user_id
        if self.username is not None:
            out["username"] = self.username
        if self.xuid is not None:
            out["xuid"] = self.xuid
        return out
