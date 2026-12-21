# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelEnabledFactorsResponse:
    """Two-factor authentication configuration for a user."""

    default: str
    """Default MFA factor to use when the user has not selected a factor."""
    enabled: list[str]
    """List of MFA factors currently enabled for the user."""
    remaining_backup_code_count: int | None = None
    """Number of unused backup codes remaining."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelEnabledFactorsResponse":
        return cls(
            default=d.get("default"),
            enabled=d.get("enabled", []),
            remaining_backup_code_count=d.get("remainingBackupCodeCount"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.default is not None:
            out["default"] = self.default
        if self.enabled is not None:
            out["enabled"] = self.enabled
        if self.remaining_backup_code_count is not None:
            out["remainingBackupCodeCount"] = self.remaining_backup_code_count
        return out
