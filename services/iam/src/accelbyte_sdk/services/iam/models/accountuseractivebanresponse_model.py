# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AccountUserActiveBanResponse:
    """Active ban record for a user account, including the ban type and duration."""

    ban: str
    """Active ban type for the user."""
    ban_id: str
    """Unique identifier for the ban record."""
    end_date: str
    """Timestamp when the ban expires. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountUserActiveBanResponse":
        return cls(
            ban=d.get("ban"),
            ban_id=d.get("banId"),
            end_date=d.get("endDate"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.ban is not None:
            out["ban"] = self.ban
        if self.ban_id is not None:
            out["banId"] = self.ban_id
        if self.end_date is not None:
            out["endDate"] = self.end_date
        return out
