# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AccountcommonPlatformLinkingHistory:
    """Historical record of a platform account link or unlink event."""

    platform_display_name: str
    """Human-readable name of the platform."""
    platform_id: str
    """Third-party platform identifier."""
    platform_user_id: str
    """User identifier on the third-party platform."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonPlatformLinkingHistory":
        return cls(
            platform_display_name=d.get("platformDisplayName"),
            platform_id=d.get("platformID"),
            platform_user_id=d.get("platformUserID"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.platform_display_name is not None:
            out["platformDisplayName"] = self.platform_display_name
        if self.platform_id is not None:
            out["platformID"] = self.platform_id
        if self.platform_user_id is not None:
            out["platformUserID"] = self.platform_user_id
        return out
