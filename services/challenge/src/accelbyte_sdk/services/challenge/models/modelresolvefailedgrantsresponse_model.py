# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelresolveskippedreward_model import ModelResolveSkippedReward


@dataclass(kw_only=True)
class ModelResolveFailedGrantsResponse:
    not_resolved: list[ModelResolveSkippedReward]
    """Rewards left as they are, each with a stable reason: NOT_FOUND, NOT_GRANT_FAILED, ALREADY_VOIDED, GRANT_IN_PROGRESS (a grant holds the row; try again later)."""
    resolved: list[str]
    """Rewards set to VOIDED by this call."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelResolveFailedGrantsResponse":
        return cls(
            not_resolved=[
                ModelResolveSkippedReward.from_dict(x)
                for x in d.get("notResolved") or []
            ],
            resolved=d.get("resolved", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.not_resolved is not None:
            out["notResolved"] = [x.to_dict() for x in self.not_resolved]
        if self.resolved is not None:
            out["resolved"] = self.resolved
        return out
