# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelstreakstate_model import ModelStreakState


@dataclass(kw_only=True)
class ModelFixStreakResponse:
    after: ModelStreakState
    """The player's state after the fix."""
    before: ModelStreakState
    """The player's state before the fix."""
    granted_reward_ids: list[str]
    """Rewards granted by the fix (grantRewards)."""
    not_granted_reward_ids: list[str]
    """Rewards of the granted steps that are still owed (their grant failed, or another grant of them was still running; the grant worker, a claim or the admin regrant finishes them)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelFixStreakResponse":
        return cls(
            after=ModelStreakState.from_dict(d["after"]) if d.get("after") else None,
            before=ModelStreakState.from_dict(d["before"]) if d.get("before") else None,
            granted_reward_ids=d.get("grantedRewardIds", []),
            not_granted_reward_ids=d.get("notGrantedRewardIds", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.after is not None:
            out["after"] = self.after.to_dict()
        if self.before is not None:
            out["before"] = self.before.to_dict()
        if self.granted_reward_ids is not None:
            out["grantedRewardIds"] = self.granted_reward_ids
        if self.not_granted_reward_ids is not None:
            out["notGrantedRewardIds"] = self.not_granted_reward_ids
        return out
