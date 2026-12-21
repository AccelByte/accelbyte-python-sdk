# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelResolveFailedGrantsReq:
    reason: str
    """Why the rewards are not granted, for the audit log and the row. Required, at most 500 characters, no control characters."""
    reward_ids: list[str]
    """GRANT_FAILED rewards of the user to resolve without a grant. Max 100 items."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelResolveFailedGrantsReq":
        return cls(
            reason=d.get("reason"),
            reward_ids=d.get("rewardIds", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.reason is not None:
            out["reason"] = self.reason
        if self.reward_ids is not None:
            out["rewardIds"] = self.reward_ids
        return out
