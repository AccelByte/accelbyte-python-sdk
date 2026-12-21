# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIBackFillAcceptRequest:
    """Request body for accepting a backfill proposal, specifying which tickets to accept."""

    accepted_ticket_ids: list[str] | None = None
    """List of ticket IDs within the proposal to accept. The matchmaker rejects and reactivates any unlisted tickets for future proposals. Omit or set to nil to accept all tickets."""
    proposal_id: str
    """Unique identifier of the backfill proposal to accept."""
    stop: bool
    """Whether to stop the backfill ticket after accepting the proposal."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIBackFillAcceptRequest":
        return cls(
            accepted_ticket_ids=d.get("acceptedTicketIds", []),
            proposal_id=d.get("proposalId"),
            stop=d.get("stop"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.accepted_ticket_ids is not None:
            out["acceptedTicketIds"] = self.accepted_ticket_ids
        if self.proposal_id is not None:
            out["proposalId"] = self.proposal_id
        if self.stop is not None:
            out["stop"] = self.stop
        return out
