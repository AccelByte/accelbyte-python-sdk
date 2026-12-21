# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelClaimUsersRewardsRequest:
    """Request to claim rewards for a specific user."""

    reward_ids: list[str]
    """List of reward IDs to claim for the user."""
    user_id: str
    """Unique identifier for the user whose rewards to claim."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelClaimUsersRewardsRequest":
        return cls(
            reward_ids=d.get("rewardIds", []),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.reward_ids is not None:
            out["rewardIds"] = self.reward_ids
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
