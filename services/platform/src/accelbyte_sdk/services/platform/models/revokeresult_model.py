# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .revokeitemsummary_model import RevokeItemSummary
from .platformreward_model import PlatformReward


@dataclass(kw_only=True)
class RevokeResult:
    """Result of a revocation operation."""

    revoke_item_summaries: list[RevokeItemSummary] | None = None
    """List of item revocation summaries."""
    reward: PlatformReward | None = None
    status: str | None = None
    """Overall status of the revocation."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RevokeResult":
        return cls(
            revoke_item_summaries=[
                RevokeItemSummary.from_dict(x)
                for x in d.get("revokeItemSummaries") or []
            ],
            reward=PlatformReward.from_dict(d["reward"]) if d.get("reward") else None,
            status=d.get("status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.revoke_item_summaries is not None:
            out["revokeItemSummaries"] = [
                x.to_dict() for x in self.revoke_item_summaries
            ]
        if self.reward is not None:
            out["reward"] = self.reward.to_dict()
        if self.status is not None:
            out["status"] = self.status
        return out
