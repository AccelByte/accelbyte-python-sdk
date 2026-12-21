# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsPlayerPlatform:
    """Player platform information including their current platform and cross-play status."""

    crossplay_enabled: bool | None = None
    """Whether cross-platform play is active for this player. Defaults to false."""
    current_platform: str
    """The player's current active platform."""
    user_id: str
    """AccelByte user ID of the player."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsPlayerPlatform":
        return cls(
            crossplay_enabled=d.get("crossplayEnabled"),
            current_platform=d.get("currentPlatform"),
            user_id=d.get("userID"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.crossplay_enabled is not None:
            out["crossplayEnabled"] = self.crossplay_enabled
        if self.current_platform is not None:
            out["currentPlatform"] = self.current_platform
        if self.user_id is not None:
            out["userID"] = self.user_id
        return out
