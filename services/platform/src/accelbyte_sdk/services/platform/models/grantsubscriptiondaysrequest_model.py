# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class GrantSubscriptionDaysRequest:
    """Request to grant additional days to an active subscription."""

    grant_days: int
    """Number of days to add to the subscription."""
    reason: str | None = None
    """Grant reason"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "GrantSubscriptionDaysRequest":
        return cls(
            grant_days=d.get("grantDays"),
            reason=d.get("reason"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.grant_days is not None:
            out["grantDays"] = self.grant_days
        if self.reason is not None:
            out["reason"] = self.reason
        return out
