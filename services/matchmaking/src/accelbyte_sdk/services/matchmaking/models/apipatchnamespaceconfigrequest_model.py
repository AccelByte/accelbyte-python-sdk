# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIPatchNamespaceConfigRequest:
    """Partial update request for namespace-level matchmaking configuration."""

    cross_platform_no_current_platform: bool | None = None
    """Whether to exclude the player's current platform from cross-platform matching."""
    extra_platforms: list[str] | None = None
    """Extra platforms included alongside the login method in the cross-platform attribute."""
    match_any_common: bool | None = None
    """Whether to match players that share any common platform, rather than requiring an exact platform match."""
    platform_group: dict[str, str] | None = None
    """Mapping of platform group names to the list of platform identifiers in each group."""
    xray_max_whitelisted_user_count: int | None = None
    """Number of users whitelisted for X-Ray analytics in this namespace."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIPatchNamespaceConfigRequest":
        return cls(
            cross_platform_no_current_platform=d.get("crossPlatformNoCurrentPlatform"),
            extra_platforms=d.get("extraPlatforms", []),
            match_any_common=d.get("matchAnyCommon"),
            platform_group=d.get("platformGroup"),
            xray_max_whitelisted_user_count=d.get("xrayMaxWhitelistedUserCount"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.cross_platform_no_current_platform is not None:
            out[
                "crossPlatformNoCurrentPlatform"
            ] = self.cross_platform_no_current_platform
        if self.extra_platforms is not None:
            out["extraPlatforms"] = self.extra_platforms
        if self.match_any_common is not None:
            out["matchAnyCommon"] = self.match_any_common
        if self.platform_group is not None:
            out["platformGroup"] = self.platform_group
        if self.xray_max_whitelisted_user_count is not None:
            out["xrayMaxWhitelistedUserCount"] = self.xray_max_whitelisted_user_count
        return out
