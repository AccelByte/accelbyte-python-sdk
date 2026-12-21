# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIBackFillRejectRequest:
    """Request body for rejecting a backfill match proposal."""

    proposal_id: str
    """Unique identifier for the backfill proposal to reject."""
    stop: bool
    """Whether to stop the backfill process entirely after rejecting this proposal."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIBackFillRejectRequest":
        return cls(
            proposal_id=d.get("proposalId"),
            stop=d.get("stop"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.proposal_id is not None:
            out["proposalId"] = self.proposal_id
        if self.stop is not None:
            out["stop"] = self.stop
        return out
