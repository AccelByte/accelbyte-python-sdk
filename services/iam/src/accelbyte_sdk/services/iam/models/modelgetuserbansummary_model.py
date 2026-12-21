# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modeluserbanwithstatus_model import ModelUserBanWithStatus


@dataclass(kw_only=True)
class ModelGetUserBanSummary:
    """Summary of active and inactive bans for a user."""

    active_count: int
    """Number of active bans."""
    data: list[ModelUserBanWithStatus]
    """List of ban records."""
    inactive_count: int
    """Number of inactive bans."""
    total_count: int
    """Total number of bans."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelGetUserBanSummary":
        return cls(
            active_count=d.get("activeCount"),
            data=[ModelUserBanWithStatus.from_dict(x) for x in d.get("data") or []],
            inactive_count=d.get("inactiveCount"),
            total_count=d.get("totalCount"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.active_count is not None:
            out["activeCount"] = self.active_count
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        if self.inactive_count is not None:
            out["inactiveCount"] = self.inactive_count
        if self.total_count is not None:
            out["totalCount"] = self.total_count
        return out
