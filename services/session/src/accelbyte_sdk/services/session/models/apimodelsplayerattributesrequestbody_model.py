# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsuserplatforminfo_model import ModelsUserPlatformInfo


@dataclass(kw_only=True)
class ApimodelsPlayerAttributesRequestBody:
    """Request to store or update a player's session attributes."""

    crossplay_enabled: bool
    """Whether cross-platform play is active for this player. Defaults to false."""
    current_platform: str
    """The player's current active platform."""
    data: dict[str, Any]
    """The parameter is optional"""
    platforms: list[ModelsUserPlatformInfo]
    """The parameter is optional and the system populates it automatically. You can pass an empty array if needed."""
    roles: list[str] | None = None
    """List of roles assigned to the player."""
    simultaneous_platform: str
    """The parameter is optional and the system populates it automatically. You can pass an empty string if needed."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsPlayerAttributesRequestBody":
        return cls(
            crossplay_enabled=d.get("crossplayEnabled"),
            current_platform=d.get("currentPlatform"),
            data=d.get("data"),
            platforms=[
                ModelsUserPlatformInfo.from_dict(x) for x in d.get("platforms") or []
            ],
            roles=d.get("roles", []),
            simultaneous_platform=d.get("simultaneousPlatform"),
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
        if self.simultaneous_platform is not None:
            out["simultaneousPlatform"] = self.simultaneous_platform
        return out
