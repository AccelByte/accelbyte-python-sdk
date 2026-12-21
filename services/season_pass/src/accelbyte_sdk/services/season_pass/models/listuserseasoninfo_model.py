# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .seasonsummary_model import SeasonSummary


@dataclass(kw_only=True)
class ListUserSeasonInfo:
    """A DTO object for listing user season data."""

    cleared: bool
    """Whether cleared all tiers"""
    current_tier_index: int
    """Current tier index, zero based"""
    enrolled_at: str
    """Enroll date time"""
    id_: str
    """Unique identifier for the user season enrollment record."""
    last_tier_index: int
    """Last tier index, zero based"""
    namespace: str
    """Namespace the enrollment belongs to."""
    season: SeasonSummary | None = None
    """Season summary"""
    season_id: str
    """Unique identifier of the season where the user participates."""
    user_id: str
    """Unique identifier of the user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ListUserSeasonInfo":
        return cls(
            cleared=d.get("cleared"),
            current_tier_index=d.get("currentTierIndex"),
            enrolled_at=d.get("enrolledAt"),
            id_=d.get("id"),
            last_tier_index=d.get("lastTierIndex"),
            namespace=d.get("namespace"),
            season=SeasonSummary.from_dict(d["season"]) if d.get("season") else None,
            season_id=d.get("seasonId"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.cleared is not None:
            out["cleared"] = self.cleared
        if self.current_tier_index is not None:
            out["currentTierIndex"] = self.current_tier_index
        if self.enrolled_at is not None:
            out["enrolledAt"] = self.enrolled_at
        if self.id_ is not None:
            out["id"] = self.id_
        if self.last_tier_index is not None:
            out["lastTierIndex"] = self.last_tier_index
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.season is not None:
            out["season"] = self.season.to_dict()
        if self.season_id is not None:
            out["seasonId"] = self.season_id
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
