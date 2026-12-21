# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .seasonsummary_model import SeasonSummary


@dataclass(kw_only=True)
class ClaimableUserSeasonInfo:
    """A DTO object for claimable user season data."""

    claiming_rewards: dict[str, Any]
    """Claiming rewards, zero based tier index as key, rewards per pass as value"""
    cleared: bool
    """Whether cleared all tiers"""
    created_at: str
    """Creation timestamp for the user season record. Format: ISO 8601 (RFC 3339)."""
    current_exp: int
    """Gained exp for current tier"""
    current_tier_index: int
    """Current tier index, zero based"""
    enrolled_at: str
    """Enroll date time"""
    enrolled_passes: list[str]
    """List of pass codes the user has enrolled in for this season."""
    id_: str
    """Unique identifier for the user season record."""
    last_tier_index: int
    """Last tier index, zero based"""
    namespace: str
    """Namespace the user season belongs to."""
    required_exp: int
    """Required exp for current tier"""
    season: SeasonSummary | None = None
    """Season summary"""
    season_id: str
    """Unique identifier for the season."""
    to_claim_rewards: dict[str, Any]
    """To claim rewards, zero based tier index as key, rewards per pass as value"""
    total_exp: int | None = None
    """Total experience points earned in the season."""
    total_paid_for_exp: int | None = None
    """Total paid-for exp"""
    total_sweat_exp: int | None = None
    """Total experience points earned through gameplay activity."""
    updated_at: str
    """Timestamp when the user season record was last updated. Format: ISO 8601 (RFC 3339)."""
    user_id: str
    """AccelByte user ID of the season participant."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ClaimableUserSeasonInfo":
        return cls(
            claiming_rewards=d.get("claimingRewards"),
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
            season=SeasonSummary.from_dict(d["season"]) if d.get("season") else None,
            season_id=d.get("seasonId"),
            to_claim_rewards=d.get("toClaimRewards"),
            total_exp=d.get("totalExp"),
            total_paid_for_exp=d.get("totalPaidForExp"),
            total_sweat_exp=d.get("totalSweatExp"),
            updated_at=d.get("updatedAt"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.claiming_rewards is not None:
            out["claimingRewards"] = self.claiming_rewards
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
        if self.season is not None:
            out["season"] = self.season.to_dict()
        if self.season_id is not None:
            out["seasonId"] = self.season_id
        if self.to_claim_rewards is not None:
            out["toClaimRewards"] = self.to_claim_rewards
        if self.total_exp is not None:
            out["totalExp"] = self.total_exp
        if self.total_paid_for_exp is not None:
            out["totalPaidForExp"] = self.total_paid_for_exp
        if self.total_sweat_exp is not None:
            out["totalSweatExp"] = self.total_sweat_exp
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
