# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelPlatformUserIDRequest:
    """Request containing platform user IDs to look up, with optional ID type qualifier."""

    pid_type: str | None = None
    """Type qualifier for the platform user IDs. Valid values: OCULUS_APP_USER_ID."""
    platform_user_ids: list[str]
    """Max length is 100, min length is 1"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelPlatformUserIDRequest":
        return cls(
            pid_type=d.get("pidType"),
            platform_user_ids=d.get("platformUserIds", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.pid_type is not None:
            out["pidType"] = self.pid_type
        if self.platform_user_ids is not None:
            out["platformUserIds"] = self.platform_user_ids
        return out
