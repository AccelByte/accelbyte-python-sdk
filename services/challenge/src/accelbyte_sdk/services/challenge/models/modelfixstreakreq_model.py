# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelFixStreakReq:
    grant_from_step: int | None = None
    """First step to complete with grantRewards (default: the step above the current one). With step equal to the current step it re-runs the grant of an earlier fix (for example one that failed partway) without changing the streak."""
    grant_rewards: bool
    """Complete the goals of the steps above the current step up to the new step and grant their rewards. A step paid before is never paid again. Default false: only the counter changes."""
    last_step_cycle: str | None = None
    """Start of the cycle of the latest step after the fix. Format: ISO 8601 (RFC 3339), in UTC. Optional: defaults to the previous cycle (the current cycle when the player already has a step in it). It cannot be in the future, before the player's start, or before the current lastStepCycle."""
    reason: str
    """Why the streak is fixed, for the audit log. Required, at most 500 characters, no control characters."""
    step: int
    """Steps of the current run after the fix (the streak), 1 to the number of goals; it must differ from the current step."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelFixStreakReq":
        return cls(
            grant_from_step=d.get("grantFromStep"),
            grant_rewards=d.get("grantRewards"),
            last_step_cycle=d.get("lastStepCycle"),
            reason=d.get("reason"),
            step=d.get("step"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.grant_from_step is not None:
            out["grantFromStep"] = self.grant_from_step
        if self.grant_rewards is not None:
            out["grantRewards"] = self.grant_rewards
        if self.last_step_cycle is not None:
            out["lastStepCycle"] = self.last_step_cycle
        if self.reason is not None:
            out["reason"] = self.reason
        if self.step is not None:
            out["step"] = self.step
        return out
