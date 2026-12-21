# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class EntitlementPlatformConfigUpdate:
    """A DTO object for updating entitlement platform config API call."""

    allowed_platform_origins: list[str] | None = None
    """List of platform origins allowed for this entitlement configuration."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "EntitlementPlatformConfigUpdate":
        return cls(
            allowed_platform_origins=d.get("allowedPlatformOrigins", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.allowed_platform_origins is not None:
            out["allowedPlatformOrigins"] = self.allowed_platform_origins
        return out
