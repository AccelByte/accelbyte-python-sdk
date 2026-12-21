# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .platformreward_model import PlatformReward
from .rewardmigrationresult_model import RewardMigrationResult


@dataclass(kw_only=True)
class EntitlementOriginSyncResult:
    """Outcome of syncing entitlement origins from a DLC platform, including rewards and failure reasons."""

    reason: str | None = None
    """Failure reason, recorded when the item sync fails."""
    reward: PlatformReward | None = None
    """DLC reward associated with the sync result."""
    summary: list[RewardMigrationResult] | None = None
    """Entitlement Origin Sync and compensation result"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "EntitlementOriginSyncResult":
        return cls(
            reason=d.get("reason"),
            reward=PlatformReward.from_dict(d["reward"]) if d.get("reward") else None,
            summary=[
                RewardMigrationResult.from_dict(x) for x in d.get("summary") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.reason is not None:
            out["reason"] = self.reason
        if self.reward is not None:
            out["reward"] = self.reward.to_dict()
        if self.summary is not None:
            out["summary"] = [x.to_dict() for x in self.summary]
        return out
