# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelUserPlatformInfo:
    """Platform information for a user on a third-party platform."""

    platform_display_name: str
    """Display name of the user on the platform."""
    platform_name: str
    """Name of the third-party platform."""
    platform_user_id: str
    """User identifier on the third-party platform."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUserPlatformInfo":
        return cls(
            platform_display_name=d.get("platformDisplayName"),
            platform_name=d.get("platformName"),
            platform_user_id=d.get("platformUserId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.platform_display_name is not None:
            out["platformDisplayName"] = self.platform_display_name
        if self.platform_name is not None:
            out["platformName"] = self.platform_name
        if self.platform_user_id is not None:
            out["platformUserId"] = self.platform_user_id
        return out
