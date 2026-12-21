# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsuserplatforminfo_model import ModelsUserPlatformInfo


@dataclass(kw_only=True)
class ApimodelsPlayerAttributesResponseBody:
    """Player session attributes including platform and cross-play settings."""

    crossplay_enabled: bool
    """Whether cross-platform play is active for this player. Defaults to false."""
    current_platform: str
    """The player's current active platform."""
    data: dict[str, Any]
    """Extra player attribute data."""
    platforms: list[ModelsUserPlatformInfo]
    """List of platforms the player is active on."""
    roles: list[str]
    """List of roles assigned to the player."""
    user_id: str
    """AccelByte user ID of the player."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsPlayerAttributesResponseBody":
        return cls(
            crossplay_enabled=d.get("crossplayEnabled"),
            current_platform=d.get("currentPlatform"),
            data=d.get("data"),
            platforms=[
                ModelsUserPlatformInfo.from_dict(x) for x in d.get("platforms") or []
            ],
            roles=d.get("roles", []),
            user_id=d.get("userID"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.crossplay_enabled is not None:
            out["crossplayEnabled"] = self.crossplay_enabled
        if self.current_platform is not None:
            out["currentPlatform"] = self.current_platform
        if self.data is not None:
            out["data"] = self.data
        if self.platforms is not None:
            out["platforms"] = [x.to_dict() for x in self.platforms]
        if self.roles is not None:
            out["roles"] = self.roles
        if self.user_id is not None:
            out["userID"] = self.user_id
        return out
