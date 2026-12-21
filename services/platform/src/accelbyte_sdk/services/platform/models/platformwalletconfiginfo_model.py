# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PlatformWalletConfigInfo:
    """Wallet configuration for a specific platform."""

    allowed_balance_origins: list[str]
    """Allowed balance origin, sorted list"""
    created_at: str | None = None
    """Timestamp when the configuration was created. Format: ISO 8601 (RFC 3339)."""
    id_: str | None = None
    """Unique identifier for this wallet configuration."""
    namespace: str
    """Game namespace."""
    platform: str
    """Platform identifier this configuration applies to."""
    updated_at: str | None = None
    """Timestamp when the configuration was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PlatformWalletConfigInfo":
        return cls(
            allowed_balance_origins=d.get("allowedBalanceOrigins", []),
            created_at=d.get("createdAt"),
            id_=d.get("id"),
            namespace=d.get("namespace"),
            platform=d.get("platform"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.allowed_balance_origins is not None:
            out["allowedBalanceOrigins"] = self.allowed_balance_origins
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
