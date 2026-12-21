# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PlatformSubscribeRequest:
    """Request to subscribe a user to a platform subscription."""

    grant_days: int
    """Number of days to grant for this subscription."""
    item_id: str
    """Subscription item id"""
    language: str | None = None
    """Language tag for the subscription, for example en or en-US."""
    reason: str | None = None
    """Subscribe reason"""
    region: str | None = None
    """ISO country code for the user's region."""
    source: str | None = None
    """Source of the subscription grant."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PlatformSubscribeRequest":
        return cls(
            grant_days=d.get("grantDays"),
            item_id=d.get("itemId"),
            language=d.get("language"),
            reason=d.get("reason"),
            region=d.get("region"),
            source=d.get("source"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.grant_days is not None:
            out["grantDays"] = self.grant_days
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.language is not None:
            out["language"] = self.language
        if self.reason is not None:
            out["reason"] = self.reason
        if self.region is not None:
            out["region"] = self.region
        if self.source is not None:
            out["source"] = self.source
        return out
