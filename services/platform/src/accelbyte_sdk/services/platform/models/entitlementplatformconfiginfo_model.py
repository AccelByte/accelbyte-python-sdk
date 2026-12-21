# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class EntitlementPlatformConfigInfo:
    """Entitlement configuration for a specific platform, including allowed origins."""

    allowed_platform_origins: list[str]
    """Allowed entitlement origins"""
    created_at: str | None = None
    """Timestamp when the configuration was created. Format: ISO 8601 (RFC 3339)."""
    id_: str | None = None
    """Unique identifier for the platform configuration."""
    namespace: str
    """Game namespace"""
    platform: str
    """Platform identifier this configuration applies to."""
    updated_at: str | None = None
    """Timestamp when the configuration was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "EntitlementPlatformConfigInfo":
        return cls(
            allowed_platform_origins=d.get("allowedPlatformOrigins", []),
            created_at=d.get("createdAt"),
            id_=d.get("id"),
            namespace=d.get("namespace"),
            platform=d.get("platform"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.allowed_platform_origins is not None:
            out["allowedPlatformOrigins"] = self.allowed_platform_origins
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.id_ is not None:
            out["id"] = self.id_
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.platform is not None:
            out["platform"] = self.platform
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
