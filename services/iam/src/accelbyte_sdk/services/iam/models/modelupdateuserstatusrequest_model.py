# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelUpdateUserStatusRequest:
    """Request to enable or disable a user account."""

    enabled: bool
    """Whether the account should be active and able to log in."""
    reason: str | None = None
    """Reason for changing the account status."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUpdateUserStatusRequest":
        return cls(
            enabled=d.get("enabled"),
            reason=d.get("reason"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.enabled is not None:
            out["enabled"] = self.enabled
        if self.reason is not None:
            out["reason"] = self.reason
        return out
