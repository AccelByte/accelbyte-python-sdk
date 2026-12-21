# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIProposedProposal:
    """A proposed match returned to a player's ticket when the matchmaker finds a suitable match."""

    backfill_id: str | None = None
    """Unique identifier for the backfill proposal, if this is a backfill match."""
    proposal_id: str | None = None
    """Unique identifier for the match proposal."""
    status: str | None = None
    """Current status of the match proposal."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIProposedProposal":
        return cls(
            backfill_id=d.get("backfillID"),
            proposal_id=d.get("proposalID"),
            status=d.get("status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.backfill_id is not None:
            out["backfillID"] = self.backfill_id
        if self.proposal_id is not None:
            out["proposalID"] = self.proposal_id
        if self.status is not None:
            out["status"] = self.status
        return out
