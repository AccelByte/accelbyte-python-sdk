# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsUserContributionResponse:
    """Contribution data for a user's progress toward a global achievement."""

    achievement_code: str
    """Unique code that identifies the global achievement."""
    can_claim_reward: bool
    """Whether the user can claim the reward for the global achievement."""
    contributed_value: float
    """Amount the user has contributed toward the global achievement."""
    id_: str
    """Unique identifier for the user contribution record."""
    name: dict[str, str]
    """Name is achievement name"""
    namespace: str
    """Namespace that owns the global achievement."""
    user_id: str
    """Unique identifier of the user who made the contribution."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUserContributionResponse":
        return cls(
            achievement_code=d.get("achievementCode"),
            can_claim_reward=d.get("canClaimReward"),
            contributed_value=d.get("contributedValue"),
            id_=d.get("id"),
            name=d.get("name"),
            namespace=d.get("namespace"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.achievement_code is not None:
            out["achievementCode"] = self.achievement_code
        if self.can_claim_reward is not None:
            out["canClaimReward"] = self.can_claim_reward
        if self.contributed_value is not None:
            out["contributedValue"] = self.contributed_value
        if self.id_ is not None:
            out["id"] = self.id_
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
