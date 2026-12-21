# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelNativeSessionMember:
    """Native platform session member information."""

    platform_id: str
    """Platform identifier for the member's gaming platform."""
    platform_user_id: str
    """Platform-specific user ID for the member."""
    user_id: str
    """AccelByte user ID of the session member."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelNativeSessionMember":
        return cls(
            platform_id=d.get("platformID"),
            platform_user_id=d.get("platformUserID"),
            user_id=d.get("userID"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.platform_id is not None:
            out["platformID"] = self.platform_id
        if self.platform_user_id is not None:
            out["platformUserID"] = self.platform_user_id
        if self.user_id is not None:
            out["userID"] = self.user_id
        return out
