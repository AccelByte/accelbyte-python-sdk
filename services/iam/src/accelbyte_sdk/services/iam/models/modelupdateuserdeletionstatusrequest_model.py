# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelUpdateUserDeletionStatusRequest:
    """Request to update the deletion status of a user account."""

    deletion_date: int | None = None
    """Unix timestamp for the scheduled account deletion."""
    enabled: bool
    """Whether account deletion has been scheduled."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUpdateUserDeletionStatusRequest":
        return cls(
            deletion_date=d.get("deletionDate"),
            enabled=d.get("enabled"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.deletion_date is not None:
            out["deletionDate"] = self.deletion_date
        if self.enabled is not None:
            out["enabled"] = self.enabled
        return out
