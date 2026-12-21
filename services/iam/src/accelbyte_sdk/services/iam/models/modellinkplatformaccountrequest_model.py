# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelLinkPlatformAccountRequest:
    """Request to link a platform account to a user."""

    platform_id: str
    """Third-party platform identifier."""
    platform_user_id: str
    """User identifier on the third-party platform."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelLinkPlatformAccountRequest":
        return cls(
            platform_id=d.get("platformId"),
            platform_user_id=d.get("platformUserId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.platform_id is not None:
            out["platformId"] = self.platform_id
        if self.platform_user_id is not None:
            out["platformUserId"] = self.platform_user_id
        return out
