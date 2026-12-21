# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class UserSeasonSummary:
    """A DTO object for user season summary."""

    cleared: bool | None = None
    """Whether cleared all tiers"""
    created_at: str | None = None
    """User season enrollment creation timestamp. Format: ISO 8601 (RFC 3339)."""
    current_exp: int | None = None
    """Gained exp for current tier"""
    current_tier_index: int | None = None
    """Current tier index, zero based"""
    enrolled_at: str | None = None
    """Enroll date time"""
    enrolled_passes: list[str] | None = None
    """Pass codes the user participates in for this season."""
    id_: str | None = None
    """Unique identifier for the user season enrollment record."""
    last_tier_index: int | None = None
    """Last tier index, zero based"""
    namespace: str
    """Namespace the enrollment belongs to."""
    required_exp: int | None = None
    """Required exp for current tier"""
    season_id: str | None = None
    """Unique identifier of the season where the user participates."""
    updated_at: str | None = None
    """Timestamp when the enrollment record was last updated. Format: ISO 8601 (RFC 3339)."""
    user_id: str
    """Unique identifier of the user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "UserSeasonSummary":
        return cls(
            cleared=d.get("cleared"),
            created_at=d.get("createdAt"),
            current_exp=d.get("currentExp"),
            current_tier_index=d.get("currentTierIndex"),
            enrolled_at=d.get("enrolledAt"),
            enrolled_passes=d.get("enrolledPasses", []),
            id_=d.get("id"),
            last_tier_index=d.get("lastTierIndex"),
            namespace=d.get("namespace"),
            required_exp=d.get("requiredExp"),
            season_id=d.get("seasonId"),
            updated_at=d.get("updatedAt"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.cleared is not None:
            out["cleared"] = self.cleared
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.current_exp is not None:
            out["currentExp"] = self.current_exp
        if self.current_tier_index is not None:
            out["currentTierIndex"] = self.current_tier_index
        if self.enrolled_at is not None:
            out["enrolledAt"] = self.enrolled_at
        if self.enrolled_passes is not None:
            out["enrolledPasses"] = self.enrolled_passes
        if self.id_ is not None:
            out["id"] = self.id_
        if self.last_tier_index is not None:
            out["lastTierIndex"] = self.last_tier_index
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.required_exp is not None:
            out["requiredExp"] = self.required_exp
        if self.season_id is not None:
            out["seasonId"] = self.season_id
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
