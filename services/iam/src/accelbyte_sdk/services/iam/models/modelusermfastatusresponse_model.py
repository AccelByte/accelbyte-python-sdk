# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelUserMFAStatusResponse:
    """Multi-factor authentication status for a user."""

    default_factor: str | None = None
    """The default MFA method the user authenticates with."""
    enabled: bool
    """Whether MFA is active for the user."""
    enabled_factors: list[str] | None = None
    """MFA methods the user has enabled."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUserMFAStatusResponse":
        return cls(
            default_factor=d.get("defaultFactor"),
            enabled=d.get("enabled"),
            enabled_factors=d.get("enabledFactors", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.default_factor is not None:
            out["defaultFactor"] = self.default_factor
        if self.enabled is not None:
            out["enabled"] = self.enabled
        if self.enabled_factors is not None:
            out["enabledFactors"] = self.enabled_factors
        return out
