# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .responseerror_model import ResponseError
from .modelfailedclaimreward_model import ModelFailedClaimReward
from .modeluserreward_model import ModelUserReward


@dataclass(kw_only=True)
class ModelClaimUsersRewardsResponse:
    """Result of a reward claim operation for a specific user."""

    error_detail: ResponseError | None = None
    failed: list[ModelFailedClaimReward] | None = None
    """Rewards not granted, each with a stable reason code. Present only when some rewards were not granted."""
    is_success: bool
    """Whether the reward claim succeeded for this user."""
    rewards: list[ModelUserReward]
    """Rewards claimed by this operation."""
    user_id: str
    """Unique identifier for the user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelClaimUsersRewardsResponse":
        return cls(
            error_detail=ResponseError.from_dict(d["errorDetail"])
            if d.get("errorDetail")
            else None,
            failed=[ModelFailedClaimReward.from_dict(x) for x in d.get("failed") or []],
            is_success=d.get("isSuccess"),
            rewards=[ModelUserReward.from_dict(x) for x in d.get("rewards") or []],
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.error_detail is not None:
            out["errorDetail"] = self.error_detail.to_dict()
        if self.failed is not None:
            out["failed"] = [x.to_dict() for x in self.failed]
        if self.is_success is not None:
            out["isSuccess"] = self.is_success
        if self.rewards is not None:
            out["rewards"] = [x.to_dict() for x in self.rewards]
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
