# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class DurableEntitlementRevocationConfig:
    """Configuration for revoking durable entitlements, including the revocation strategy and whether revocation applies."""

    enabled: bool | None = None
    """Will do revocation if enabled, otherwise will skip do revocation."""
    strategy: str | None = None
    """Durable entitlement revocation strategy"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DurableEntitlementRevocationConfig":
        return cls(
            enabled=d.get("enabled"),
            strategy=d.get("strategy"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.enabled is not None:
            out["enabled"] = self.enabled
        if self.strategy is not None:
            out["strategy"] = self.strategy
        return out
