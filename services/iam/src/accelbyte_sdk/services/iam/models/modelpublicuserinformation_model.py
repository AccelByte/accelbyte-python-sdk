# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modeluserplatforminfo_model import ModelUserPlatformInfo


@dataclass(kw_only=True)
class ModelPublicUserInformation:
    """Public profile information for a user."""

    created_at: str
    """Account creation timestamp, in ISO 8601 (RFC 3339) format."""
    display_name: str
    """Display name shown in the UI and friend lists."""
    namespace: str
    """Namespace the user belongs to."""
    unique_display_name: str | None = None
    """Unique display name that distinguishes the user from others with the same display name."""
    user_id: str
    """AccelByte user ID."""
    user_name: str
    """Login username for the user."""
    user_platform_infos: list[ModelUserPlatformInfo] | None = None
    """Platform accounts linked to this user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelPublicUserInformation":
        return cls(
            created_at=d.get("createdAt"),
            display_name=d.get("displayName"),
            namespace=d.get("namespace"),
            unique_display_name=d.get("uniqueDisplayName"),
            user_id=d.get("userId"),
            user_name=d.get("userName"),
            user_platform_infos=[
                ModelUserPlatformInfo.from_dict(x)
                for x in d.get("userPlatformInfos") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.display_name is not None:
            out["displayName"] = self.display_name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.unique_display_name is not None:
            out["uniqueDisplayName"] = self.unique_display_name
        if self.user_id is not None:
            out["userId"] = self.user_id
        if self.user_name is not None:
            out["userName"] = self.user_name
        if self.user_platform_infos is not None:
            out["userPlatformInfos"] = [x.to_dict() for x in self.user_platform_infos]
        return out
