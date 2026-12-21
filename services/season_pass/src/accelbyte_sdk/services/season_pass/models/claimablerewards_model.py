# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ClaimableRewards:
    """A DTO object for claimable rewards."""

    claiming_rewards: dict[str, Any]
    """Claiming rewards, zero based tier index as key, rewards per pass as value"""
    to_claim_rewards: dict[str, Any]
    """To claim rewards, zero based tier index as key, rewards per pass as value"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ClaimableRewards":
        return cls(
            claiming_rewards=d.get("claimingRewards"),
            to_claim_rewards=d.get("toClaimRewards"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.claiming_rewards is not None:
            out["claimingRewards"] = self.claiming_rewards
        if self.to_claim_rewards is not None:
            out["toClaimRewards"] = self.to_claim_rewards
        return out
